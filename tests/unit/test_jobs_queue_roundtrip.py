"""Jobs: enqueue → fetch_next moves to processing; empty queue returns None."""

from apps.api.app.core.jobs import enqueue, fetch_next, get_job
from tests.fakes import FakeRedis


async def test_roundtrip():
    client = FakeRedis()
    job_id = await enqueue(client, kind="ingest", payload={"doc": 1})
    job = await fetch_next(client, kind="ingest", timeout=0)
    assert job["id"] == job_id
    assert job["status"] == "processing"
    assert job["payload"] == {"doc": 1}
    fetched = await get_job(client, job_id)
    assert fetched["started_at"] is not None


async def test_empty_queue_returns_none():
    client = FakeRedis()
    assert await fetch_next(client, kind="ingest", timeout=0) is None
