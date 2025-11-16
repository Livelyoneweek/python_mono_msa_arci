from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from project_domain.infra.db.base import Base


class UserModel(Base):
    __tablename__ = "tb_user"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), nullable=True)
