from __future__ import annotations

from logging.config import fileConfig

from sqlalchemy import create_engine, pool
from sqlalchemy.engine import Connection
from alembic import context

# 공통 설정 + Base import
from project_util.settings import settings
from project_domain.infra.db.base import Base  # 경로는 너 프로젝트에 맞게 수정

# Alembic Config 객체 (alembic.ini 읽는 애)
config = context.config

# 로깅 설정
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# ============================================================
# models_sqlalchemy 폴더 전체 자동 import
import importlib
import pkgutil


MODELS_PACKAGE = "project_domain.infra.db.models_sqlalchemy"
package = importlib.import_module(MODELS_PACKAGE)

for _, module_name, _ in pkgutil.iter_modules(package.__path__):
    importlib.import_module(f"{MODELS_PACKAGE}.{module_name}")


# autogenerate용 메타데이터
target_metadata = Base.metadata

# ============================================================

def get_url() -> str:
    """
    환경 변수나 별도 설정 파일을 쓰고 싶으면
    여기서 읽어서 리턴해도 됨.

    일단은 alembic.ini 의 sqlalchemy.url 을 기본으로 사용.
    """
    # return config.get_main_option("sqlalchemy.url")
    return settings.database_url


def run_migrations_offline() -> None:
    """'offline' 모드에서 마이그레이션 실행.

    엔진을 만들지 않고 URL 만으로 동작.
    """
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """'online' 모드에서 마이그레이션 실행.

    실제 DB 커넥션을 열어서 수행.
    """
    url = get_url()

    # SQLAlchemy 2.x 스타일 엔진 생성
    connectable = create_engine(
        url,
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        run_migrations_with_connection(connection)


def run_migrations_with_connection(connection: Connection) -> None:
    """
    실제로 Alembic이 쿼리를 실행하는 부분.
    별도 함수로 뺀 이유는 나중에 async 엔진 쓸 때도 재사용하기 좋음.
    """
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,      # 컬럼 타입 변경 감지 (원하면)
        compare_server_default=True,  # 서버 default 변경 감지 (원하면)
    )

    with context.begin_transaction():
        context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
