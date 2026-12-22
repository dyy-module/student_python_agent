# ===== day40 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:multi_tools.py | 位置:学习产物\第06周\day40\ | ≤120 行 | 禁:写死 key;并行 tool_calls、tool_choice 强制指定(超前)
# 【题目·逐字抄自教程「当日产出」】多工具分派器(≤120行)
#   从环境变量读 key,零硬编码
#   定义 2-3 个本地工具函数(如 get_weather、add、get_today 用 datetime)与对应 schema,组成 tools 列表
#   用 dict 构建工具注册表(name → 函数);写一个 dispatch(name, arguments) 做统一分派
#   参数校验:未知工具返回错误串、缺必填/类型不符用 try/except 兜住并返回可读错误(不崩溃)
#   用几条不同意图的用户消息(问天气/算数/问日期)分别请求,让模型自主选择工具,执行并把结果回填、二次请求打印最终答复
#   必须覆盖行为:①模型对不同问题选对不同工具②非法参数不崩溃③错误信息回填给模型(所用知识点清单见教程,指针不重列)
# 【越界→隔离目录】并行 tool_calls 全量遍历、tool_choice 强制指定(超前);流式 FC 助手(Day41);Agent 循环(第09周)→欲试放 day40/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day40「教材与章节」段;⚠ 百炼页多轮对话/流式输出节属 Day41、智谱页全量遍历与「实践建议」输入验证/权限控制属超前,勿顺翻
# 【交检】跑通无报错、每步 print;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】把错误串回填后观察模型二次答复如何向用户解释错误;或换一家端点比较同一组消息的工具选择差异
# 【复验记录】2026-12-22 复验通过:主链路实测跑通(get_weather→回填→二次答复、math_add、直答分支);离线桩异常/脏 JSON/未知工具/直答四场景全过;回滚到回合前(含 user)历史一致
# 【备注·不阻塞】get_now_time/问日期未演示;ask_ai、get_history 类型提示可补;while 旁 `# 超前` 注释与 2026-12-22 改判不符可删;MessageHistory.del_last_message 的 `idx or (...)` 在 idx=0 时误截
# ================= 以下开始盲写(壳不得改动下方实现行) =================
import json
from typing import Any

from myAgent import ChatClient, MessageHistory, ModelName, handle_tool, tools_schema


class UserChat:
    """
    chat 调度工具
    init:初始化chat 和 记忆
    ask_ai:调度ai,处理容错，处理工具调用
    """

    def __init__(self, init_msgs: Any = None) -> None:
        self.chat = ChatClient(ModelName.QWEN4_MAX)
        self.history = MessageHistory(init_msgs)

    def ask_ai(self, msg):
        """调度ai,处理容错，处理工具调用"""
        history_index = len(self.history.get_message())
        self.history.add_user(msg)
        try:
            res = self.chat.ask_create(
                messages=self.history.get_message(), tools=tools_schema
            )
            assistant_output = res.choices[0].message

            if assistant_output.content is None:
                assistant_output.content = ""
            self.history.add_assistant(
                content=assistant_output.content,
                tool_calls=assistant_output.tool_calls,
                usage=res.usage,
            )
            if assistant_output.tool_calls is None:
                return assistant_output.content
            else:
                while assistant_output.tool_calls is not None:  # 超前
                    for tool_call in assistant_output.tool_calls:
                        tool_call_id = tool_call.id
                        tool_call_name = tool_call.function.name
                        try:
                            tool_call_args = json.loads(tool_call.function.arguments)
                            tool_call_result = handle_tool(
                                tool_call_name, tool_call_args
                            )
                        except json.JSONDecodeError as err:
                            tool_call_result = {
                                "error": "JSONDecodeError",
                                "detail": f"{err}",
                            }
                        print("tool_call", tool_call_name)

                        self.history.add_tool(tool_call_result, tool_call_id)
                    res = self.chat.ask_create(
                        messages=self.history.get_message(), tools=tools_schema
                    )
                    assistant_output = res.choices[0].message

                    if assistant_output.content is None:
                        assistant_output.content = ""
                    self.history.add_assistant(
                        content=assistant_output.content,
                        tool_calls=assistant_output.tool_calls,
                        usage=res.usage,
                    )
                return assistant_output.content
        except ValueError as err:
            print(err)
            self.history.del_last_message(history_index)
            return ""
        except Exception as err:
            print(f"错误信息：{err}")
            self.history.del_last_message(history_index)
            return ""

    def get_history(self):
        """读取历史记录"""
        return self.history.get_message()


if __name__ == "__main__":
    print("---开始-----")
    test_chat = UserChat(
        [{"role": "system", "content": "你是一位A股投资专家，专业的回答所有问题"}]
    )
    res = test_chat.ask_ai("杭州今天的天气怎么样")
    print(res)
    res = test_chat.ask_ai("12+33")
    print(res)
    res = test_chat.ask_ai("预测比亚迪股票本周走向")
    print(res)
    print(test_chat.get_history())
