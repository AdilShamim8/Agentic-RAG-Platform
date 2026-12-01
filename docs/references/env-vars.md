# Environment variables — generated from source

Grepped from the code, so this table cannot claim a variable the code does
not read. Variables are also declared in `.env.example` and validated by
`apps/api/app/core/config.py` (Settings) at startup.

| Variable | Read in |
|---|---|


## Notes

- `RATE_LIMIT_BACKEND` selects the login limiter (`memory`, `redis`, or
  `auto` — try Redis, fall back to in-memory; auth never goes down with
  Redis).
- Provider keys (`OPENAI_API_KEY`, `HF_TOKEN`, ...) accept test values
  (`sk-test`, `hf_test`) — the deterministic mock provider activates and
  every committed number is labeled mock.
