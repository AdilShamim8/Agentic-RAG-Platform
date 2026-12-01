"""Core: retry wrappers pass successful calls through untouched."""

from src.core.retries import retry_db, retry_embedding, retry_llm


@retry_llm
async def ok_llm():
    return "llm"


@retry_embedding
async def ok_embed():
    return "embed"


@retry_db
async def ok_db():
    return "db"


async def test_success_needs_no_retry():
    assert await ok_llm() == "llm"
    assert await ok_embed() == "embed"
    assert await ok_db() == "db"
