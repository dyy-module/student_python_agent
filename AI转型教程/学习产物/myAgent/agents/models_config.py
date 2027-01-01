# models_config.py
from dataclasses import dataclass
from enum import StrEnum

_BASE_URL = (
    "https://ws-l9ip5sskm8s5scpy.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)


class ModelName(StrEnum):
    QWEN3_8_FLASH = "qwen3_8_flash"
    QWEN4_MAX = "qwen4_max"
    GLM_5_4 = "glm_5_4"
    qwen37_text_embedding = "qwen3.7_text_embedding"


@dataclass(frozen=True)
class ModelConfig:
    name: str  # 真实模型名，如 "qwen3.8-flash"
    base_url: str = _BASE_URL
    api_key_env: str = "dashscope_api_key"  # 不同厂商可用不同 key
    timeout: float = 60.0
    max_retries: int = 2


MODELS_CONFIGS: dict[ModelName, ModelConfig] = {
    ModelName.QWEN3_8_FLASH: ModelConfig(name="qwen3.8-flash"),
    ModelName.QWEN4_MAX: ModelConfig(name="qwen4-max"),
    ModelName.GLM_5_4: ModelConfig(name="glm-5.4"),
    ModelName.qwen37_text_embedding: ModelConfig(name="qwen3.7-text-embedding"),
}


class UnknownModelError(ValueError):
    """所选模型不在配置列表中"""


def get_model_config(model_name: str) -> ModelConfig:
    try:
        key = ModelName(model_name)
    except ValueError as e:
        raise UnknownModelError(
            f"未知模型 {model_name!r}，可选：{list(MODELS_CONFIGS)}"
        ) from e
    return MODELS_CONFIGS[key]
