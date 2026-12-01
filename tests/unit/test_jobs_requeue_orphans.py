"""Jobs: worker startup requeues stranded processing entries."""

from apps.api.app.core.jobs import enqueue, fetch_next, requeue_orphans
from tests.fakes import FakeRedis


async def test_orphan_requeued():
    client = FakeRedis()
    await enqueue(client, kind="ingest", payload={"n": 1})
    await fetch_next(client, kind="ingest", timeout=0)  # now stranded
    count = await requeue_orphans(client, kind="ingest")
    assert count == 1
    job = await fetch_next(client, kind="ingest", timeout=0)
    assert job["status"] == "processing"
    assert job["started_at"] is not None


async def test_no_orphans_is_zero():
    client = FakeRedis()
    assert await requeue_orphans(client, kind="ingest") == 0
