# day43 学习笔记 · LangChain 与 LCEL 基础:模型封装 / PromptTemplate / 输出解析器 / `|` 管道(学习者本人填写)

## 什么是LangChain
LangChain 是一个用于简化大模型开发的框架。Language(语言)，Chain(链)
LangChain 的核心价值，是把“调用模型”这件事，变成“编排系统”。让你专注于设计逻辑，而不是管理组件之间如何通信的技术细节。
LangChain 核心作用： 模型接口整合 ，链”的编排，工具调用和记忆管理，RAG（检索增强生成）

2026 年的官方路线主线：LangChain 1.0 + LangGraph + create_agent。
1.  LangChain 1.0（核心框架） 提供基础积木：
    ChatModel:所有应用的起点。用 init_chat_model("openai:gpt-4o") 这样的统一接口调用任何模型，业务代码与提供商解耦
    Prompt & 输出解释:结构化地引导模型输出，并把模型返回的内容解析成你需要的格式
    Tool 系统:用 @tool 装饰器把任意 Python 函数“包装”成模型可以调用的工具，模型会自动决定何时调用、如何传参
    RGA组件:Loader（加载文档）→ Splitter（切分）→ Embedding（向量化）→ Retriever（检索）的标准流水线。
    LCEL:用 | 管道符声明式地组合上述组件，形成“链”。适合简单、无分支的固定流程（总结、翻译、格式化）

2.   LangGraph 1.0（编排运行时） 是 LangChain 底层的“引擎”，用于构建需要循环、分支、持久化、人工介入的复杂 Agent。它的心智模型只有三个词：State（共享状态）、Node（节点）、Edge（边） 。LangChain 1.0 的 create_agent 就构建在 LangGraph 之上。

3. create_agent（智能体标准入口） ：这是当前推荐的构建 Agent 的方式。它的核心是一个简洁的循环：发送请求给模型 → 模型要么调用工具（执行后把结果加回对话）→ 要么给出最终答案 → 循环直到结束。旧的 AgentExecutor 和 create_react_agent 已不再推荐使用。

4. LangSmith（可观测平台）：用于追踪 Agent 的每一步、评测效果，是调试和优化时的“眼睛”。

建议的学习顺序：ChatModel → Prompt → Tool → RAG → LCEL → LangGraph → create_agent。先理解每个零件解决什么问题，再学如何组合


## 如何接入不同厂商模型

### init_chat_model
LangChain 1.x 中推荐的统一初始化入口，可以理解为“事实上的标准写法”
```text
引用
from langchain.chat_models import init_chat_model

init_chat_model(
  model: str | None = None, 
  *,
  model_provider: str | None = None,
  configurable_fields: Literal['any'] | list[str] | tuple[str, ...] | None = None,
  config_prefix: str | None = None,
  kwargs: Any = {}
) -> BaseChatModel | _ConfigurableModel

```
1. model： 可以格式为 "openai:gpt-5.5",:前为厂商，后为模型。厂商列表需要在官网查证也可以只写模型"gpt-5.5"，通过model_provider 指定厂商，等价 。
2. model_provider: 指定厂商
3. configurable_fields:参数“暴露”给运行时
    默认行为：
    如果 model 已指定 且 configurable_fields 为 None（默认），返回一个固定模型，所有参数都不可运行时更改。
    如果 model 为 None（未指定），configurable_fields 会默认设为 ("model", "model_provider")，强制返回一个可配置模型，要求你在运行时提供模型名
    可设的值：
    None：固定模型，无运行时配置。
    "any"：所有参数都可在运行时配置。安全警告：这会包括 api_key、base_url 等敏感字段，官方明确不建议在生产中使用。
    list[str] 或 tuple[str, ...]：只将指定的字段暴露为可配置，例如 ("temperature", "max_tokens")。这是推荐的安全做法。
    当设置了可配置字段时，调用 invoke 可以通过 config={"configurable": {...}} 覆盖这些参数：
    ```python
    from langchain.chat_models import init_chat_model
    model = init_chat_model("gpt-4", configurable_fields=("temperature",), temperature=0)
    model.invoke("hello")  # 使用 temperature=0
    model.invoke("hello", config={"configurable": {"temperature": 0.9}})  # 覆盖为 0.9
    ```
