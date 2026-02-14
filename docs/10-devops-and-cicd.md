# DevOps and CI/CD

## 1. Local Developer Experience
Use `uv` + `Makefile` for reproducible commands.

Suggested `Makefile` targets:
- `make setup` -> create `.venv` via `uv venv` and install deps via `uv sync`
- `make test` -> run all tests
- `make test-unit`
- `make test-integration`
- `make lint`
- `make typecheck`
- `make run-api`
- `make run-mcp`
- `make ingest-once`
- `make ingest-indeed-once`
- `make ingest-fred-once`

Local environment config:
- Copy `.env.example` to `.env`
- Set local credentials and source params (`BLS_*`, `INDEED_*`, `FRED_*`) in `.env`
- Never commit `.env`; commit only `.env.example`

## 2. CI Pipeline (GitHub Actions)
Stages:
1. Lint + typecheck
2. Unit tests
3. Integration tests with ephemeral Postgres
4. Build container image
5. Optional deploy on main tag

## 3. CD to AWS (MVP)
- Build Docker images in CI
- Push to ECR
- Deploy app and MCP server to ECS Fargate
- RDS Postgres for storage
- EventBridge schedules ingestion jobs

## 4. Environment Strategy
- `local`
- `staging`
- `prod`

Each environment has separate DB, secrets, and API quotas.
Use secret managers for non-local environments (GitHub Actions secrets, AWS Secrets Manager/SSM).

## 5. Infra as Code
- Terraform or AWS CDK (pick one)
- Keep infra modules minimal for MVP
