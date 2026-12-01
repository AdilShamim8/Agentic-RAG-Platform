# Make targets — generated from the Makefile

Parsed from the Makefile's own help comments, so the page cannot drift
from the targets that exist (a unit test enforces it).

| Target | Purpose |
|---|---|
| `make help` | Show this help |
| `make up` | Start all services (postgres, api, web, worker, langfuse) |
| `make down` | Stop all services |
| `make restart` | Restart all services |
| `make logs` | Tail logs from all services |
| `make ps` | Show running services |
| `make migrate` | Apply database migrations |
| `make migrate-down` | Roll back the last migration |
| `make migrate-new` | Create a new migration (usage: make migrate-new NAME=add_foo_table) |
| `make db-reset` | DANGEROUS: drop + recreate + migrate + seed |
| `make seed` | Load demo users, roles, departments |
| `make ingest-local` | Ingest documents from data/sources/local/ |
| `make ingest-web` | Ingest documents from a web URL (usage: make ingest-web URL=https://example.com/docs) |
| `make ingest-github` | Ingest documents from a GitHub repo (usage: make ingest-github REPO=owner/repo) |
| `make test` | Run all tests |
| `make test-unit` | Run unit tests only |
| `make test-integration` | Run integration tests (requires running stack) |
| `make test-security` | Run security tests (RBAC, prompt injection) |
| `make test-e2e` | Run end-to-end tests |
| `make test-regression` | Run regression tests (golden dataset, RBAC, agent termination) |
| `make seed-fixtures` | Seed the synthetic evaluation fixture corpus (idempotent) |
| `make eval` | Run full evaluation on the golden dataset (all baselines) |
| `make eval-smoke` | Run 10-item smoke eval (used in CI) with the agentic baseline |
| `make eval-compare` | Generate evals/reports/comparison.md across all baselines |
| `make eval-baseline-1` | Run baseline 1 (naive RAG) |
| `make eval-baseline-2` | Run baseline 2 (dense only) |
| `make eval-baseline-3` | Run baseline 3 (lexical only) |
| `make eval-baseline-4` | Run baseline 4 (hybrid) |
| `make eval-baseline-5` | Run baseline 5 (hybrid + rerank) |
| `make eval-baseline-6` | Run baseline 6 (agentic) |
| `make lint` | Run ruff + black --check + mypy |
| `make format` | Auto-format with ruff + black |
| `make type-check` | Run mypy only |
| `make bench` | Run performance benchmarks |
| `make install-dev` | Install Python dev dependencies |
| `make install-web` | Install frontend dependencies |
| `make docker-build` | Build all Docker images |
| `make docker-push` | Push images to registry (requires REGISTRY env var) |
| `make validate-release` | Validate the release (checks required files, no secrets) |
| `make doc-links` | Verify every relative markdown link resolves |
| `make career-check` | Verify career-kit numbers equal the eval artifacts |
| `make release` | Build the release ZIP |
| `make clean` | Remove build artifacts and caches |
