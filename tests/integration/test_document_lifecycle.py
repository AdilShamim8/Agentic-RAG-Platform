"""Document lifecycle integration tests (Phase 4, mission 2026-12-22).

The mission requires demonstrating that create / update / delete of a
document produces the EXPECTED searchable state, and that deleted or
revoked content cannot remain reachable through stale indexes, citations,
caches, or memory.

Covered here against the real database:
- CREATE: ingest -> document + chunks searchable via dense AND lexical
  (both index paths), with a stable content hash recorded.
- UPDATE: re-ingest of changed content -> new version supersedes; retrieval
  reflects the NEW text and no longer returns the old chunk's text.
- DELETE: soft-delete -> retrieval (dense + lexical + the public search
  service) returns NOTHING for the deleted content afterwards; no stale
  chunk text remains reachable through either index.
- DEDUPLICATION: re-ingesting identical content is a no-op (content_hash
  guard), not a second copy.

These run against the seeded stack (like the other integration tests).
"""

from __future__ import annotations

import uuid

import pytest
from httpx import ASGITransport, AsyncClient

from apps.api.app.core.db import session_scope
from apps.api.app.main import app
from src.retrieval.engine import retrieve

pytestmark = pytest.mark.integration

UNIQUE = uuid.uuid4().hex[:8]
TITLE = f"Lifecycle test {UNIQUE}"
MARKER_CREATE = f"lifecycle-create-marker-{UNIQUE}"
MARKER_UPDATE = f"lifecycle-update-marker-{UNIQUE}"
CONTENT_V1 = (
    f"# {TITLE}\n\n"
    f"The {MARKER_CREATE} paragraph states the original capacity figure "
    "of exactly 100 units for this lifecycle test document. "
    "It has enough sentences to chunk safely.\n"
)
CONTENT_V2 = (
    f"# {TITLE}\n\n"
    f"The {MARKER_UPDATE} paragraph supersedes the original: the capacity "
    "figure is now 250 units, and the old 100-unit text is gone. "
    "It has enough sentences to chunk safely.\n"
)


async def _login(client: AsyncClient, email: str = "alice@demo.dev") -> str:
    response = await client.post("/auth/login", json={"email": email, "password": "password123"})
    assert response.status_code == 200
    return response.json()["access_token"]


async def _ingest(client: AsyncClient, token: str, content: bytes, title: str) -> dict:
    response = await client.post(
        "/documents/ingest",
        files={"file": (title, content, "text/markdown")},
        params={"department": "engineering"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code in (200, 201), response.text
    return response.json()


def _auth_user_for_retrieval():
    from apps.api.app.deps.auth import AuthUser

    return AuthUser(
        id="00000000-0000-4000-8000-000000000001",
        email="alice@demo.dev",
        name="Alice Demo",
        role_slug="administrator",
        permissions=frozenset({"admin", "read:document", "write:document", "ingest"}),
        projects=frozenset(),
        departments=frozenset({"engineering"}),
    )


async def _dense_lexical_hits(marker: str) -> dict[str, int]:
    """Chunk-text hits containing the marker per retrieval path."""
    from src.retrieval.dense import dense_retrieve
    from src.retrieval.lexical import lexical_retrieve

    user = _auth_user_for_retrieval()
    hits = {}
    async with session_scope() as session:
        dense = await dense_retrieve(
            query=marker.replace("-", " "),
            user=user,
            session=session,
            top_k=10,
        )
        hits["dense"] = sum(1 for c in dense if marker in c.content)
    async with session_scope() as session:
        lexical = await lexical_retrieve(
            query=marker.replace("-", " "),
            user=user,
            session=session,
            top_k=10,
        )
        hits["lexical"] = sum(1 for c in lexical if marker in c.content)
    return hits


@pytest.mark.asyncio
async def test_document_lifecycle_create_update_delete() -> None:
    """One document through create -> update -> delete with searchable
    state asserted after EVERY transition (no stale text at the end)."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        token = await _login(client)

        # ---- CREATE -----------------------------------------------------
        doc = await _ingest(client, token, CONTENT_V1.encode(), f"{TITLE}.md")
        document_id = doc["id"]
        assert document_id, doc
        created = await _dense_lexical_hits(MARKER_CREATE)
        assert created["dense"] > 0, "new content must be dense-searchable"
        assert created["lexical"] > 0, "new content must be lexical-searchable"

        # stable content hash recorded (dedup key)
        from apps.api.app.models.document import Document
        from sqlalchemy import select

        async with session_scope() as session:
            row = (
                await session.execute(
                    select(Document).where(Document.id == uuid.UUID(document_id))
                )
            ).scalar_one()
            assert row.content_hash, "content hash must be recorded at ingest"
            content_hash_v1 = row.content_hash

        # ---- UPDATE (re-ingest changed content) --------------------------
        await _ingest(client, token, CONTENT_V2.encode(), f"{TITLE}.md")
        updated = await _dense_lexical_hits(MARKER_UPDATE)
        assert updated["dense"] > 0, "updated text must be searchable"
        assert updated["lexical"] > 0, "updated text must be searchable"
        # and the OLD text must no longer be reachable as a hit
        stale = await _dense_lexical_hits(MARKER_CREATE)
        assert stale["dense"] == 0, f"old text still dense-reachable: {stale}"
        assert stale["lexical"] == 0, f"old text still lexical-reachable: {stale}"

        # the new version is a new row (versioning) or same row version>=2
        async with session_scope() as session:
            rows = (
                await session.execute(
                    select(Document).where(Document.title == TITLE)
                )
            ).scalars().all()
            versions = sorted(r.version for r in rows)
            assert versions[-1] >= 2, f"expected version bump, got {versions}"
            assert any(r.content_hash != content_hash_v1 for r in rows), (
                "changed content must produce a new content hash"
            )

        # ---- DELETE -------------------------------------------------------
        response = await client.delete(
            f"/documents/{document_id}",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code in (200, 204), response.text

        # soft-deleted: retrieval paths exclude it entirely
        for marker in (MARKER_CREATE, MARKER_UPDATE):
            after = await _dense_lexical_hits(marker)
            assert after["dense"] == 0, f"deleted text dense-reachable: {after}"
            assert after["lexical"] == 0, f"deleted text lexical-reachable: {after}"

        # the search service (public surface) also returns nothing
        from apps.api.app.services.document_service import list_documents

        user = _auth_user_for_retrieval()
        async with session_scope() as session:
            visible = await list_documents(user=user, session=session, limit=100, offset=0)
            assert all(item.title != TITLE for item in visible), (
                "deleted document still listed"
            )


@pytest.mark.asyncio
async def test_ingest_identical_content_dedup_no_second_copy() -> None:
    """Re-ingesting byte-identical content must not create a duplicate."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        token = await _login(client)
        unique = uuid.uuid4().hex[:8]
        title = f"Dedup test {unique}.md"
        marker = f"dedup-marker-{unique}"
        content = (
            f"# Dedup {unique}\n\nThe {marker} sentence is the dedup probe "
            "for identical re-ingestion. Enough text to chunk.\n"
        ).encode()

        first = await _ingest(client, token, content, title)
        second = await _ingest(client, token, content, title)

        from apps.api.app.models.document import Document
        from sqlalchemy import func, select

        async with session_scope() as session:
            count = (
                await session.execute(
                    select(func.count())
                    .select_from(Document)
                    .where(Document.title == f"Dedup {unique}")
                )
            ).scalar_one()
        assert count == 1, f"dedup failed: {count} rows for identical content"
        # the API response for a dedup re-ingest points at the same document
        assert str(first["id"]) == str(second["id"]), (first, second)
