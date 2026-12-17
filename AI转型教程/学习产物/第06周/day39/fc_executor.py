# ===== day39 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:fc_executor.py | 位置:学习产物\第06周\day39\ | ≤120 行 | 禁:写死 key;多工具注册表分派(Day40)
# 【题目·逐字抄自教程「当日产出」】单工具调用完整闭环(≤120行)
#   从环境变量读 key,零硬编码
#   定义 1 个工具的 schema(get_weather)与对应本地函数(可用固定/随机的假天气数据,类型提示标注参数与返回)
#   发一次带 tools 的请求 →
#   若返回 tool_calls:`json.loads` 解析 arguments →
#   `**` 解包调用本地函数 →
#   把 assistant 消息与 `role="tool"`(带 tool_call_id)结果回填 messages
#   二次请求让模型基于工具结果给出自然语言答复,若选择流式打印最终答复,则复用 Day37 生成器
#   (注意 day37 的 stream_text 是 prompt 驱动、内部自建请求,本日二次请求要传含 tool 回填的完整 messages,需改签名或另写一个接受 messages 的生成器;
#   改造既有封装不算越界)
#   必须覆盖行为:
#   ①解析 arguments 不报错
#   ②回填消息含正确 tool_call_id
#   ③二次请求拿到含工具结果的答复
#   ④用 try/except 兜住解析或网络异常(所用知识点清单见教程,指针不重列)
# 【越界→隔离目录】多工具注册表分派与参数校验(Day40);多个 tool_calls 并行执行、tool_choice 强制指定、Agent 多轮自动循环(第09周);async for 异步流式(第13周)→欲试放 day39/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day39「教材与章节」段;⚠ 百炼页并行/强制工具调用、DeepSeek 页延迟加载/strict/Anthropic API/Responses API、智谱页 tool_choice 与「实践建议」节勿顺翻;DeepSeek 页「在对话中间插入工具调用」节仅读末尾 Chat Completion API 配对规则一段;
#  两页样例思考开关参数(extra_body thinking / enable_thinking)勿抄;百炼示例遍历全部 tool_calls 属超前,本日只取 `tool_calls[0]`
# 【交检】跑通无报错、每步 print;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】把回填后的 messages 整体打印出来自查结构;或让工具函数返回一句"数据源不可用"观察模型怎么组织答复
# 【复验记录】第4轮通过:直答分支✓ tool_err 透传✓ docstring✓ hasattr 简化✓(多 tool_calls 边界属 Day40,本日循环首个即 return 等价取[0])
# ================= 以下开始盲写(壳不得改动下方实现行) =================
import json

from message_history import MessageHistory
from my_chat import MyChat
from tools import handle_tool, tools_schema

history = MessageHistory([{"role": "system", "content": "你是一位资深股票专家"}])
chat = MyChat()


def parse_args(d):
    """解析json字符串，返回字典或 None"""
    try:
        return json.loads(d)
    except json.JSONDecodeError as err:
        print(f"解析失败{err},\n数据{d}")
        return None


def ask_ai(msg):
    """调度ai,解析结果，处理工具调用， 返回结果"""
    history.add_user(msg)
    res, err = chat.ask_create(msgs=history.get(), tools=tools_schema)
    if err:
        history.del_last()
        return None, err

    res_msg = res.choices[0].message
    history.add_assistant(res_msg.content or "", tool_calls=res_msg.tool_calls)
    if res_msg.tool_calls is not None:
        for tool_info in res_msg.tool_calls:
            tool_call_id = tool_info.id
            tool_func_name = tool_info.function.name
            tool_args = parse_args(tool_info.function.arguments)
            if isinstance(tool_args, dict):
                tool_result = handle_tool(tool_func_name, tool_args)
                history.add_tool(
                    json.dumps(tool_result, ensure_ascii=False), tool_call_id
                )
                tool_res, tool_err = chat.ask_create(
                    msgs=history.get(), tools=tools_schema
                )
                if tool_err:
                    history.del_last()
                    history.del_last()
                    return None, tool_err
                else:
                    return tool_res.choices[0].message.content, None

            else:
                return None, f"工具参数问题{tool_args}"
    else:
        return res_msg.content, None


if __name__ == "__main__":
    res, err = ask_ai("分析一下本周比亚迪股票")
    print(err or res)
