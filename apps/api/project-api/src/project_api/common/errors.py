# project_api/common/errors.py
from __future__ import annotations

from http import HTTPStatus
from dataclasses import dataclass


@dataclass(frozen=True)
class ErrorCode:
    http_status: int
    code: str
    message: str


class ErrorCodes:
    # 400 계열
    INVALID_REQUEST = ErrorCode(
        http_status=HTTPStatus.BAD_REQUEST,
        code="INVALID_REQUEST",
        message="요청 파라미터가 올바르지 않습니다.",
    )

    # 404 계열
    USER_NOT_FOUND = ErrorCode(
        http_status=HTTPStatus.NOT_FOUND,
        code="USER_NOT_FOUND",
        message="사용자를 찾을 수 없습니다.",
    )

    # 500 계열
    INTERNAL_SERVER_ERROR = ErrorCode(
        http_status=HTTPStatus.INTERNAL_SERVER_ERROR,
        code="INTERNAL_SERVER_ERROR",
        message="서버 내부 오류가 발생했습니다.",
    )


class AppException(Exception):
    """
    도메인/서비스 계층에서 던질 공통 비즈니스 예외.
    스프링의 BusinessException 비슷한 역할.
    """

    def __init__(self, error: ErrorCode, *, detail: dict | None = None) -> None:
        super().__init__(error.message)
        self.error = error
        self.detail = detail

    @property
    def status_code(self) -> int:
        return self.error.http_status

    @property
    def code(self) -> str:
        return self.error.code

    @property
    def message(self) -> str:
        return self.error.message
