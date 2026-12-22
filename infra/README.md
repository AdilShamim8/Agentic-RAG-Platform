# Infrastructure

Deployment assets referenced by the repository map (README) and required by
`make validate-release`.

- `docker-compose.prod.yml` — production compose stack (API + worker + web +
  postgres/pgvector + Langfuse, resource limits, healthchecks, restart
  policies). Validated with `docker compose -f infra/docker-compose.prod.yml config`.
- `k8s/` — Kubernetes manifests (namespace, postgres+pgvector StatefulSet,
  API/worker Deployments, web, ingress). Apply order documented in
  `k8s/README.md`.
- `terraform/` — placeholder for cloud provisioning (not wired to a provider;
  see the decisions log before extending).

Historical note: this directory was documented in README.md's repository map
but missing from the tree until 2026-12-22, when `make validate-release`
flagged it (the gate worked as designed).
