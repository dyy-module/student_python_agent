# ===== day36 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:stream_chat.py | 位置:学习产物\第06周\day36\ | ≤120 行 | 禁:写死 key;async for/SSE/tool_choice(超前)
# 【题目·逐字抄自教程「当日产出」】流式问答脚本(≤120行)
#   从环境变量读取 API key(如 os.environ["DEEPSEEK_API_KEY"]),严禁在代码里写死 key;缺失时 print 友好提示并退出
#   用 OpenAI 兼容客户端指向一家国产大模型(DeepSeek / 通义千问 / 智谱 GLM 任选其一),配好 base_url
#   向模型提一个开放问题,stream=True 逐块接收:每块 delta 实时 print(end="", flush=True),同时累加到完整字符串
#   流结束后另起一行 print 完整回复的字符数;用 try/except 捕获网络或鉴权异常并 print(不崩溃)
#   必须覆盖行为:①首字到达即开始打印(体现流式)②空 delta 不报错③异常有兜底(所用知识点清单见教程,指针不重列)
# 【越界→隔离目录】async for 异步流式(第13周);SSE/EventSource 前端(第10周);tool_choice/并行 tool_calls(本周仅认知)→欲试放 day36/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day36「教材与章节」段;⚠ Chat API 参考页的 tools/tool_choice 条目属 Day38 及超前项,勿顺翻
# 【交检】跑通无报错、每步 print;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】把完整回复写入 txt(复用周03 open/with);或换另一家国产端点对比首字到达节奏
# 【复验待修】全部核销(2026-12-11复检:P1+P2全落实,无待修项)
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from my_chat import MyChat
from message_history import MessageHistory

chat = MyChat()
history = MessageHistory([{"role": "system", "content": "你是一个严谨的知识助手"}])


def ask_ai(msg):
    """调度ai,结构化处理结果"""
    history.add_user(msg)
    stream, err = chat.ask_create(
        msgs=history.get(), stream=True, stream_options={"include_usage": True}
    )

    if err:
        history.del_last()
        return None, err, None

    try:
        chunks = []
        real_finish = False
        last_usage = None
        for chunk in stream:
            if getattr(chunk, "usage", None):
                last_usage = chunk.usage
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta

            if getattr(delta, "content", None):
                chunks.append(delta.content)
                print(delta.content, end="", flush=True)

            if chunk.choices[0].finish_reason:
                real_finish = True
                print(f"\n结束原因：{chunk.choices[0].finish_reason}")
    except Exception as err:
        history.del_last()
        return None, f"意外退出：{err}", None
    else:
        if not real_finish:
            history.del_last()
            return None, "意外退出，请重试", None
        chunks_sum = {"chars_num": sum(len(r) for r in chunks)}
        history.add_assistant("".join(chunks), usage=last_usage)
        return chunks, None, chunks_sum
    finally:
        stream.close()


if __name__ == "__main__":
    chunks, err, chunks_sum = ask_ai("如何看待本月比亚迪股票")
    if err is not None:
        print(err)
    else:
        print(chunks_sum["chars_num"])
    print(history.total_tokens)
