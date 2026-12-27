# ===== day42 阶段2闸门·周检测任务说明 v3.1(限时盲写,通过线≤90min、45min 为熟练参考线;不看教材/不看本周产物;实现由你本人盲写于下方) =====
# 文件:essay_grader.py | 位置:学习产物\第06周\day42\ | ≤180 行(周日检测放宽) | 禁:明文 key;并行 tool_calls、tool_choice 强制、Agent 循环(【超前】)
# 【题目·逐字抄自教程「周检测」】任务:限时盲写(通过线≤90min;45min 为熟练参考线),**不看教材、不看本周产物**,独立盲写 学习产物/第06周/day42/essay_grader.py:
#   1. 用**类**封装一个作文批改器(如 `EssayGrader`),`__init__` 里从**环境变量**读取 API key(零硬编码)并初始化 OpenAI 兼容客户端,方法用**类型提示**标注参数与返回。
#   2. 定义至少 1 个本地工具及其 JSON schema(如 `count_words` 统计作文字数 / `check_sensitive` 敏感词检查),工具对应一个本地函数(可用固定或简单计算逻辑)。
#   3. 提交一篇(可硬编码在程序内的)学生作文,先带 tools 请求模型;若模型返回 tool_calls:`json.loads` 解析 arguments → 调用本地工具
#   → 以 `role="tool"`(带 tool_call_id)回填 messages。
#   4. 二次请求,以 `stream=True` **流式**逐块打印模型给出的批改意见(打字机式 print),体现流式输出。
#   5. 全程用 try/except 兜住鉴权/网络/解析异常,程序不崩溃;每步有清晰 print。
#   6. 勿用 tool_choice 强制指定工具(属【超前】识别项);靠工具 description 写清用途、prompt 明确要求用工具统计,引导模型自主触发。
# 【通过标准·指针】见周教程 Day42「通过标准」(不重列);要点:限时跑通无未捕获异常(通过线≤90min) / class+批改入口·对外方法 typing / 流式逐块可见 / ≥1 工具触发并 role=tool 回填→二次请求答复含工具结果 / key 零硬编码 / 仅截至 day42 闭包·≤180 行 / index.md 两行自检
# 【未通过补救·指针】见周教程 Day42「未通过补救方案」(不重列):语法/schema 小错→对照 Day38/Day39 订正+次日重盲写;流式不通→重做 Day36+Day37;FC 不通→重做 Day38+Day39;严重超时(>90min)→第07周前2天补欠账,闸门顺延不取消
# 【越界→隔离目录】并行 tool_calls 全量遍历、tool_choice 强制指定(【超前】);Agent 自动循环(ReAct,第09周);SSE 前端渲染(第10周);async 异步流式(第13周)→欲试放 day42/beyond/,放对目录即留痕
# 【教材·只读】检测期间不翻教材;订正阶段回查 Day36-41「教材与章节」段 + 廖雪峰 10.1 类和实例/12.1 错误处理(不在此重列)
# 【交检】限时计时(记录耗时)、每步 print;index.md 写设计说明 + 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【复验待修】2026-12-27 下午复核:每步 print/重复打印/行数/时限(口径修订后 80min≤90)已核销,余:
#   P1 read_article 的 except ImportError 未改(应 OSError);too_args 拼写未改;if not name in tools 未改
#   P2 word_count_schema 的 "parameters": {} 放错位置(在 function 外,应在 function 内);空答复提示「模型没有返回任何内容」未 print;流式尾补换行
#   P2 index.md 仍无设计说明(自检①已如实写 pydantic ✓)
# ================= 以下开始限时盲写(壳不得改动下方实现行) =================
import json
from pathlib import Path
from typing import Any, Optional

from openai import (
    APIConnectionError,
    AuthenticationError,
    BadRequestError,
    InternalServerError,
    OpenAI,
    RateLimitError,
)
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    """模型配置文件"""

    model_config = SettingsConfigDict(
        env_file=ENV_FILE, env_file_encoding="utf-8", extra="ignore"
    )
    dashscope_api_key: str = Field(default="")
    debug: bool = False

    @field_validator("dashscope_api_key")
    @classmethod
    def required_key(cls, v: str):
        """校验字段是否存在"""
        if not v:
            raise ValueError("缺少DASHSCOPE_API_KEY，请检查.env")
        return v


model_configs = Settings()


def create_client():
    """创建配置client并返回"""
    return OpenAI(
        api_key=model_configs.dashscope_api_key,
        base_url="https://ws-l9ip5sskm8s5scpy.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
    )


