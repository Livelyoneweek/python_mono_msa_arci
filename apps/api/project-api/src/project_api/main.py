# project_api/main.py
from fastapi import FastAPI

from project_api.user.controller.user_controller import router as user_router
from project_api.common.exception_handlers import register_exception_handlers
from project_api.config.logging.logging_config import setup_logging
from project_api.config.logging.middleware import RequestLoggingMiddleware

app = FastAPI()

setup_logging()
app.add_middleware(RequestLoggingMiddleware)
register_exception_handlers(app)
app.include_router(user_router)


def main():
    import uvicorn
    print("==============================")
    print("🚀 API Server Started")
    print("==============================")

    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()
