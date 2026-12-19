from typing import Any

from get_now_time import get_now_time, get_now_time_schema
from get_weather import get_weather, get_weather_schema
from jsonschema import ValidationError, validate
from math_add import math_add, math_add_schema

tools = {
    "get_now_time": get_now_time,
    "get_weather": get_weather,
    "math_add": math_add,
}
tools_schema_map = {
    "get_now_time": get_now_time_schema,
    "get_weather": get_weather_schema,
    "math_add": math_add_schema,
}
tools_schema = tools_schema_map.values()


def _validate_args(schema: dict, args: dict) -> list[str]:
    """返回错误列表，空列表=通过。"""
    errors = []
    try:
        validate(instance=args, schema=schema["function"]["parameters"])
    except ValidationError as e:
        # 逐字段报错，比只报第一条更有用
        for err in sorted(e.context or [e], key=lambda x: list(x.path)):
            path = ".".join(map(str, err.path)) or "<root>"
            errors.append(f"{path}: {err.message}")
    return errors


def handle_tool(tool_name: str, args: Any):
    """
    分发工具
    校验工具是否存在
    校验参数是否合法
    """

    if tool_name not in tools:
        raise ValueError(f"未找到对应方法: {tool_name}")
    errs = _validate_args(tools_schema_map[tool_name], args)
    if len(errs):
        return {"error": "invalid args", "details": errs}
    return tools[tool_name](args)
