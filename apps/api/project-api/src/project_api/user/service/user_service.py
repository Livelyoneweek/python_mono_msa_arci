# project_api/user/services/user_service.py
from sqlalchemy.orm import Session

from project_domain.core.user.user import NewUser, User
from project_domain.core.user.repository import AbstractUserRepository


class UserService:
    def __init__(self, db: Session, user_repo: AbstractUserRepository) -> None:
        self._db = db
        self._user_repo = user_repo

    def create_user(self, payload: NewUser) -> User:
        # 여기서 비즈니스 규칙 추가 가능
        # 예: username 중복 체크, 이벤트 발행 등
        user = self._user_repo.save(payload)
        self._db.commit()
        return user

    def update_user(self, user: User) -> User:
        updated = self._user_repo.update(user)
        self._db.commit()
        return updated
