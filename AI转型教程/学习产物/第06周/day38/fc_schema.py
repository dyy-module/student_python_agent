# ===== day38 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:fc_schema.py | 位置:学习产物\第06周\day38\ | ≤120 行 | 禁:写死 key;
# json.loads 解析 arguments / role=tool 回填 / 二次请求(Day39);tool_choice、并行 tool_calls(超前)
# 【题目·逐字抄自教程「当日产出」】工具声明与调用意图识别(≤120行)
#   从环境变量读 key,零硬编码;复用 my_chat.py 的 `ask_create` 时它没有 tools 形参(实测),本日二选一:
#   直接用 `client.chat.completions.create(..., tools=tools)`,
#   或给 `ask_create` 增补 tools 形参(改造既有封装不算越界)
#   定义 1 个工具的 JSON schema(如 get_weather,含 name/description/parameters,parameters 内含 required)
#   构造一条明显需要工具的用户消息(如"杭州今天天气怎么样")与一条不需要工具的消息(如"你好"),分别带 tools 发请求
#   读取 `message.tool_calls`:非空时 print 出模型想调用的 function.name 与 arguments(原始 JSON 字符串);为 None 时 print 模型的直接文本答复
#   必须覆盖行为:①两种消息都测到②能区分「要调工具」与「直接答」③arguments 原样打印(本日不解析、不执行)(所用知识点清单见教程,指针不重列)
# 【越界→隔离目录】json.loads 解析 arguments / role=tool 回填 / 二次请求(Day39);多工具注册表分派(Day40);tool_choice 强制指定、并行 tool_calls、Agent 循环(第09周)→欲试放 day38/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day38「教材与章节」段;⚠ 本日读到「识别 tool_calls」为止,百炼页回填/二次请求属 Day39、流式输出节属 Day41,勿顺翻
# 【交检】跑通无报错、每步 print;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】把两条消息的识别结果整理成一行对照输出;或换另一家端点观察同一 schema 的选择差异
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from message_history import MessageHistory
from my_chat import MyChat
from tools import func_stock_hist_tool_scheam

chat = MyChat()
history = MessageHistory([{"role": "system", "content": "你是一位专业的A股分析师"}])


def ask_ai(msg):
    """调度ai,返回结果"""
    history.add_user(msg)
    res, err = chat.ask_create(msgs=history.get(), tools=[func_stock_hist_tool_scheam])
    if err:
        history.del_last()
        return None, err
    assistant_output = res.choices[0].message

    if assistant_output.content is None:
        assistant_output.content = ""
    history.add_assistant(
        assistant_output.content, tool_calls=assistant_output.tool_calls
    )
    if assistant_output.tool_calls is None:
        return assistant_output.content, None
    else:
        tools_usage = "\n".join(
            [
                f"id:{r.id},name:{r.function.name},arguments:{r.function.arguments}"
                for r in assistant_output.tool_calls
            ]
        )
        return f"调用工具\n{tools_usage}", None


def show_result(res, err):
    """展示结果"""
    print(err or res or f"未知问题{res}-{err}")


if __name__ == "__main__":
    res, err = ask_ai("你好，你是什么助手")
    show_result(res, err)
    res_1, err_1 = ask_ai("比亚迪股票近况")
    show_result(res_1, err_1)
