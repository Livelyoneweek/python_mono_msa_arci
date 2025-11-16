# project_api/common/response.py
from __future__ import annotations

from typing import Generic, TypeVar
from pydantic import BaseModel, Field

T = TypeVar("T")


class ApiError(BaseModel):
    code: str = Field(..., description="에러 코드 (예: USER_NOT_FOUND)")
    message: str = Field(..., description="에러 메시지")
    detail: dict | None = Field(
        default=None,
        description="추가 디테일 (필요 시)",
    )


class ApiResponse(BaseModel, Generic[T]):
    success: bool = Field(..., description="성공 여부")
    data: T | None = Field(default=None, description="성공 시 데이터")
    error: ApiError | None = Field(default=None, description="실패 시 에러 정보")


def success_response(data: T) -> ApiResponse[T]:
    return ApiResponse(success=True, data=data, error=None)


def error_response(code: str, message: str, detail: dict | None = None) -> ApiResponse[None]:
    return ApiResponse(
        success=False,
        data=None,
        error=ApiError(code=code, message=message, detail=detail),
    )
