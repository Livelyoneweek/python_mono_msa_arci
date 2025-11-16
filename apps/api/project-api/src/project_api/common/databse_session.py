# apps/api/project_api/db.py
from typing import Annotated, Generator
from project_domain.infra.db.session import SessionLocal
from sqlalchemy.orm import Session

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



