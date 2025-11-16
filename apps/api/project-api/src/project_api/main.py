# project_api/main.py
from fastapi import FastAPI

from project_api.user.controller.user_controller import router as user_router

app = FastAPI()

app.include_router(user_router)


def main():
    import uvicorn
    print("==============================")
    print("🚀 API Server Started")
    print("==============================")

    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()
