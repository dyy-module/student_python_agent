# day40 学习笔记 · 多工具与参数校验:让模型自己选对工具

## tools_schema 定义工具，每个工具一个描述schema。 工具列表 tools=[{'<schema>'}]
```json
{
    "type": "function", # type 固定function
    "function": { # function 定义
        "name": "get_current_weather", # function name。 模型会返回调用工具名称
        "description": "当你想查询指定城市的天气时非常有用。",# description 模型判断是否调用工具的依据
        "parameters": { # parameters 工具参数的定义
            "type": "object",# 工具参数类型，一般固定 object
            "properties": {# properties 属性列表
                "location": {
                    "type": "string",
                    "description": "城市或县区，比如北京市、杭州市、余杭区等。"
                }
            },
            "required": ["location"] # required 必填属性
        }
    }
}
```
## assistant 消息判断是否是工具
判断 res.choices[0].message.tool_calls  是否是数组

## 工具消息列表组织
 System Message -- 指引模型调用工具的策略
  User Message -- 用户的问题
  Assistant Message -- 模型返回的工具调用信息 
  Tool Message -- 工具的输出信息
  Assistant Message -- 模型总结的工具调用信息
  User Message -- 用户第二轮的问题
Assistant tool_calls 调用工具 id 必须与 tool 消息一一对应。这是模型识别工具结果的唯一标识。
如果不对称，可能会400

```json
[
    {
        "role": "system",
        "content": "你是一位A股投资专家，专业的回答所有问题"
    },
    {
        "role": "user",
        "content": "杭州今天的天气怎么样?并计算12+33 等于几"
    },
    {
        "role": "assistant",
        "content": "",
        "tool_calls": [
            {
                "id": "call_c431ac0f18fc4d53adb5acda",
                "function": {
                    "arguments": "{\"city\": \"杭州\"}",
                    "name": "get_weather"
                },
                "type": "function"
            },
            {
                "id": "call_2c0621ecaa8d4e9bbef1cc53",
                "function": {
                    "arguments": "{\"a\": 12, \"b\": 33}",
                    "name": "math_add"
                },
                "type": "function"
            }
        ]
    },
    {
        "role": "tool",
        "content": "{\"city\": \"\\u676d\\u5dde\", \"temperature\": 4.8, \"windspeed\": 1.5, \"weathercode\": 2, \"temp_max\": 4.8, \"temp_min\": -6.3}",
        "tool_call_id": "call_c431ac0f18fc4d53adb5acda"
    },
    {
        "role": "tool",
        "content": "45",
        "tool_call_id": "call_2c0621ecaa8d4e9bbef1cc53"
    },
    {
        "role": "assistant",
        "content": "已为您查询完毕，结果如下：\n\n## 🌤 杭州今日天气\n- **天气状况**：多云\n- **当前气温**：4.8°C\n- **今日气温范围**：-6.3°C ~ 4.8°C\n- **风速**：1.5（微风）\n\n天气较冷，昼夜温差大，外出请注意保暖防寒。❄️\n\n## 🧮 计算结果\n**12 + 33 = 45**\n\n---\n顺便提醒一句：作为A股投资者，寒冷天气下可关注一下供暖、燃气、羽绒服等\"冷冬概念\"板块的季节性机会。如有投资相关问题，欢迎随时咨询！📈"
    }
]
```

## 校验问题
大模型具有随机性，所以需要校验
方法是否 存在列表里
方法参数是否符合要求。

### 参数校验，jsonschema
参考 beyond/jsonschema.md

## 两行自检
①我说不出出处的知识点:无
②学了但没落进任何行为的知识点: jsonschema Draft202012Validator 和 is_valid