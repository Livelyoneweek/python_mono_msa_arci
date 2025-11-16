# project_api/common/exception_handlers.py
from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from project_api.common.response import error_response
from project_api.common.errors import AppException, ErrorCodes


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        # 비즈니스 예외
        body = error_response(
            code=exc.code,
            message=exc.message,
            detail=exc.detail,
        ).model_dump()
        return JSONResponse(status_code=exc.status_code, content=body)

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        # FastAPI/Pydantic 바인딩 에러
        detail = {"errors": exc.errors()}
        body = error_response(
            code=ErrorCodes.INVALID_REQUEST.code,
            message=ErrorCodes.INVALID_REQUEST.message,
            detail=detail,
        ).model_dump()
        return JSONResponse(
            status_code=ErrorCodes.INVALID_REQUEST.http_status,
            content=body,
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        # FastAPI에서 직접 raise HTTPException 한 경우도 공통 포맷으로 감싸줌
        detail = {"detail": exc.detail}
        body = error_response(
            code=ErrorCodes.INTERNAL_SERVER_ERROR.code,
            message=str(exc.detail),
            detail=detail,
        ).model_dump()
        return JSONResponse(status_code=exc.status_code, content=body)

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        # 예상 못 한 모든 에러 → 500 통합
        body = error_response(
            code=ErrorCodes.INTERNAL_SERVER_ERROR.code,
            message=ErrorCodes.INTERNAL_SERVER_ERROR.message,
        ).model_dump()
        return JSONResponse(
            status_code=ErrorCodes.INTERNAL_SERVER_ERROR.http_status,
            content=body,
        )
