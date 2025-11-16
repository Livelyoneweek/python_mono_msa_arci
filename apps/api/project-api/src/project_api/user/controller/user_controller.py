from fastapi import APIRouter, Depends

from project_api.common.dependency_injection import get_user_service
from project_api.user.service.user_service import UserService
from project_api.user.schemas import UserCreateRequest, UserResponse
from project_api.common.response import ApiResponse, success_response

router = APIRouter(prefix="/user")


@router.post("", response_model=ApiResponse[UserResponse])
def create_user(
    payload: UserCreateRequest,
    service: UserService = Depends(get_user_service),
) -> ApiResponse[UserResponse]:
    user_response = service.create_user(payload)
    return success_response(user_response)


@router.get("/{user_id}", response_model=ApiResponse[UserResponse])
def get_user(
    user_id: int,
    service: UserService = Depends(get_user_service),
) -> ApiResponse[UserResponse]:
    user_response = service.get_user(user_id)
    return success_response(user_response)
