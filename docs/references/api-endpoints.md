# API endpoints — the surface at a glance

Authored from `apps/api/app/routers/` (guard test: every router file is
represented). All under `/api` via the FastAPI app; see `/docs` for the
live OpenAPI spec when the stack is up.

## auth
- `POST /auth/login` — login (JSON or OAuth2 form)
- `POST /auth/refresh` — rotate refresh cookie → new access token
- `POST /auth/logout` — revoke the refresh token (204)
- `GET /auth/me` — current user

## conversations
- `GET /conversations` — list; `POST /conversations` — create
- `GET /conversations/{id}` — detail with messages

## documents
- `GET /documents`; `GET /documents/{id}`; `GET /documents/{id}/versions`
- `POST /documents/ingest` — sync ingest; `POST /documents/ingest-async` — queued (202)
- `GET /documents/jobs/{job_id}` — ingest job status
- `DELETE /documents/{id}`

## query / search
- `POST /query` (also `/query/`) — the full agentic pipeline
- `POST /search` (also `/search/`) — retrieval only

## memory
- `GET /memories`; `PATCH /memories/{id}`; `DELETE /memories/{id}`
- `GET /memories/export`

## evaluations
- `GET /evaluations/experiments`; `GET /evaluations/experiments/{id}`
- `POST /evaluations/run` — queue an eval run (202)

## health / admin
- `GET /health` and `/health/` — liveness; `GET /health/ready` — readiness
- `GET /health/detailed`; `GET /admin/stats`
