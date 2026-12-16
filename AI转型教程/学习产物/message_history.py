"""多轮对话消息管理模块。

提供 MessageHistory 类，用于管理对话消息历史、
助手消息的 token 统计，以及基于 token 限制的上下文截断。
"""

from typing import Any, Dict, List, Optional  # noqa: UP035


def _normalize_tool_calls(tool_calls: Any) -> Optional[List[Dict[str, Any]]]:
    """格式化tool_calls"""
    if not tool_calls:
        return None

    if not isinstance(tool_calls, (list, tuple)):
        tool_calls = [tool_calls]

    normalized: List[Dict[str, Any]] = []

    for tc in tool_calls:
        if isinstance(tc, dict):
            normalized.append(tc)
        elif hasattr(tc, "model_dump"):
            normalized.append(tc.model_dump(exclude_none=True))
        elif hasattr(tc, "dict") and callable(tc.dict):
            # 兼容 pydantic v1
            normalized.append(tc.dict(exclude_none=True))
        else:
            raise TypeError(f"unsupported tool_call type: {type(tc)}")
    return normalized or None


class MessageHistory:
    """管理多轮对话消息和 token 统计。

    内部维护消息列表和助手消息的 usage 信息，
    提供只读的历史消息接口和累计 token 统计。
    """

    def __init__(self, messages=None) -> None:
        self.__messages: List[Dict[str, Any]] = messages or []
        self.__usages: List[Dict[str, int]] = []

    def add_system(self, content: str) -> Dict[str, str]:
        """添加系统消息。

        Args:
            content: 系统提示词内容。
        """
        msg = {"role": "system", "content": content}
        self.__messages.append(msg)
        return msg

    def add_user(self, content: str) -> Dict[str, str]:
        """添加用户消息。

        Args:
            content: 用户消息内容。
        """
        msg = {"role": "user", "content": content}
        self.__messages.append(msg)
        return msg

    def add_assistant(
        self, content: Optional[str], usage: Any = None, tool_calls: Any = None
    ) -> Dict[str, Any]:
        """添加助手消息，并可选记录 usage。

        Args:
            content: 助手回复内容。
            usage: 模型返回的 token 统计信息，如 prompt_tokens、completion_tokens。
        """
        normalized = _normalize_tool_calls(tool_calls)
        msg = {"role": "assistant", "content": content}
        if normalized:
            msg["tool_calls"] = normalized
        self.__messages.append(msg)
        if usage:
            if isinstance(usage, dict):
                self.__usages.append(usage)
            else:
                self.__usages.append(
                    {
                        "total_tokens": usage.total_tokens,
                        "prompt_tokens": usage.prompt_tokens,
                        "completion_tokens": usage.completion_tokens,
                    }
                )
        return msg

    def add_tool(self, content: str, tool_call_id: str) -> Dict[str, Any]:
        """添加用户消息。

        Args:
            content: 用户消息内容。
        """
        if not tool_call_id:
            raise ValueError("缺失tool_call_id")
        msg = {
            "role": "tool",
            "content": content,
            "tool_call_id": tool_call_id,
        }
        self.__messages.append(msg)
        return msg

    def get(self) -> List[Dict[str, str]]:
        """返回历史消息，仅暴露 role 和 content。

        Returns:
            由 role 和 content 组成的消息列表。
        """
        cleaned: List[Dict[str, Any]] = []
        for m in self.__messages:
            entry: Dict[str, Any] = {"role": m["role"], "content": m["content"]}
            if m["role"] == "assistant" and m.get("tool_calls"):
                entry["tool_calls"] = m["tool_calls"]
            if m["role"] == "tool":
                entry["tool_call_id"] = m["tool_call_id"]
            cleaned.append(entry)
        return cleaned

    @property  # property 修饰符，超前。property没有魔法
    def total_prompt_tokens(self) -> int:
        """累计 prompt token 数。

        Returns:
            所有助手消息 usage 中 prompt_tokens 的总和。
        """
        return sum(u.get("prompt_tokens", 0) for u in self.__usages)

    @property
    def total_completion_tokens(self) -> int:
        """累计 completion token 数。

        Returns:
            所有助手消息 usage 中 completion_tokens 的总和。
        """
        return sum(u.get("completion_tokens", 0) for u in self.__usages)

    @property
    def total_tokens(self) -> int:
        """累计总 token 数。

        Returns:
           total_tokens 之和。
        """
        return sum(u.get("total_tokens", 0) for u in self.__usages)

    def del_last(self):
        """删除最后一条消息"""
        self.__messages.pop()

    def clear(self) -> None:
        """清空所有消息和 usage 记录。"""
        self.__messages.clear()
        self.__usages.clear()
