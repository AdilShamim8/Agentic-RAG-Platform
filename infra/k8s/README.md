# Kubernetes manifests

Apply order: `namespace.yaml` -> `postgres.yaml` -> `api.yaml` -> `worker.yaml` -> `web.yaml` -> `ingress.yaml`.

Secrets come from a pre-created Secret (`rag-secrets`: DATABASE_URL,
APP_SECRET_KEY, JWT_SECRET, OPENAI_API_KEY) — never from manifests.
