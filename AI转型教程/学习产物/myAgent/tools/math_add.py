from openai.types.chat import ChatCompletionToolParam


def math_add(a: float, b: float) -> float:
    return a + b


math_add_schema: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "math_add",
        "description": "输入 a, b 都为数字，输出相加结果",
        "parameters": {
            "type": "object",
            "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
            "required": ["a", "b"],
        },
    },
}
