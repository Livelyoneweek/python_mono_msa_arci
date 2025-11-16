FROM python:3.13-slim AS base

RUN pip install uv

WORKDIR /app

COPY . .

RUN uv sync --frozen --package project-scheduler

CMD ["uv", "run", "--package", "project-scheduler", "project-scheduler"]