def math_add(a: float, b: float) -> float:
    return a + b


math_add_schema = {
    "type": "function",
    "function": {
        "name": "math_add",
        "description": "输入 a, b 都为数字，输出相加结果",
        "paramerters": {
            "type": "object",
            "properties": {"a": {"type": "float"}, "b": {"type": "float"}},
            "required": ["a", "b"],
        },
    },
}
