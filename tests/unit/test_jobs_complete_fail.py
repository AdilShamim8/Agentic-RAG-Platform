"""Jobs: complete/fail transition status and clear the processing list."""

from apps.api.app.core.jobs import complete, enqueue, fail, fetch_next, get_job
from tests.fakes import FakeRedis


async def _fetch(client):
    return await fetch_next(client, kind="ingest", timeout=0)


async def test_complete_marks_done():
    client = FakeRedis()
    await enqueue(client, kind="ingest", payload={})
    job = await _fetch(client)
    await complete(client, job, result={"ok": True})
    done = await get_job(client, job["id"])
    assert done["status"] == "done"
    assert done["result"] == {"ok": True}
    assert done["finished_at"] is not None


async def test_fail_records_truncated_error():
    client = FakeRedis()
    await enqueue(client, kind="ingest", payload={})
    job = await _fetch(client)
    await fail(client, job, error="boom: " + "x" * 3000)
    failed = await get_job(client, job["id"])
    assert failed["status"] == "failed"
    assert len(failed["error"]) == 2000  # truncated for storage
