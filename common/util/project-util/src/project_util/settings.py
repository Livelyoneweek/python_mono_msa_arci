# common/util/project-common/src/project_common/settings.py
from __future__ import annotations

import os
from pathlib import Path

from pydantic_settings import BaseSettings
from pydantic import Field


# -------------------------------------------------------
# BASE_DIR: 프로젝트 루트 경로 (repo 최상단)
# __file__ → settings.py 파일 위치
# parents[4] 은 현재 경로 기준 4단계 위로 올라간 디렉토리를 의미
# -------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parents[4]


# export APP_ENV=local 또는 export APP_ENV=dev 이런 식으로 시작 환경 설정 가능
def _get_env_file() -> str:
    """"
    APP_ENV(environment variable)에 따라 사용할 .env 파일을 결정한다.
    """
    # 시스템 환경변수에서 APP_ENV 읽기
    exported_env = os.getenv("APP_ENV", None)

    # None 이면 기본값 local 사용
    effective_env = exported_env if exported_env else "local"

    # 선택된 .env 파일 경로
    env_path = BASE_DIR / "env" / f".env.{effective_env}"

    # 환경변수 디버그 출력
    print("============================================================")
    print(f"[Settings] Exported APP_ENV (raw OS value) : {exported_env}")
    print(f"[Settings] Effective APP_ENV used          : {effective_env}")
    print(f"[Settings] Loading .env file               : {env_path}")
    print("============================================================")

    return str(env_path)


class Settings(BaseSettings):
    """
    Pydantic BaseSettings:
    - .env 파일 또는 환경변수(OS_ENV)에서 값을 읽어와 필드에 자동 바인딩함
    - alias 옵션: 외부 환경변수 이름을 필드명과 매핑하기 위한 것
    """
    app_env: str = Field("local", alias="APP_ENV")
    database_url: str = Field(..., alias="DATABASE_URL")

    class Config:
        # BaseSettings가 사용할 .env 파일 경로 지정
        env_file = _get_env_file()
        env_file_encoding = "utf-8"


settings = Settings()
