# day39 学习笔记 · Function Calling 执行:解析 tool_calls → 本地执行 → 回填 → 二次请求
## tool_calls
```json
{
    "id": "chatcmpl-3cda0e1f-54c9-9480-8240-c8bce24b3e5f",
    "choices": [
        {
            "finish_reason": "tool_calls",
            "message": {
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
            }
        }
    ]
}
```
### 判断模型是不是掉tool,常用写法
```text
    res_output = response.choices[0].message
    if res_output.tool_calls is not None:
```

### tool_calls 重要值
    id: 模型识别返回值的唯一方式
    function.name: 模型返回需要调用的方法名
    function.arguments: 模型返回，调用对应工具的参数，类型是 json string,需要json.loads()解析

### tool_calls 记忆处理
    模型返回的 tool_calls 不能直接放入记忆，类型是 ChatCompletionMessageFunctionToolCall 的类
    需要转成dict, 一般调用 tool_calls.model_dump(exclude_none=True),需要兜底
```python
from typing import Any, Dict, List, Optional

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
    #   处理完msg ={'role':'assistant','content':'','tool_calls':_normalize_tool_calls(tool_calls) }
```

###  tool_calls 调用工具 注意事项
1. tool_calls 可能返回不在返回内的工具，需要兜底
2. arguments 参数可能补全，调用前需要单独校验
3. 调用完需要判断工具返回数据是否完整，不完整模型可能重试

### 调完工具message 处理
- 格式{'role':'tool','tool_call_id':'必须一一对应','content':'工具返回数据，注意json.dumps(x, ensure_ascii=False) 处理为字符串' }
- 如果工具返回不符合预期如何处理：
    处理成错误信息，格式可以为 {"error": {...}, "retryable": True}，放入message,继续调用模型
- 为什么：
    多 tool call 场景下，OpenAI 要求每个 tool_call 都必须有对应的 role: "tool" 消息回应，否则下一次 API 调用 → 400 invalid_request_error：...
    失败的那个 tool 也要回一条 role: "tool" 的 error 消息（这是协议要求，不是可选项）；只要错误是 retryable 的，就把三条结果一起回给模型继续跑；只有全局不可恢复错误（认证、context、代码 bug、重试耗尽）才终止。
    好处：模型会根据错误信息决定是重调 还是继续输出，比代码处理更灵活

### 决策表：什么情况继续，什么情况终止
错误类型	例子	行为	理由
瞬时/可重试	网络超时、rate limit、5xx	回 error（retryable: true），继续；可选退避重试	其他两个结果已拿到，重跑无意义
参数/语义错误	symbol="abc"、股票代码不存在	回 error（retryable: true），继续	LLM 能自行改参数或换工具
工具未找到	LLM 幻觉了工具名	回 error（retryable: false），继续或终止	视策略；继续时 LLM 通常会纠正
认证/配额失败	401、余额不足	终止	所有工具都会挂，重试无意义
context 超限	三个结果拼起来超窗口	终止或截断	再多一轮也放不下
schema 与签名不符	代码 bug	终止 + 告警	需要人修，LLM 改不了
事务性不一致	改了 A 失败 B 需回滚	终止	Agent 场景较少见，但要注意
循环耗尽	同一工具连续失败 N 次	终止	防无限重试


## 两行自检
①我说不出出处的知识点: 
jsonschema 还没有具体学习，只是贴过来了
②学了但没落进任何行为的知识点: 无
