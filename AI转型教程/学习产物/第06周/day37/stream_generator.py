# ===== day37 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:stream_generator.py | 位置:学习产物\第06周\day37\ | ≤120 行 | 禁:写死 key;async for(第13周超前)
# 【题目·逐字抄自教程「当日产出」】生成器封装的流式打印器(≤120行)
#   从环境变量读 key,零硬编码;复用 Day36 的客户端初始化
#   定义生成器函数(如 stream_text(prompt)):内部 stream=True 请求,for chunk 逐块 yield 非空 delta
#   主流程用 for piece in stream_text(...) 消费,打字机式 print(end="", flush=True)
#   支持中断:命中某关键词(如"。"或"停止")或累计字符超过上限即 break,并 print 中断原因
#   用 try/except 兜住网络或鉴权异常并 print(不崩溃)
#   必须覆盖行为:①生成器可被完整消费到底②中断后程序正常结束不报错③空 delta 被跳过(所用知识点清单见教程,指针不重列)
# 【越界→隔离目录】iter()/__iter__/__next__ 迭代器协议(廖7.5/菜鸟页前半);async for 异步流式(第13周)→欲试放 day37/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day37「教材与章节」段;⚠ 廖7.4 下一页 7.5 迭代器勿顺翻;菜鸟页只读「生成器」半页,前半「迭代器」节不在闭包
# 【交检】跑通无报错、每步 print;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】把消费逻辑封成函数,对两个不同 prompt 各消费一次,体会生成器可复用(复用周02 def)
# 【复验待修】2026-12-14 重检通过:P1 中断原因 print、完整消费到底均核销;余 P2 错误串混流可缓;extra 已删除(周教程 v1.2)
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from message_history import MessageHistory
from my_chat import MyChat

chat = MyChat()
history = MessageHistory([{"role": "system", "content": "你是一位资深专业的金融顾问"}])


def stream_text(msg):
    """调度ai,返回生成器结果"""
    try:
        history.add_user(msg)

        stream, err = chat.ask_create(
            msgs=history.get(),
            stream=True,
        )
        if err:
            yield f"[接口出错]: {err}"
            return
        for chunk in stream:
            if not getattr(chunk, "choices", None):
                continue
            delta = chunk.choices[0].delta
            if getattr(delta, "content", None) is not None:  # noqa: SIM102
                yield delta.content

    except Exception as err:  # noqa: BLE001
        yield f"[未知异常]: {err}"


if __name__ == "__main__":
    print("---开始---")
    qs_gen = stream_text("对比亚迪股票下周预测分析")
    for r in qs_gen:
        print(r, end="", flush=True)
        if "。" in r:
            print("检测到 “。” 中断读取")
            break
    # ---- 继续读取
    print("\n\n-----继续读取-------\n\n")
    for r in qs_gen:
        print(r, end="", flush=True)
    qs_gen.close()
