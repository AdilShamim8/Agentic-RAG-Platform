# Environment variables — generated from Settings

The app never calls os.environ directly: every variable is declared on
`apps.api.app.core/config.py::Settings` (pydantic-settings) and validated
at startup. This table is generated from `Settings.model_fields`, so it
cannot claim a variable the code does not consume — a guard test pins it.

| Variable | Required | Default |
|---|---|---|
| `APP_ENV` | no | `dev` |
| `APP_LOG_LEVEL` | no | `INFO` |
| `APP_SECRET_KEY` | **required** | — |
| `GIT_SHA` | no | `dev` |
| `DATABASE_URL` | **required** | — |
| `DATABASE_URL_SYNC` | no | `` |
| `DATABASE_POOL_SIZE` | no | `10` |
| `DATABASE_MAX_OVERFLOW` | no | `20` |
| `REDIS_URL` | no | `redis://redis:6379/0` |
| `REDIS_EMBEDDING_TTL` | no | `86400` |
| `REDIS_QUERY_TTL` | no | `300` |
| `RATE_LIMIT_BACKEND` | no | `auto` |
| `RATE_LIMIT_MAX_FAILURES` | no | `5` |
| `RATE_LIMIT_WINDOW_SECONDS` | no | `300.0` |
| `OPENAI_API_KEY` | no | `` |
| `OPENAI_DEFAULT_MODEL` | no | `gpt-4o-mini` |
| `OPENAI_STRONG_MODEL` | no | `gpt-4o` |
| `ANTHROPIC_API_KEY` | no | `` |
| `ANTHROPIC_DEFAULT_MODEL` | no | `claude-3-5-sonnet-20241022` |
| `EMBEDDING_MODEL` | no | `BAAI/bge-m3` |
| `EMBEDDING_DIM` | no | `1024` |
| `RERANKER_MODEL` | no | `BAAI/bge-reranker-v2-m3` |
| `HF_TOKEN` | no | `` |
| `JWT_SECRET` | **required** | — |
| `JWT_ALGORITHM` | no | `HS256` |
| `JWT_ACCESS_TOKEN_EXPIRE_MINUTES` | no | `60` |
| `JWT_REFRESH_TOKEN_EXPIRE_DAYS` | no | `7` |
| `REFRESH_COOKIE_NAME` | no | `rag_refresh` |
| `REFRESH_COOKIE_SECURE` | no | `False` |
| `REFRESH_COOKIE_SAMESITE` | no | `lax` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | no | `` |
| `OTEL_SERVICE_NAME` | no | `agentic-rag-api` |
| `LANGFUSE_HOST` | no | `` |
| `LANGFUSE_SECRET` | no | `` |
| `LANGFUSE_PUBLIC` | no | `` |
| `CORS_ORIGINS` | no | `http://localhost:3000` |
| `AGENT_MAX_STEPS` | no | `8` |
| `AGENT_MAX_RETRIES_PER_STEP` | no | `2` |
| `AGENT_GLOBAL_TIMEOUT_SECONDS` | no | `30` |
| `AGENT_MAX_TOOL_CALLS` | no | `10` |
| `RETRIEVAL_CANDIDATE_COUNT` | no | `50` |
| `RETRIEVAL_TOP_K` | no | `10` |
| `RERANKER_TOP_K` | no | `5` |
| `RETRIEVAL_SIMILARITY_THRESHOLD` | no | `0.2` |
| `MEMORY_SHORT_TERM_WINDOW` | no | `10` |
| `MEMORY_EXTRACTION_ENABLED` | no | `True` |
| `MEMORY_MAX_PER_USER` | no | `500` |
| `INGESTION_CHUNK_SIZE` | no | `512` |
| `INGESTION_CHUNK_OVERLAP` | no | `64` |
| `INGESTION_CHUNK_STRATEGY` | no | `structure-aware` |
| `INGESTION_BATCH_SIZE` | no | `100` |
| `EVAL_FAITHFULNESS_MIN` | no | `0.85` |
| `EVAL_HALLUCINATION_RATE_MAX` | no | `0.1` |
| `EVAL_SMOKE_SIZE` | no | `10` |

## Notes

- `RATE_LIMIT_BACKEND` selects the login limiter (`memory`, `redis`, or
  `auto` — try Redis, fall back to in-memory; auth never goes down with
  Redis).
- Provider keys (`OPENAI_API_KEY`, `HF_TOKEN`, ...) accept test values
  (`sk-test`, `hf_test`) — the deterministic mock provider activates and
  every committed number is labeled mock.
- Test-time defaults (mock models, memory rate limiting) are set in
  `tests/conftest.py`, not here.
