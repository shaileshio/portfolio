FROM python:3.14-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/app/.venv

WORKDIR /app

# ================================================================
# Installing pre dependencies that responsible to run this project
# ================================================================

RUN pip install --no-cache-dir uv \
    && addgroup --system fastapi \
    && adduser --system --ingroup fastapi \
       --home /home/fastapi fastapi

COPY pyproject.toml uv.lock ./


# ===================================================================
# Installing production dependencies only for target base environment
# ===================================================================

RUN uv sync --frozen --no-dev --no-install-project

COPY --chown=fastapi:fastapi app/ ./app/
COPY --chown=fastapi:fastapi alembic.ini ./


# =======================================================
# Development target with including dev dependency groups
# =======================================================

FROM base AS dev

RUN uv sync --frozen --no-install-project

USER fastapi

EXPOSE 8000

CMD ["uv", "run", "--no-sync", "uvicorn", "app.main:app", \
     "--host", "0.0.0.0", "--port", "8000", "--reload"]


# =======================================================
# Test target with including dev dependency groups
# =======================================================

FROM base AS test

RUN uv sync --frozen --no-install-project

USER fastapi

EXPOSE 8000

CMD ["uv", "run", "--no-sync", "pytest", "tests"]


# =======================================================
# Production target with including dev dependency groups
# =======================================================

FROM base AS prod

USER fastapi

EXPOSE 8000

CMD ["/app/.venv/bin/uvicorn", "app.main:app", \
     "--host", "0.0.0.0", "--port", "8000"]
