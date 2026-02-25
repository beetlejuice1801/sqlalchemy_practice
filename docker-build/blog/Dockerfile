FROM python:3.13.12-slim-trixie

COPY --from=ghcr.io/astral-sh/uv:0.10.4 /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN uv sync --locked --no-install-project --no-dev

ENV PATH="/app/.venv/bin:$PATH"

COPY docker-build/blog/entrypoint.sh /etc/entrypoint.sh
RUN chmod +x /etc/entrypoint.sh

COPY blog-app ./

ENTRYPOINT ["/etc/entrypoint.sh"]