FROM python:3.13-slim AS base

# uv 설치
RUN pip install uv

WORKDIR /app

# 모노레포 전체 복사 (uv workspace 사용하므로 전체 복사가 필요)
COPY . .

# uv dependency 설치 (API 패키지만 설치)
RUN uv sync --frozen --package project-api

EXPOSE 8000

CMD ["uv", "run", "--package", "project-api", "project-api"]
