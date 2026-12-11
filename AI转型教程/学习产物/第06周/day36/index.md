# day36 笔记(学习者本人填写)
## 什么是流式输出
    采用SSE(Server-Sent Events)在 HTTP 之上定义了一套极简文本格式：
    id: 1
    data: {"delta": "流式"}
    
    id: 2
    data: {"delta": "输出"}
    
    data: [DONE]
    每帧通常是一个 JSON，客户端解析后把 delta 追加到页面
    一边生成，一边输出。不等token全部生成完再返回。
    
## 为什么要用流式输出
    一个回答，可能会有很多token。等回答完再输出。1.跨时长，体验不佳。2.端测等待，容易超时导致请求失败。
## 流式输出设置与解析
    stream = client.chat.completions.create 等api 发送请求时设置如下：
    stream=True #设置为流式输出
    stream_options={"include_usage":True} # 设置流式输出最后一条返回token统计

### 返回值 stream 的性质：
    只能遍历一次，耗尽后再循环得到的是空
    可以用 for 直接迭代，也可以 next(stream) 手动取一帧
    支持 stream.close() 提前中断（中断时只对已生成的 token 计费）

### chunk 的三种形态
1. 首帧：声明角色，没有正文
    ```json
    {"id":"chatcmpl-123","object":"chat.completion.chunk","created":1700000000,
    "model":"qwen-plus",
    "choices":[{"index":0,"delta":{"role":"assistant","content":""},"finish_reason":null}]}
    ```
2. 中间帧：正文增量（数量最多）
    ```json
    {"id":"chatcmpl-123","object":"chat.completion.chunk","created":1700000000,
    "model":"qwen-plus",
    "choices":[{"index":0,"delta":{"content":"流式"},"finish_reason":null}]}
    ```
3. 尾帧：finish_reason 出现，delta 为空
    ```json
    {"id":"chatcmpl-123","object":"chat.completion.chunk","created":1700000000,
    "model":"qwen-plus",
    "choices":[{"index":0,"delta":{},"finish_reason":"stop"}]}
    ```
4. usage 帧（只有开了 include_usage 才有）
    ```json
    {"id":"chatcmpl-123","object":"chat.completion.chunk","created":1700000000,
    "model":"qwen-plus",
    "choices":[],
    "usage":{"prompt_tokens":12,"completion_tokens":34,"total_tokens":46}}
    ```
### 结构
chunk                                ← 顶层
├── id / object / created / model
├── choices: [ Choice ]              ← usage 帧里是 []
│        ├── index                  ← 第几个候选回答（n>1 时区分）
│        ├── delta:                  ← 增量内容
│        │     ├── role              ← 仅首帧出现
│        │     ├── content           ← 正文碎片（就取这个）
│        │     └── reasoning_content ← 思考型模型的思考过程（部分模型有）
│        └── finish_reason           ← 生成结束时才有值：stop/length/content_filter...
└── usage: {...}                     ← 只在最后一帧出现，且在顶层不在 delta 里

### finish_reason 常见取值

值	含义
stop	正常说完（遇到 EOS）
length	达到 max_tokens 上限被截断，回答不完整
content_filter	被内容安全过滤
tool_calls	模型决定调用函数
null	还没结束（中间帧都是 null）


### 流式错误处理
流式和非流式本质不同：stream=True 只发一次 HTTP 请求，服务端在这一条长连接上持续推送 SSE 帧；
for 的每次迭代是从同一条连接上读一帧，不发新请求。
循环中的错误 = 连接中断/读超时/帧解析失败，发生在 create() 返回之后，包在 create 上的装饰器兜不住，
所以 try except 必须包住整个 for 循环。

流式结束需要分情况
1. 正常结束：即得到了完整的输出，finish_reason 有返回值
2. 网路波动：try except 兜底错误
3. 静默结束：手机切后台、中间代理/NAT 静默丢弃了连接状态 等特殊情况。连接断了，try except 接不住，for循环也结束了。
            处理方式：创建一个标识，正常结束设为true,其他都为false，判断是否正常结束。


## 两行自检
- ① 我说不出出处的知识点:无
- ② 学了但没落进任何行为的知识点:finish_reason 区分