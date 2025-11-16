# apps/api/project_api/deps.py
from fastapi import Depends
from sqlalchemy.orm import Session

from project_domain.core.user.repository import AbstractUserRepository
from project_domain.infra.db.repo_impl.user_repository_impl import UserRepositoryImpl
from project_api.common.databse_session import get_db
from project_api.user.service.user_service import UserService

### user
def get_user_repository(db: Session = Depends(get_db)) -> AbstractUserRepository:
    return UserRepositoryImpl(db)


def get_user_service(
    db: Session = Depends(get_db),
    repo: AbstractUserRepository = Depends(get_user_repository),
) -> UserService:
    return UserService(db=db, user_repo=repo)




# 추가적인 종속성 주입 함수들은 여기에 작성