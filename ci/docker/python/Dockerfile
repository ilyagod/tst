FROM python:3.14-slim-trixie AS builder

# Установим uv
RUN pip install --no-cache-dir uv
ENV PYTHONUNBUFFERED 1

WORKDIR /app
COPY app/src/pyproject.toml app/src/uv.lock ./

RUN uv pip compile pyproject.toml -o requirements.txt

RUN uv pip install --system -r requirements.txt --no-cache


FROM python:3.12-slim AS runtime
COPY --from=builder /usr/local /usr/local
ENV PYTHONUNBUFFERED 1

WORKDIR /app

COPY app/src /app
COPY --chmod=777 ["ci/docker/python/scripts/start-app", "ci/docker/python/scripts/entrypoint", "ci/docker/python/scripts/start-celery-worker", "/" ]

CMD ["/entrypoint"]