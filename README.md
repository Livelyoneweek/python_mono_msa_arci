# Python MSA Base Architecture with FastAPI

## Overview

This project provides a base architecture for building Microservices Applications (MSA) in Python. It uses FastAPI for the API layer and follows clean architecture principles to create a scalable and maintainable codebase.

The key goals of this architecture are:

- **Separation of Concerns:** Clear boundaries between business logic, application logic, and infrastructure.
- **Testability:** Decoupling components to make them easier to test in isolation.
- **Scalability:** A monorepo structure that can house multiple independent microservices.

---

## Architecture

The architecture is heavily influenced by Clean Architecture principles, resulting in a layered structure with a clear dependency flow.

**Layers:** `Controller` -> `Service` -> `Repository` -> `Database`

- **Domain (`common/domain/project-domain`):** This is the core of the application.

  - `core/`: Contains pure Python data classes representing the core business models and abstract repository interfaces. This layer has **zero dependencies** on external frameworks or infrastructure.
  - `infra/`: Contains the implementation details.
    - `db/models_sqlalchemy/`: SQLAlchemy ORM models.
    - `db/repo_impl/`: SQLAlchemy-based implementations of the repository interfaces defined in the `core`.

- **Application (`apps/api/project-api`):** This is the FastAPI application layer.
  - `controller/`: Exposes API endpoints. It handles HTTP requests, validates input (using Pydantic schemas), and calls the appropriate service. It is responsible for shaping the final API response.
  - `service/`: Orchestrates business logic. It takes requests from the controller, uses repository interfaces to interact with the database, and performs business operations. It raises business-specific exceptions (`AppException`).
  - `common/`: Contains application-wide concerns like dependency injection, exception handlers, and standardized response models.

**Dependency Rule:** Dependencies flow inwards. The application layer depends on the domain layer, but the domain layer knows nothing about the application layer.

---

## Project Structure

The project is a monorepo containing multiple packages.

```
.
repo/
├─ pyproject.toml              # uv workspace 루트
├─ uv.lock
├─ env/
│  ├─ .env.local               # 로컬용
│  └─ .env.dev                 # dev용 (예정)
│
├─ migrations/                 # Alembic 루트
│  ├─ env.py                   # settings + Base 메타데이터 연동
│  └─ versions/
│      └─ 0001_add_user_attendance.py  # tb_user, tb_attendance 생성
├─ alembic.ini
├─ common/
│  ├─ util/
│  │  └─ project-util/
│  │      └─ src/project_util/
│  │          ├─ settings.py   # APP_ENV, DATABASE_URL 공통 설정
│  │          └─ ...
│  │
│  ├─ proto/
│  │  └─ project-proto/
│  │      └─ src/project_proto/
│  │          └─ gen   # 생성된 pb 파일
│  │
│  │
│  └─ domain/
│      └─ project-domain/
│          └─ src/project_domain/
│              ├─ core/
│              │  └─ user/
│              │      ├─ user.py          # NewUser, User (dataclass)
│              │      └─ repository.py    # AbstractUserRepository
│              │
│              └─ infra/
│                  └─ db/
│                      ├─ base.py         # Base = declarative_base()
│                      ├─ session.py      # engine + SessionLocal
│                      ├─ models_sqlalchemy/
│                      │  ├─ __init__.py  # Base, UserModel, AttendanceModel export
│                      │  ├─ user.py      # UserModel (tb_user)
│                      │  └─ attendance.py# AttendanceModel (tb_attendance)
│                      └─ repo_impl/
│                          └─ user_repository_impl.py
│                              # SQLAlchemy 2.x Session 기반 구현
│
└─ apps/
   ├─ api/
   │  └─ project-api/
   │      └─ src/project_api/
   │          ├─ main.py        # FastAPI 앱 생성, 미들웨어/라우터 등록
   │          │
   │          ├─ common/
   │          │  ├─ databse_session.py     # get_db() = SessionLocal DI
   │          │  ├─ dependency_injection.py# get_user_service()
   │          │  ├─ response.py            # ApiResponse[T], ApiError, success_response()
   │          │  ├─ errors.py              # ErrorCodes, AppException
   │          │  ├─ exception_handlers.py  # 글로벌 예외 핸들러 등록
   │          ├─ config/
   │          │  └─ logging/
   │          │       ├─ logging_config.py # python-json-logger 기반 설정
   │          │       └─ middleware.py     # RequestLoggingMiddleware
   │          │
   │          └─ user/
   │              ├─ schemas.py            # UserCreateRequest, UserResponse (Pydantic DTO)
   │              ├─ service/
   │              │  └─ user_service.py    # UserService (도메인+repo 사용)
   │              └─ controller/
   │                  └─ user_controller.py# /users 엔드포인트
   │
   ├─ llm_ai/
   │  └─ project-llm-ai/
   │      └─ src/project_llm_ai/
   │          └─ server.py      # gRPC LLM 서버
   │
   └─ scheduler/
       └─ project-scheduler/
           └─ src/project_scheduler/
               └─ worker.py     # 배치/스케줄러 엔트리
```

---

## Key Features & Patterns

- **FastAPI:** A modern, high-performance web framework for building APIs.
- **Dependency Injection:** Uses FastAPI's `Depends` system to manage dependencies, promoting loose coupling and testability. Dependencies like database sessions and repositories are "injected" into the layers that need them.
- **Standardized API Response:** All API responses follow a consistent format (`ApiResponse`) with `success`, `data`, and `error` fields, ensuring a predictable experience for clients.
- **Centralized Exception Handling:** Custom exceptions (`AppException`) are used for business logic errors. Global exception handlers catch these and other errors, formatting them into the standard `ApiResponse` format.
- **Repository Pattern:** Decouples the business logic from the data access layer. Services depend on abstract repository interfaces, and the concrete implementations (e.g., for SQLAlchemy) are injected at runtime.
- **Containerization:** `Docker` and `Docker Compose` are used to containerize and run all microservices, ensuring a consistent development and production environment.
- **Structured Logging:** Implements structured JSON logging using `python-json-logger`. A custom middleware logs details for every incoming request.

---

## How to Run

The entire application can be started using Docker Compose.

```bash
# Build and start all services in the background
docker-compose up --build -d
```

The API service will be available at `http://localhost:8000`.
