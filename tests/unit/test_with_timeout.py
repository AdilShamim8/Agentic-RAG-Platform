"""Core: with_timeout returns fast work, cancels slow work."""

import asyncio

import pytest

from src.core.retries import with_timeout


async def test_fast_result_returned():
    assert await with_timeout(asyncio.sleep(0, result="ok"), seconds=1.0) == "ok"


async def test_slow_work_times_out():
    with pytest.raises((TimeoutError, asyncio.TimeoutError)):
        await with_timeout(asyncio.sleep(5), seconds=0.05)
