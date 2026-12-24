import json
from typing import Any


def _normalize_tool_calls(tool_calls: Any) -> list[dict[str, Any]] | None:
    """格式化tool_calls"""
    if not tool_calls:
        return None

    if not isinstance(tool_calls, (list, tuple)):
        tool_calls = [tool_calls]

    normalized: list[dict[str, Any]] = []

    for d in tool_calls:
        if isinstance(d, dict):
            normalized.append(d)
        elif hasattr(d, "model_dump"):
            # exclude_none=True 是 Pydantic model_dump() 方法中的一个参数，
            # 其作用是在将模型转换为字典时，自动排除所有值为 None 的字段。
            r = d.model_dump(exclude_none=True)
            normalized.append(
                {"id": r["id"], "function": r["function"], "type": r["type"]}
            )
        else:
            raise TypeError(f"tool_call 类型错误：{type(tool_calls)}")
    return normalized


class MessageHistory:
    """
    模型历史消息
    init: 初始化 消息列表，可以是空。初始化 usage 记录列表
    add_system: 添加system消息
    add_user: user 回填
    add_assistant:  assistant回填: content,usage,tools_call
    add_tool: tool信息回填
    total_prompt_tokens: 累计输出token
    total_completion_tokens：累计输入token
    total_tokens：累计总token
    usage_tokens_sum: 统计总token使用
    del_last_message: 删除末尾消息，默认条数1
    claer_message: 恢复初始化消息
    """

    def __init__(self, init_msgs) -> None:
        self.history = init_msgs if isinstance(init_msgs, list) else []
        self.usage = []
        self.init_msgs = init_msgs or []

    def add_system(self, msg: str) -> None:
        """添加 sys 信息，信息不能为空"""
        if isinstance(msg, str) and msg.strip():
            self.history.append({"role": "system", "content": msg})
        else:
            print("system 消息不正确")

    def add_user(self, msg: str) -> None:
        """添加 user 信息，信息不能为空"""
        if isinstance(msg, str) and msg.strip():
            self.history.append({"role": "user", "content": msg})
        else:
            print("user 消息不正确")

    def add_assistant(
        self, *, content: str = "", usage: Any = None, tool_calls: Any = None
    ):
        """
        添加 assistnt 消息，
        如果有usage，存储，用于统计
        处理tool_calls 并存储
        """
        normalized = _normalize_tool_calls(tool_calls)
        msg: dict[str, Any] = {"role": "assistant", "content": content}
        if normalized is not None:
            msg["tool_calls"] = normalized

        if usage:
            if isinstance(usage, dict):
                self.usage.append(usage)
            elif hasattr(usage, "model_dump"):
                self.usage.append(usage.model_dump(exclude_none=True))
            else:
                raise TypeError(f"检测usage{type(usage)}")
        self.history.append(msg)

    def add_tool(self, msg: Any, tool_call_id: str) -> None:
        """添加 tool 消息"""
        if not tool_call_id:
            raise ValueError("tool_call_id 缺失")
        if isinstance(msg, str):
            content = msg
        else:
            try:
                content = json.dumps(msg, ensure_ascii=False)
            except json.JSONDecodeError as err:
                raise TypeError(f"msg类型问题:{err}")
        msg = {"role": "tool", "tool_call_id": tool_call_id, "content": content}
        self.history.append(msg)

    def get_message(self):
        """获取干净的历史记录"""
        result = []
        for d in self.history:
            msg = {"role": d["role"], "content": d["content"]}
            if d["role"] == "assistant" and d.get("tool_calls"):
                msg["tool_calls"] = d.get("tool_calls")
            elif d["role"] == "tool" and d.get("tool_call_id"):
                msg["tool_call_id"] = d.get("tool_call_id")
            result.append(msg)
        return result

    @property
    def total_prompt_tokens(self) -> float:
        """累计 prompt token 数。

        Returns:
            所有助手消息 usage 中 prompt_tokens 的总和。
        """
        return sum(u.get("prompt_tokens", 0) for u in self.usage)

    @property
    def total_completion_tokens(self) -> float:
        """累计 completion token 数。

        Returns:
            所有助手消息 usage 中 completion_tokens 的总和。
        """
        return sum(u.get("completion_tokens", 0) for u in self.usage)

    @property
    def total_tokens(self) -> float:
        """累计总 token 数。

        Returns:
           total_tokens 之和。
        """
        return sum(u.get("total_tokens", 0) for u in self.usage)

    def del_last_message(self, idx: int | None = None) -> None:
        """删除消息，指定位置，默认最后一条，用于错误回滚"""
        idx = idx if isinstance(idx, int) and idx > 0 else (len(self.history) - 1)
        self.history = self.history[:idx]

    def claer_message(self):
        """重置 初始化消息"""
        self.history = self.init_msgs
        self.usage = self.usage