def read_article() -> str:
    """读取文章，并返回文案"""
    article_path = Path(__file__).resolve().parent / "essay.md"
    try:
        with article_path.open("r", encoding="utf-8") as f:
            return f.read()
    except ImportError as err:
        print(f"未读取到文件:{err}")
    except Exception as err:
        print(f"读取失败：{err}")
    return ""


def word_count(article: str) -> int:
    return len(article) if isinstance(article, str) else 0


word_count_schema = {
    "type": "function",
    "function": {"name": "word_count", "description": "根据文章，统计文章字数"},
    "parameters": {},
}
tools = {"word_count": word_count}


def handle_tool(name: str, args: dict[str, Any]) -> Any:
    if not name in tools:
        return {"errors": "方法不存在", "details": f"方法{name}不在工具列表里"}
    if name == "word_count":
        act = read_article()
        return word_count(act)
    return tools[name](**args)


def extract_error(err: Exception) -> str:
    """把异常翻译成一句可读的中文说明"""
    if isinstance(err, AuthenticationError):
        return f"鉴权失败,请检查 API key:{err}"
    if isinstance(err, RateLimitError):
        return f"触发限流,请稍后重试:{err}"
    if isinstance(err, (APIConnectionError, InternalServerError)):
        return f"网络或服务异常:{err}"
    if isinstance(err, json.JSONDecodeError):
        return f"tool arguments 不是合法 JSON:{err}"
    if isinstance(err, BadRequestError):
        return f"请求参数不合法:{err}"
    return f"未预期错误[{type(err).__name__}]:{err}"


class EssayGrader:
    """
    作文批改器
    init:初始化记忆，初始化chat
    ask_tool_stream: 处理工具函数，然后流式请求
    ask_ai:ai探测请求
    """

    def __init__(self) -> None:
        self.history: Any = [
            {"role": "system", "content": "你是一位专业耐心的老师，请批改以下作文"}
        ]
        self.client = create_client()

    def del_history_idx(self, idx: Optional[int] = None) -> None:
        """删除到指定位置"""
        index = idx if idx is not None else len(self.history) - 1
        self.history = self.history[:index]

    def ask_tool_stream(self, tool_calls: list[Any], history_index_flag: int) -> str:
        """流式ai请求"""
        for tool in tool_calls:
            tool_call_id = tool.id
            tool_name = tool.function.name
            tool_args_str = tool.function.arguments
            try:
                too_args = json.loads(tool_args_str)
                tool_result = handle_tool(tool_name, too_args)
            except json.JSONDecodeError as err:
                tool_result = {"errors": "参数解析失败", "details": f"{err}"}
            self.history.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call_id,
                    "content": json.dumps(tool_result, ensure_ascii=False),
                }
            )
            print(f"tool_name:{tool_name},args:{too_args}, tool_result:{tool_result}")
        try:
            res_stream = self.client.chat.completions.create(
                model="qwen4-max",
                messages=self.history,
                stream=True,
                tools=[word_count_schema],
            )
            result_content = ""
            for chunk in res_stream:
                if not chunk.choices:
                    continue
                delta = chunk.choices[0].delta

                if delta.content:
                    result_content += delta.content
                    print(delta.content, end="", flush=True)
            self.history.append({"role": "assistant", "content": result_content})
            if result_content == "":
                return "模型没有返回任何内容"
            return result_content
        except Exception as err:
            print(extract_error(err))
            self.del_history_idx(history_index_flag)
            return ""

    def ask_ai(self, msg: str) -> str:
        """普通ai请求"""
        try:
            history_index_flag = len(self.history)
            self.history.append({"role": "user", "content": msg})
            res = self.client.chat.completions.create(
                model="qwen4-max", messages=self.history, tools=[word_count_schema]
            )
            output = res.choices[0].message
            tool_calls_dict = [
                r.model_dump() if hasattr(r, "model_dump") else r
                for r in output.tool_calls or []
            ]
            self.history.append(
                {
                    "role": "assistant",
                    "content": output.content or "",
                    "tool_calls": tool_calls_dict,
                }
            )
            if output.tool_calls:
                return self.ask_tool_stream(output.tool_calls, history_index_flag)
            else:
                return output.content or ""
        except Exception as err:
            print(extract_error(err))
            self.del_history_idx(history_index_flag)
            return ""


if __name__ == "__main__":
    article = read_article()
    if article:
        essay_chat = EssayGrader()
        essay_chat.ask_ai(
            msg=f"""
                    请对下面```包括的文章做以下任务：
                    1.调用工具统计文章字数，直接给总字数
                    2.对文章进行评论和指导,不超过50个字
                    ```{article}```
                """
        )
