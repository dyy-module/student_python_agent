from functools import lru_cache

from core import get_settings
from models_config import get_model_config
from openai import OpenAI


@lru_cache(maxsize=None)
def client_create(model_name: str) -> OpenAI:
    """根据模型名称 初始化client"""
    cfg = get_model_config(model_name)
    settings = get_settings()
    api_key = getattr(settings, cfg.api_key_env)
    if not api_key:
        raise ValueError(f"缺少环境变量 {cfg.api_key_env}")
    return OpenAI(
        api_key=api_key,
        base_url=cfg.base_url,
        timeout=cfg.timeout,
        max_retries=cfg.max_retries,
    )


def reset_clients() -> None:
    """测试或切换配置后清空缓存"""
    client_create.cache_clear()
