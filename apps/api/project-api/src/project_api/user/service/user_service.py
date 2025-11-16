# project_api/user/services/user_service.py
from sqlalchemy.orm import Session
from typing import Optional

from project_domain.core.user.user import NewUser, User
from project_domain.core.user.repository import AbstractUserRepository
from project_api.user.schemas import UserCreateRequest, UserResponse
from project_api.common.errors import AppException, ErrorCodes
import logging

logger = logging.getLogger(__name__)

class UserService:
    def __init__(self, db: Session, user_repo: AbstractUserRepository) -> None:
        self._db = db
        self._user_repo = user_repo

    def get_user(self, user_id: int) -> UserResponse:
        core_user = self._user_repo.find_by_id(user_id)
        if not core_user:
            raise AppException(
                ErrorCodes.USER_NOT_FOUND,
                detail={"user_id": user_id},
            )

        return UserResponse(
            id=core_user.id,
            username=core_user.username,
            email=core_user.email,
            created_at=core_user.created_at,
            updated_at=core_user.updated_at,
        )

    def create_user(self, payload: UserCreateRequest) -> UserResponse:
        logger.info(
            "Creating user",
            extra={
                "user_id": None,
                "payload": payload.dict(),
            }
        )
        existing = self._user_repo.find_by_username(payload.username)
        if existing:
            raise AppException(
                ErrorCodes.INVALID_REQUEST,
                detail={"field": "username", "reason": "이미 사용 중인 username 입니다."},
            )

        core_new_user = NewUser(username=payload.username, email=payload.email)
        core_user = self._user_repo.save(core_new_user)

        self._db.commit()

        return UserResponse(
            id=core_user.id,
            username=core_user.username,
            email=core_user.email,
            created_at=core_user.created_at,
            updated_at=core_user.updated_at,
        )

    def update_user(self, user: User) -> User:
        updated = self._user_repo.update(user)
        self._db.commit()
        return updated
