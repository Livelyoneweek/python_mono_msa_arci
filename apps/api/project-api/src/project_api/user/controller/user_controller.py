
from fastapi import APIRouter, Depends
from project_domain.core.user.user import NewUser, User
from common.dependency_injection import get_user_service
from project_api.user.service.user_service import UserService

router = APIRouter(prefix="/usr")

@router.post("", response_model=User)
def create_user(
    payload: NewUser,
    service: UserService = Depends(get_user_service),
):
    return service.create_user(payload)


@router.get("/{user_id}", response_model=User | None)
def get_user(
    user_id: int,
    service: UserService = Depends(get_user_service),
):
    return service.get_user(user_id)
