# day38 学习笔记 · Function Calling 入门:工具 schema 定义与 tool_calls 识别

## json schema
json schema 是一种用json写成的数据契约：它不描述具体数据，而是描述数据应该长什么样——有哪些字段、什么类型、是否必填、取值范围、彼此关系，以及不符合时如何报错。当前稳定版本是 Draft 2020-12，也是绝大多数新项目的推荐默认版本

### 一份 JSON Schema 的顶层结构
每个 Schema 本身就是一个 JSON 对象。最重要的顶层关键字是 $schema、$id、type 和 properties/required 这些结构定义
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.com/schemas/order.json",
  "title": "Order",
  "description": "一笔订单的结构定义",
  "type": "object",
  "properties": { "...": "..." },
  "required": ["orderId", "amount"],
  "additionalProperties": false
}
```

### 关键字
type:限定实例的 JSON 类型：string、number、integer、boolean、array、object、null。也可以写成数组表示“可空”或多类型
properties	定义每个已知字段的子 Schema
required	列出必须出现的字段名，值为字符串数组
additionalProperties	控制是否允许出现 properties 中未声明的字段；false 禁止，Schema 则对额外字段施加约束
patternProperties	用正则匹配字段名，适用于动态键名场景
minProperties / maxProperties	限制字段数量

## 为什么llm tools 传递不需要顶层关键字
schema 是“方言声明”，不是数据约束。通常只接受一个受限的 schema 子集。

## 模型如何使用工具
```python
from my_chat import MyChat

func_stock_hist_tool_scheam = {  # 方法schema 定义
    "type": "function",  # 类型 固定function
    "function": {
        "name": "get_stock_history",  # 方法名
        "description": "获取A股个股历史日线行情，返回最近N条记录和摘要统计",  # 描述，ai决策是否使用的关键
        "parameters": {  # 入参类型定义
            "type": "object",  # type 参数类型
            "properties": {  # 参数
                "symbol": {"type": "string", "description": "6位股票代码，如 002594"},
                "start_date": {"type": "string", "description": "开始日期 YYYYMMDD"},
                "end_date": {"type": "string", "description": "结束日期 YYYYMMDD"},
                "adjust": {
                    "type": "string",
                    "enum": ["qfq", "hfq", ""],
                    "default": "qfq",
                },
                "max_rows": {
                    "type": "integer",
                    "default": 10,
                    "description": "最多返回行数",
                },
            },
            "required": ["symbol"],  # 是否必填，注意层级在parameters 里
        },
    },
}
chat = MyChat()
res, err = chat.ask_create(
    msgs=[{"role": "user", "content": "如何看待最近 比亚迪股票 "}],
    tools=[func_stock_hist_tool_scheam],  # 方法集传入
)

if err:
    print(err)
else:
    res_message = res.choices[0].message

    if res_message.tool_calls is None:  # 判断是否调用工具
        print(res_message.content)
    else:
        # 可能调用多个工具tool_calls 是list
        tools_usage = "\n".join(
            [
                f"id:{r.id},name:{r.function.name},arguments:{r.function.arguments}"
                for r in res_message.tool_calls
            ]
        )
        print(f"调用工具\n{tools_usage}")

```
### 上述示例 大模型调用工具 返回的数据示例
```json
{
    "id": "chatcmpl-3cda0e1f-54c9-9480-8240-c8bce24b3e5f",
    "choices": [
        {
            "finish_reason": "tool_calls",
            "index": 0,
            "logprobs": null,
            "message": {
                "content": "",
                "refusal": null,
                "role": "assistant",
                "annotations": null,
                "audio": null,
                "function_call": null,
                "tool_calls": [
                    {
                        "id": "call_925e0dcc91a84bee9ebf4804",
                        "function": {
                            "arguments": "{\"symbol\": \"002594\", \"start_date\": \"20240101\", \"end_date\": \"20251231\", \"adjust\": \"qfq\", \"max_rows\": 20}",
                            "name": "get_stock_history"
                        },
                        "type": "function",
                        "index": 0
                    }
                ],
                "reasoning_content": "用户想了解比亚迪股票近况。比亚迪A股代码是002594。我需要调用get_stock_history工具获取历史行情数据。时间范围：用户说\"近况\"，我应该获取最近的数据。当前日期我不确定，但可以设置一个较宽的范围，比如从2024年初到现在，或者用max_rows控制返回行数。\n\n我需要设置start_date和end_date。由于不知道当前确切日期，我可以设置一个较近的范围。让我用start_date=\"20240101\"，end_date不填或填一个较远的日期，max_rows设为比如20条，看最近的记录。\n\n实际上工具参数是可选的，我可以只传symbol和max_rows。但为了获取近期数据，我应该设置合理的时间范围。让我设置end_date为较远日期比如20251231，start_date为20250101，max_rows=20，这样能看到最近20个交易日的数据。\n\n不过我不确定当前日期。安全起见，设置start_date=\"20240101\"，end_date=\"20251231\"，max_rows=20，qfq前复权。\n\n让我调用工具。"
            }
        }
    ],
    "created": 1797391082,
    "model": "qwen3.8-flash",
    "object": "chat.completion",
    "metadata": null,
    "moderation": null,
    "service_tier": null,
    "system_fingerprint": null,
    "usage": {
        "completion_tokens": 358,
        "prompt_tokens": 661,
        "total_tokens": 1019,
        "completion_tokens_details": {
            "accepted_prediction_tokens": null,
            "audio_tokens": null,
            "reasoning_tokens": 260,
            "rejected_prediction_tokens": null,
            "text_tokens": 97
        },
        "prompt_tokens_details": {
            "audio_tokens": null,
            "cache_write_tokens": null,
            "cached_tokens": 0,
            "image_tokens": null,
            "text_tokens": 661
        }
    }
}
```
## 多次测试，llm校验外层的数据格式，内部错误似乎不校验，也有可能正确
```json
{
    "type": "function", # 类型 固定function
    "function": {}
}
```

## 两行自检
①我说不出出处的知识点:JSON Schema 扩展关键字（外部资料）、tools.py 的 pandas/numpy（清单外）。
②学了但没落进任何行为的知识点:无
