# chat_create.py
"""OpenAI 调用封装：统一错误出口，带完整类型提示。"""

import logging
from collections.abc import Callable
from functools import wraps
from typing import (
    Concatenate,
    Literal,
    NotRequired,
    ParamSpec,
    Protocol,
    TypeVar,
    Unpack,
)

from openai import (
    APIConnectionError,
    AuthenticationError,
    BadRequestError,
    InternalServerError,
    OpenAI,
    OpenAIError,
    RateLimitError,
    Stream,
)
from openai.types import CreateEmbeddingResponse
from openai.types.chat import ChatCompletion, ChatCompletionChunk
from openai.types.chat import completion_create_params as ccp
from openai.types.embedding_create_params import EmbeddingCreateParams

from .client_create import client_create
from .models_config import ModelName, get_model_config

logger = logging.getLogger(__name__)

# P 保留被装饰函数的参数列表，R 保留其返回值
P = ParamSpec("P")
R = TypeVar("R")


class AskCreateParams(ccp.CompletionCreateParamsNonStreaming, total=False):
    model: str  # 把 SDK 里的 Required 放宽为可选：封装层已 setdefault


# 流式参数 TypedDict：公共字段（messages/tools/stream_options…）继承自 Streaming 版
class AskStreamParams(ccp.CompletionCreateParamsStreaming, total=False):
    model: str  # 同 AskCreateParams，放宽 Required
    stream: NotRequired[Literal[True]]  # 由封装层 setdefault("stream", True) 兜底
    # 说明：PEP 655 允许在子类里把继承来的 Required 键改写为 NotRequired


class AskEmbeddingParams(EmbeddingCreateParams, total=False):
    model: NotRequired[str]


class ChatError(Exception):
    """统一错误出口，携带可读信息与原始异常。"""

    def __init__(
        self,
        message: str,
        *,
        cause: BaseException | None = None,
        retryable: bool = False,
    ) -> None:
        super().__init__(message)
        self.cause: BaseException | None = cause
        self.retryable: bool = retryable


class _HasModelName(Protocol):
    """装饰器只依赖 model_name，用协议解耦，避免与具体类互相引用。"""

    model_name: str


# T 保留 self 的真实类型（如 ChatClient），同时约束它必须提供 model_name
T = TypeVar("T", bound=_HasModelName)

_ERROR_MAP: tuple[tuple[type[OpenAIError], str, bool], ...] = (
    (AuthenticationError, "认证失败，请检查 API Key", False),
    (RateLimitError, "触发限流，请稍后重试", True),
    (BadRequestError, "请求参数不合法", False),
    (InternalServerError, "服务端内部错误", True),
    (APIConnectionError, "网络连接失败", True),
)


def handle_openai_errors(
    func: Callable[Concatenate[T, P], R],
) -> Callable[Concatenate[T, P], R]:
    """把 OpenAI 异常翻译成 ChatError，只翻译不吞。"""

    @wraps(func)
    def wrapper(
        self: T,
        *args: P.args,
        **kwargs: P.kwargs,
    ) -> R:
        try:
            return func(self, *args, **kwargs)
        except OpenAIError as e:
            for exc_type, msg, retryable in _ERROR_MAP:
                if isinstance(e, exc_type):
                    logger.warning("%s | model=%s | %s", msg, self.model_name, e)
                    raise ChatError(msg, cause=e, retryable=retryable) from e
            logger.exception("未知 OpenAI 错误")
            raise ChatError(f"调用失败: {e}", cause=e) from e
        except Exception as e:  # 非预期错误也收口，但保留堆栈
            logger.exception("非预期错误")
            raise ChatError(f"非预期错误: {e}", cause=e) from e

    return wrapper


class ChatClient:
    """
    AI 调用封装
    - ask_create: 入参与 openai completions.create 一致
    - 错误统一收口为 ChatError；如需 (result, error) 风格用 ask_create_safe
    """

    def __init__(
        self,
        model_name: ModelName | str = ModelName.QWEN3_8_FLASH,
        client: OpenAI | None = None,
    ) -> None:
        self.model_name: str = str(model_name)
        # get_model_config 在这里先校验一次，非法模型尽早失败
        self.config = get_model_config(self.model_name)
        self.client: OpenAI = client or client_create(
            self.model_name
        )  # 可注入，便于测试

    @handle_openai_errors
    def ask_create(self, **kwargs: Unpack[AskCreateParams]) -> ChatCompletion:
        kwargs.setdefault("model", self.config.name)
        return self.client.chat.completions.create(**kwargs)

    # 在 ChatClient 中新增
    @handle_openai_errors
    def ask_stream(
        self, **kwargs: Unpack[AskStreamParams]
    ) -> Stream[ChatCompletionChunk]:
        kwargs.setdefault("model", self.config.name)
        kwargs.setdefault("stream", True)
        return self.client.chat.completions.create(**kwargs)

    @handle_openai_errors
    def ask_embedding(
        self, **kwargs: Unpack[AskEmbeddingParams]
    ) -> CreateEmbeddingResponse:
        kwargs.setdefault("model", self.config.name)
        return self.client.embeddings.create(**kwargs)
