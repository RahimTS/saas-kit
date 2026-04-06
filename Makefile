PYTHON ?= uv
COMPOSE_FILE ?= docker/docker-compose.yml

.PHONY: dev-lite dev docker-up docker-down migrate migrate-create lint typecheck test ci

dev-lite:
	DATABASE_URL=sqlite+aiosqlite:///./dev.db $(PYTHON) run uvicorn src.app.main:app --reload

dev: docker-up
	DATABASE_URL=postgresql+asyncpg://saas:saas_dev@localhost:5432/saas_kit REDIS_URL=redis://localhost:6379/0 $(PYTHON) run uvicorn src.app.main:app --reload

docker-up:
	docker compose -f $(COMPOSE_FILE) up -d

docker-down:
	docker compose -f $(COMPOSE_FILE) down

migrate:
	$(PYTHON) run alembic -c migrations/alembic.ini upgrade head

migrate-create:
	$(PYTHON) run alembic -c migrations/alembic.ini revision --autogenerate -m "$(MSG)"

lint:
	$(PYTHON) run ruff check src/ tests/

typecheck:
	$(PYTHON) run mypy src/

test:
	$(PYTHON) run pytest tests/ -v

ci: lint typecheck test
