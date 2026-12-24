# ===== day41 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:assistant_cli.py | 位置:学习产物\第06周\day41\ | 项目日 ≤150 行 | 禁:写死 key;并行 tool_calls、tool_choice、Agent 自动循环(超前)
# 【题目·逐字抄自教程「当日产出」】带工具调用的流式命令行助手(项目日,≤150行)
#   从环境变量读 key,零硬编码;可用类封装(如 Assistant 类,含 messages 与 tools,类型提示标注)
#   定义至少 2 个本地工具(如查天气、算数)及其 schema,用注册表分派并做参数校验
#   while + input 命令行主循环:支持多轮对话(维护 messages 历史)、输入 exit 退出、空输入不崩溃
#   每轮:带 tools 请求(非流式探测)→ 若 tool_calls 则执行本地工具并以 role=tool 回填 → 二次请求以 stream=True **流式打印**最终答复;
#   未触发工具则直接打印首请求答复 → 把最终 assistant 答复 append 回 messages
#   用 try/except 兜住网络/解析/鉴权异常,程序不崩溃;每步有清晰 print 提示(如"[调用工具] get_weather")
#   必须覆盖行为:①多轮上下文被记住②至少一次工具被正确触发并回填③工具轮最终答复逐块流式可见④异常兜底(所用知识点清单见教程,指针不重列)
# 【越界→隔离目录】并行 tool_calls 全量遍历、tool_choice 强制指定(超前);Agent 自动循环(ReAct,第09周);SSE 前端渲染(第10周);async 异步流式(第13周)→欲试放 day41/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day41「教材与章节」段;⚠ 百炼页并行/强制工具调用、「Responses API 的工具调用」节与思考开关参数勿抄;廖雪峰综合回顾三节勿顺翻
# 【交检】跑通无报错、每步 print;index.md 覆盖设计思路与全部学习内容(代码块纯 Python 可运行)并写末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】工具名大小写/缺参错乱时也能优雅兜底;或加一条"查看当前会话消息条数"的本地指令(不发给模型)
# ================= 以下开始盲写(壳不得改动下方实现行) =================
import json
from typing import Any, Generator, List

from myAgent import ChatClient, MessageHistory, ModelName, handle_tool, tools_schema


class Chat:
    """
    初始化 chat,history
    ask_ai 调度，工具处理
    返回结果
    """

    def __init__(self) -> None:
        self.chat = ChatClient(ModelName.QWEN4_MAX)
        self.history = MessageHistory(
            [{"role": "system", "content": "你是一位耐心专业的助手"}]
        )

    def run_tool_loop(
        self, tool_calls: List[Any], old_hitory_len: int, depth: int = 0
    ) -> Generator[str]:
        """ai工具调度，流式调用，处理记忆和结果"""
        if depth > 3:
            yield "工具调用轮数超限"
            return
        for tool in tool_calls:
            tool_id = tool.id
            tool_name = tool.function.name
            try:
                tool_args = json.loads(tool.function.arguments)
                tool_result = handle_tool(tool_name, tool_args)
            except json.JSONDecodeError:
                tool_result = {
                    "errors": "argument 解析失败",
                    "details": tool.function.arguments,
                }
            print(f"[调用工具] {tool_name} {tool.function.arguments} -> {tool_result}")
            self.history.add_tool(tool_result, tool_id)

        res_stream = None
        try:
            res_stream = self.chat.ask_stream(
                messages=self.history.get_message(), tools=tools_schema
            )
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
            if final_tool_calls:
                yield from self.run_tool_loop(
                    list(final_tool_calls.values()), old_hitory_len, depth + 1
                )
        except Exception as err:
            print(f"err:{err}")
            self.history.del_last_message(old_hitory_len)
        finally:
            if res_stream is not None:
                res_stream.close()

    def ask_ai(self, msg: str) -> Generator[str]:
        """
        调度ai,配置工具，
        根据是否需要调度工具，处理调度流程
        根据信息，处理记忆
        """
        old_hitory_len = len(self.history.get_message())
        self.history.add_user(msg)
        try:
            res = self.chat.ask_create(
                messages=self.history.get_message(), tools=tools_schema
            )
            res_output = res.choices[0].message
            self.history.add_assistant(
                content=res_output.content or "",
                usage=res.usage,
                tool_calls=res_output.tool_calls,
            )

            if res_output.tool_calls:
                yield from self.run_tool_loop(res_output.tool_calls, old_hitory_len)
            else:
                yield res_output.content or ""

        except Exception as err:
            print(f"err:{err}")
            self.history.del_last_message(old_hitory_len)
            return

    def show_history(self) -> None:
        """打印对话记录"""
        print("\n", self.history.get_message())


def user_input() -> str:
    ipt = input("请输入问题 或 exit退出：")
    while not ipt.strip():
        print("内容不能为空")
        ipt = input("请输入问题 或 exit退出：")
    return ipt.strip()


def main() -> None:
    """循环问题，交互处理"""
    print("---开始对话吧---")
    my_chat = Chat()
    while True:
        user_msg = user_input()
        if user_msg == "exit":
            break
        else:
            res = my_chat.ask_ai(user_msg)
            for r in res:
                print(r, end="", flush=True)
        my_chat.show_history()


if __name__ == "__main__":
    main()
