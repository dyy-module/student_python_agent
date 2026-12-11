# ===== day36 跟练任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:extra_stream_count.py | 位置:学习产物\第06周\day36\extra\ | 规模为主产物子集 | 禁:写死 key;超前项同主产物壳
# 【题目·逐字抄自教程「跟练清单」】在流式接收基础上,统计并 print 收到的 chunk 总数、非空 chunk 数、完整回复字符数,体会「分块粒度」。
# 【越界→隔离目录】同主产物壳(async for/SSE/tool_choice)→欲试放 day36/beyond/,放对目录即留痕
# 【教材·只读】同周教程 Day36「教材与章节」段指针,勿顺翻
# 【交检】跑通无报错、每步 print;与主产物分离放 extra/;自检并入 day36/index.md 末两行
# 【复验待修】全部核销(2026-12-11重检:usage三元守卫+create失败回滚已落实,无待修项)
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from message_history import MessageHistory
from my_chat import MyChat

history = MessageHistory(
    messages=[{"role": "system", "content": "你是我的助手南宫婉,而我就是韩立"}]
)
chat = MyChat()


def ask_stream(msg: str):
    """流式问答，统计chunk数，完整回复字符数,返回统计数据和内容"""
    history.add_user(msg)
    stream, err = chat.ask_create(
        msgs=history.get(), stream=True, stream_options={"include_usage": True}
    )
    if err:
        history.del_last()
        return None, err, {}
    try:
        chunks = []
        chunk_num = 0
        real_finish = False
        last_usage = None
        for chunk in stream:
            chunk_num += 1
            if getattr(chunk, "usage", None) is not None:
                last_usage = chunk.usage
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta

            if hasattr(delta, "content") and delta.content:
                chunks.append(delta.content)
                print(delta.content, end="", flush=True)

            if chunk.choices[0].finish_reason:
                real_finish = True
                print(f"\n\n完成原因: {chunk.choices[0].finish_reason}")
    except Exception as err:
        history.del_last()
        return None, f"意外退出：{err}", {}
    else:
        if not real_finish:
            history.del_last()
            return None, "意外失败，请重试", {}
        chunk_sum = {
            "chunks_num": chunk_num,
            "chunks_unempty_num": len([r for r in chunks if r.strip() != ""]),
            "total_tokens": last_usage.total_tokens if last_usage else 0,
            "prompt_tokens": last_usage.prompt_tokens if last_usage else 0,
            "completion_tokens": last_usage.completion_tokens if last_usage else 0,
        }
        history.add_assistant("".join(chunks), last_usage)
        return chunks, None, chunk_sum
    finally:
        stream.close()


if __name__ == "__main__":
    chunks, err, chunk_sum = ask_stream("婉儿，你主修的功法是什么。")
    if err is None:
        print(
            f"""
             chunk 总数:{chunk_sum["chunks_num"]}
             非空 chunk 数:{chunk_sum["chunks_unempty_num"]}
             完整回复字符数:{len("".join(chunks or []))}
            """
        )
    else:
        print(err)
