FROM python:3.13-slim AS base

RUN pip install uv

WORKDIR /app

COPY . .

RUN uv sync --frozen --package project-llm-ai

EXPOSE 50051

CMD ["uv", "run", "--package", "project-llm-ai", "project-llm-ai"]