4. config_prefix:为可配置字段加上“命名空间”
    当一个应用中有多个可配置模型时，它们的配置键可能冲突。config_prefix 为当前模型的可配置字段加上前缀，避免键名打架。
    具体机制：
    如果 config_prefix 是一个非空字符串（如 "fast"），那么配置键会变成 config["configurable"]["{config_prefix}_{param}"]，例如 "fast_temperature"。
    如果为 None 或空字符串，则直接使用参数名作为键，如 config["configurable"]["temperature"]。
    冲突不发生在实例之间，而发生在“同一个 config 字典被多个实例同时读取”的时候
    
    ```python
    from langchain.chat_models import init_chat_model
    from dotenv import load_dotenv
    import os
    
    load_dotenv()
    api_key = os.getenv("DASHSCOPE_API_KEY")
    base_url = "https://ws-l9ip5sskm8s5scpy.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"

    fast_model = init_chat_model(
        "openai:qwen4-max",
        configurable_fields=("temperature",),
        config_prefix="fast",
        base_url=base_url,
        api_key = api_key,

    )
    accurate_model = init_chat_model(
        "openai:qwen4-max",
        configurable_fields=("temperature",),
        config_prefix="accurate",
        base_url=base_url,
        api_key = api_key,
    )

    chain = fast_model | accurate_model
    chain.invoke(
        "hello",
        config={
            "configurable": {
                "fast_temperature": 0.9, # fast_model 读取这个
                "accurate_temperature": 0.1, # accurate_model 读取这个
            }
        },
    )
    # 调用时分别通过 "fast_temperature" 和 "accurate_temperature" 独立控制temperature
    # 如果没有config_prefix， config 设置temperature，两个模型读取 都是这个值
    ```
5. kwargs：标准参数的入口与厂商特有参数的“透传通道”

    base_url: 通过base_url 定义访问厂商

## ChatPromptTemplate
ChatPromptTemplate 是 LangChain 中用来构建结构化聊天消息列表的核心组件，你可以把它理解为 “聊天版”的提示词模具：你定义好对话的“骨架”（角色 + 模板），调用时填入动态变量，它就会生成一份可以直接发送给聊天模型的 List[BaseMessage]

## from_messages
ChatPromptTemplate 最常用、最推荐的构造方式是 from_messages()，它接收一个元组列表，每个元组代表一条消息模板

- MessagesPlaceholder:把动态对话历史“插”进来 这也是 ChatPromptTemplate 能够原生支持多轮对话的关键机制
- FewShotChatMessagePromptTemplate: 用示例“教”模型
- partial: 预填充固定变量

```python
    from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder,FewShotChatMessagePromptTemplate

    example_prompt = ChatPromptTemplate.from_messages([
        ("user", "把 {msg} 总结为一句话"),
        ("ai", "结论是: {result} "),# ai ==assistant 也可以写做assistant，langchain写法 ai human
    ])
    few_shot = FewShotChatMessagePromptTemplate(
        examples=[{"msg": "今天比亚迪股票如何", "result": "73.5，跌了1.81%，高于汽车股1.57% 0.2个百分点"}],
        example_prompt=example_prompt,
    )


    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个{role}，擅长用简单语言解释复杂概念。"),
        few_shot, # 会被展开为两条消息
        MessagesPlaceholder(variable_name="history"),  # 对话历史在这里插入
        ("human", "请解释一下{topic}。"),
    ])

    partial_prompt = prompt.partial(role="Python 导师") # 预填充，

    messages = partial_prompt.format_messages(topic="递归") # 预填充 messages 可传一个topic，也可以覆盖role
    # 输出：[SystemMessage(content="你是一个编程导师，擅长用简单语言解释复杂概念。"), HumanMessage(content="请解释一下递归。")]

```

## LCEL
一种将 LangChain 核心 Runnable 组合成序列（或 DAG）的声明式语言。
 它的核心语法只有一个符号：管道符 |。你把提示模板、模型、解析器用 | 串起来，就得到了一条可执行的链；而这条链本身，依然是一个可以被继续拼接、并行、分支或重试的组件。

 ```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

chain = ChatPromptTemplate.from_template("回答：{q}") | model | StrOutputParser()
result = chain.invoke({"q": "什么是 LCEL？"})
 ```

