from functools import lru_cache
from pathlib import Path

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE, env_file_encoding="utf-8", extra="ignore"
    )

    dashscope_api_key: str = Field(default="", description="DashScope API Key")
    debug: bool = False

    @field_validator("dashscope_api_key")  # ① 声明：这个函数校验哪个字段
    @classmethod  # ② Pydantic v2 要求 validator 必须是类方法
    def _require_key(cls, v: str) -> str:  # ③ v 是已经解析好的字段值
        if not v:
            raise ValueError("缺少 DASHSCOPE_API_KEY，请检查 .env 或环境变量")
        return v  # ⑤ 必须返回校验后的值


@lru_cache
def get_settings() -> Settings:
    return Settings()
