from datetime import datetime

from openai.types.chat import ChatCompletionToolParam


def get_now_time():
    """获取当前时间"""
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")


get_now_time_schema: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": get_now_time.__name__,
        "description": "用于读取当前时间",
        "parameters": {"type": "object", "properties": {}},
    },
}