### Runnable 协议
LCEL 之所以能“一切皆可拼”，是因为底层有一个统一的契约：Runnable 协议
Runnable 是一个可以被调用、批处理、流式传输、转换和组合的工作单元

Runnable 协议的核心方法
方法	语义	说明
invoke(input)	同步，单输入 → 单输出	唯一的抽象核心方法，所有子类必须实现它
batch(inputs)	同步，多输入 → 多输出	默认用线程池并行调用 invoke()，无需用户管理线程
stream(input)	同步，单输入 → 流式输出	输出边产生边返回，适合需要低延迟的场景
ainvoke / abatch / astream	异步版本	带 a 前缀，签名与同步版本一一对应

关键点在于：batch 和 stream 是协议的一部分，而不是某个组件的特例。组件作者只需要实现最基本的 invoke()，框架就能基于它推导出批量与流式能力。
而当你用 | 把多个 Runnable 串起来后，整条链也自动获得这四种执行方式，不需要为流式或异步单独写一套代码

#### 为什么需要这个协议？

- 编排器只依赖 Runnable 这个抽象，不依赖任何具体类型。今天把 ChatOpenAI 换成本地模型，或者在中间插一个检索器，编排代码一行都不用改。
- 数据沿管道单向流动：上一步的输出自动成为下一步的输入，全程没有胶水代码。
- 组合可以无限嵌套：用 | 拼出来的 RunnableSequence 本身也是 Runnable，可以继续被 | 接上新组件，也可以被 with_retry() 包裹，或者放进 RunnableParallel 中并行执行

#### 协议的“额外能力”：Schema 与配置(这里没吃透)
除了四个执行方法，Runnable 协议还规定了一些元信息接口，让链在组合时能被正确调度和追踪：

input_schema / output_schema：暴露输入和输出的结构信息。LCEL 在组合时能据此推导类型，甚至在链变长时帮你发现类型不匹配的问题。
config_schema：暴露可配置项的结构。
config 参数：所有执行方法都接受一个可选的 RunnableConfig，用于传递运行时控制信息——回调、标签、元数据、追踪开关等。你在前面用过的 {"configurable": {"thread_id": ...}}，就是通过 config 透传给检查点系统的

#### 自定义一个Runnable

最简单的做法是用 RunnableLambda 包装任意 Python 函数

```python
from langchain_core.runnables import RunnableLambda

def add_one(x: int) -> int:
    return x + 1

r = RunnableLambda(add_one)
r.invoke(1)          # 2
r.batch([1, 2, 3])   # [2, 3, 4] —— 自动获得批量能力
```

#### 为什么 LCEL 能直接使用python 的 | 管道符号
在 Python 中，| 原本做什么？
在没有自定义的情况下，| 是 Python 的按位或（bitwise OR） 运算符，它作用于整数时，会进行二进制层面的运算。例如 5 | 3 的结果是 7（0101 | 0011 = 0111）。
集合（set）的并集：{1, 2} | {2, 3} 会返回 {1, 2, 3}。
类型注解的联合（Python 3.10+）：int | str 可以用来表示“整数或字符串”类型。

但最关键的一点在于：Python 允许自定义对象改变 | 的行为。这正是 LCEL 得以存在的基础。
运算符重载与 __or__，LangChain 的 Runnable 协议在底层就实现了 __or__ 方法。当你写下 prompt | model 时，Python 实际上执行的是 prompt.__or__(model)

```python
class Runnable:
    def __or__(self, other):
        # 将 self 和 other 组合成一个新的 RunnableSequence 对象
        return RunnableSequence(self, _ensure_runnable(other))
```

## StrOutputParser 
聊天模型返回的 AIMessage 对象，转换成纯粹的 Python 字符串（str）
在实际使用中，它几乎总是作为 LCEL 链的最后一环出现
```text
    chain = prompt | model | StrOutputParser()
    先调用prompt ->返回结果投入 model-> StrOutputParser 解析 得到结果
```


## 两行自检
- ① 我说不出出处的知识点:无
- ② 学了但没落进任何行为的知识点:无
