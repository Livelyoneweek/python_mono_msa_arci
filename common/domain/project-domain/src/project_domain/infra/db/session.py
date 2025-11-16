from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from project_util.settings import settings
from project_domain.infra.db.base import Base

engine = create_engine(
    settings.database_url,
    echo=False,
    future=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)
