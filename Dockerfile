FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app
ENV UV_NO_DEV=1

COPY . /app
RUN uv sync --locked

EXPOSE 8000
CMD ["uv", "run", "uvicorn", "earthquake_frequency_analysis.api.main:app", "--host", "0.0.0.0", "--port", "8000"]