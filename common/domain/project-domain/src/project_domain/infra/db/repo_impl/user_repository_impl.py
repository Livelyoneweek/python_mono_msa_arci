from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from project_domain.core.user.user import User as CoreUser, NewUser
from project_domain.core.user.repository import AbstractUserRepository
from project_domain.infra.db.models_sqlalchemy.user import UserModel

from datetime import datetime, timezone


class UserRepositoryImpl(AbstractUserRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def _to_core(self, orm_user: UserModel) -> CoreUser:
        return CoreUser(
            id=orm_user.id,
            username=orm_user.username,
            email=orm_user.email,
            created_at=orm_user.created_at,
            updated_at=orm_user.updated_at,
        )

    def save(self, user: NewUser) -> CoreUser:
        now = datetime.now(timezone.utc)
        orm_user = UserModel(
            username=user.username,
            email=user.email,
            created_at=now,
            updated_at=now,
        )
        self._session.add(orm_user)
        self._session.flush()
        self._session.refresh(orm_user)
        return self._to_core(orm_user)

    def update(self, user: CoreUser) -> CoreUser:
        orm_user = self._session.get(UserModel, user.id)
        if orm_user is None:
            raise ValueError(f"User(id={user.id}) not found for update")

        orm_user.username = user.username
        orm_user.email = user.email
        orm_user.updated_at = datetime.now(timezone.utc)

        self._session.flush()
        self._session.refresh(orm_user)
        return self._to_core(orm_user)

    def find_by_id(self, user_id: int) -> Optional[CoreUser]:
        orm_user = self._session.get(UserModel, user_id)
        if orm_user is None:
            return None
        return self._to_core(orm_user)

    def find_by_username(self, username: str) -> Optional[CoreUser]:
        stmt = select(UserModel).where(UserModel.username == username)
        orm_user = self._session.scalar(stmt)
        if orm_user is None:
            return None
        return self._to_core(orm_user)