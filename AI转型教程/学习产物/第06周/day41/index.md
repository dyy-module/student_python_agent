# day41 学习笔记 · 综合项目日:带工具调用的流式命令行助手(学习者本人填写)
## 流式 响应参数说明
流式响应中的 delta 对象包含以下字段：
    reasoning_content：模型推理过程的文本内容
    content:模型回答的文本内容
    tool_calls：工具调用信息
        id:模式识别工具回流的唯一标识
        name:调用的方法
        arguments: 调用方法的参数
流式输出里    
- 同一个工具，只有第一条数据里含有 id name
- arguments是以片段输出的，需要手动拼接完再解析。无法单独解析
- 流式输出里，一次性返回多个工具调用的话，需要根据index 读取分类完整的工具信息。因为可能会混着返回
- content 也是片段输出的，需要累加后放入记忆。tool_calls同，需要拼接完后放入

## 拼接代码片段
代码参考 assistant_cli.py
```text

    final_tool_calls = {}  # 工具调用信息
    content_all = ""  # 消息总和，用于记录

    for chunk in res_stream:
        if not chunk.choices:
            continue
        delta = chunk.choices[0].delta

        if delta.content:
            content_all += delta.content
            yield delta.content

        if delta.tool_calls:
            for tool_call in delta.tool_calls:
                index = tool_call.index
                if index not in final_tool_calls:
                    final_tool_calls[index] = tool_call
                    final_tool_calls[index].function.arguments = (
                        tool_call.function.arguments or ""
                    )
                else:
                    final_tool_calls[index].function.arguments += (
                        tool_call.function.arguments or ""
                    )

    self.history.add_assistant(
        content=content_all, tool_calls=list(final_tool_calls.values())
    )

```

### 设计思路
chat 层：
- 配置层：配置模型参数，使用函数访问，返回配置参数
- 交互层：处理 模型初始化和错误信息兜底，定义ai调用方法
- 记忆层：保存记忆，定义不同role增加记忆方法，定义访问记忆方法，定义记忆回退方法
- 工具层：采用总分的架构，工具和工具schema定义在一个文件或文件夹下。主文件：综合工具，产出工具和schema 参数，处理工具分发和参数检测

调用层：
多轮message 通过记忆MessageHistory系统处理，记录每次初始记忆。如果程序报错，记忆回退。
探测+stream 两段式调用agent，兜底流式错误



## 两行自检
- ① 我说不出出处的知识点:无
- ② 学了但没落进任何行为的知识点:无
