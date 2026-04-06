# saas-kit

Open-source, production-ready FastAPI SaaS backend boilerplate.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-009688)
![License](https://img.shields.io/badge/License-MIT-green)
![PRs](https://img.shields.io/badge/PRs-welcome-brightgreen)

## Why saas-kit?

- Free and open-source alternative to paid backend templates.
- Clean layered architecture with small, focused modules.
- Production-minded defaults: async SQLAlchemy, structured logging, Docker, migrations.

## Quick Start (30 seconds)

```bash
git clone https://github.com/RahimTS/saas-kit
cd saas-kit
uv sync
uv run uvicorn src.app.main:app --reload
```

App runs on SQLite by default (`sqlite+aiosqlite:///./dev.db`).

## Full Stack Setup

```bash
docker compose -f docker/docker-compose.yml up --build
```

This starts:
- App on `http://localhost:8000`
- Postgres 16 on `localhost:5432`
- Redis 7 on `localhost:6379`

## Project Structure

```text
saas-kit/
├── src/app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── repositories/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── migrations/
├── tests/
├── docker/
├── scripts/
├── Makefile
├── pyproject.toml
└── README.md
```

## Configuration

| Variable | Default | Description |
|---|---|---|
| `ENVIRONMENT` | `development` | Runtime mode (`production` hides docs) |
| `DATABASE_URL` | `sqlite+aiosqlite:///./dev.db` | Async SQLAlchemy database URL |
| `REDIS_URL` | `redis://localhost:6379/0` | Redis connection URL |
| `API_PREFIX` | `/api/v1` | API route prefix |
| `LOG_LEVEL` | `INFO` | Logging level |
| `LOG_JSON` | `false` | Use JSON logs when `true` |
| `SECRET_KEY` | `change-me-in-production` | Auth secret (Phase 2) |

See `.env.example` for the full template.

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/v1/health` | Liveness probe |
| `GET` | `/api/v1/ready` | Readiness probe with DB check |
| `POST` | `/api/v1/users` | Create user |
| `GET` | `/api/v1/users` | List users (paginated) |
| `GET` | `/api/v1/users/{user_id}` | Get user by ID |
| `PUT` | `/api/v1/users/{user_id}` | Update user |
| `DELETE` | `/api/v1/users/{user_id}` | Delete user |

## Development

Run tests:

```bash
uv run pytest tests/ -v
```

Run lint:

```bash
uv run ruff check src/ tests/
```

Apply migrations:

```bash
uv run alembic -c migrations/alembic.ini upgrade head
```

Create a new module:
1. Add model/schema/repository/service in corresponding layer.
2. Expose endpoints under `src/app/api/v1/`.
3. Add tests in `tests/`.
4. Generate and apply migration.

## Roadmap

- Phase 2: Authentication (JWT, bcrypt, RBAC)
- Phase 3: Payments and subscription billing
- Phase 4: Background tasks and rate limiting
- Phase 5: Developer experience upgrades and CI polish
- Phase 6: Documentation and deployment guides

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

MIT. See [LICENSE](./LICENSE).
