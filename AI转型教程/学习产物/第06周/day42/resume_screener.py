# ===== day42 闸门复练题(等价迁移)· 任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:resume_screener.py | 位置:学习产物\第06周\day42\ | ≤180 行(检测日口径) | 禁:明文 key;tool_choice 强制、并行 tool_calls、Agent 循环(【超前】)
# 【题目】(通过线≤90min;45min 为熟练参考线),不看教材、不看本周产物,独立盲写「AI 简历初筛器」:
#   1. 用类封装(如 ResumeScreener),__init__ 从环境变量读取 API key(零硬编码)并初始化 OpenAI 兼容客户端;初筛入口/对外方法用类型提示标注参数与返回
#   2. 定义至少 1 个本地工具及其 JSON schema(如 keyword_hits 检查简历命中岗位关键词 / count_lines 统计简历文件行数),工具对应一个本地函数;
#   参数用短值(关键词列表或文件路径),不要让模型传整份简历全文
#   3. 提交一份(硬编码或读同目录 resume.md)简历+岗位要求(如「Python 后端实习生」),先带 tools 请求模型;
#   若返回 tool_calls:json.loads 解析 arguments → 调用本地工具 → 以 role="tool"(带 tool_call_id)回填 messages
#   4. 二次请求,以 stream=True 流式逐块打印初筛结论(录用建议+理由,打字机式 print),答复正文必须非空可见
#   5. 全程用 try/except 兜住鉴权/网络/解析异常,程序不崩溃;每步有清晰 print(工具名、参数、工具结果、空答复兜底提示)
#   6. 勿用 tool_choice 强制;靠工具 description 写清用途、prompt 明确要求先调工具再下结论
# 【通过标准】限时完成(通过线≤90min;45min 为熟练参考线),一次跑通无未捕获异常;class+初筛入口/对外方法 typing;流式逐块可见且正文非空;
#  ≥1 工具被触发→本地执行→role="tool" 回填→二次答复含工具结果;key 零硬编码;仅用截至 day42 闭包;≤180 行(空行不计,有效行口径)
# 【越界→隔离目录】tool_choice 强制、并行 tool_calls、Agent 循环(第09周)、SSE 前端渲染(第10周)、async 异步流式(第13周)→欲试放 day42/beyond/,
#  放对目录即留痕
# 【教材·只读】闭包与精读页回查周教程 Day36-41「教材与章节」段(不在此重列);上轮教训:工具参数别让模型复述长文本,key 在 学习产物/.env 需先加载
# 【交检】复练不计入周日对账清单;跑通后喊「验收day42复练题」;不写 index.md,口头自检①说不出出处②学了没落进行为
# 【复验待修】2026-12-27 终检+代补:复练通过(四维 4/5/5/4);残余 P2 全部核销(print 去 tool_args / 空答复 print / prompt 明说先调工具 / 流式末 print() 换行)✅
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from openai import (
    OpenAI,
    AuthenticationError,
    InternalServerError,
    APIError,
    RateLimitError,
    BadRequestError,
)


import os
from pathlib import Path
from dotenv import load_dotenv
from typing import Any
import json

load_dotenv()
base_url = "https://ws-l9ip5sskm8s5scpy.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
api_key = os.getenv("DASHSCOPE_API_KEY")


def create_client() -> OpenAI:
    """初始化client"""
    return OpenAI(base_url=base_url, api_key=api_key)


def key_words_filter(d: str) -> bool:
    """关键词筛查，全部含有即通过"""
    key_words = ["react", "python"]
    flag = True
    for key in key_words:
        if key not in d.lower():
            flag = False
    return flag


def read_resume_screener(path: str) -> str:
    """读取简历文档"""
    try:
        file_path = Path(path)
        with file_path.open("r", encoding="utf-8") as f:
            return f.read()
    except Exception as err:
        print(f"文件读取失败：{err}")
        return ""


def check_resume_screener(path: str) -> bool:
    """工具：校验简历是否含有关键词"""
    d = read_resume_screener(path)
    return key_words_filter(d)


check_resume_screener_schema = {
    "type": "function",
    "function": {
        "name": "check_resume_screener",
        "description": "根据关键词，初次筛选简历",
        "parameters": {
            "type": "object",
            "properties": {"path": {"type": "string", "description": "简历文件地址"}},
            "required": ["path"],
        },
    },
}


def trans_ai_err(err: Exception) -> str:
    """错误提示翻译"""
    if isinstance(err, AuthenticationError):
        return f"身份校验失败：{err}"
    if isinstance(err, InternalServerError):
        return f"请检查网络：{err}"
    if isinstance(err, RateLimitError):
        return f"请求过于频繁：{err}"
    if isinstance(err, BadRequestError):
        return f"请求参数有问题：{err}"
    if isinstance(err, APIError):
        return f"模型服务问题：{err}"
    return f"未知错误:{err}"


class ResumeScreener:
    """ai简历筛查器"""

    def __init__(self) -> None:
        self.history: Any = [
            {
                "role": "system",
                "content": "你是一位专业的hr助手，能准确的对简历进行初筛并评价",
            }
        ]
        client = create_client()
        self.chat_create = client.chat.completions.create

    def ask_stream(self, tool_calls: list[Any], history_start: int) -> str:
        """处理工具函数，流式处理二次请求"""
        for tool in tool_calls:
            tool_call_id = tool.id
            tool_name = tool.function.name
            try:
                if tool_name != "check_resume_screener":
                    tool_result = {
                        "errors": "工具未找到",
                        "details": "不在工具列表范围内",
                    }
                else:
                    tool_args = json.loads(tool.function.arguments)
                    if tool_args.get("path", None) is not None:
                        tool_result = check_resume_screener(tool_args["path"])
                    else:
                        tool_result = {"errors": "参数缺少", "details": tool_args}
                print(tool_name, tool_result)
            except json.JSONDecodeError as err:
                tool_result = {"errors": "参数解析失败", "details": err}
            self.history.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call_id,
                    "content": json.dumps(tool_result, ensure_ascii=False),
                }
            )

        try:
            res_stream = self.chat_create(
                model="qwen4-max",
                messages=self.history,
                tools=[check_resume_screener_schema],
                stream=True,
            )
            all_content = ""
            for chunk in res_stream:
                if not chunk.choices:
                    continue
                delta = chunk.choices[0].delta

                if delta.content:
                    print(delta.content, end="", flush=True)
                    all_content += delta.content

            print()
            self.history.append({"role": "assistant", "content": all_content})
            if not all_content:
                print("模型未返回内容")
            return all_content if all_content else "模型未返回内容"
        except Exception as err:
            print(trans_ai_err(err))
            self.history = self.history[:history_start]
            return ""

    def ask_ai(self, msg: str) -> str:
        """处理ai与记忆流程,兜底错误"""
        history_start = len(self.history)
        self.history.append({"role": "user", "content": msg})
        try:
            res = self.chat_create(
                model="qwen4-max",
                messages=self.history,
                tools=[check_resume_screener_schema],
            )
            out_put = res.choices[0].message
            self.history.append(
                {
                    "role": "assistant",
                    "content": out_put.content or "",
                    "tool_calls": [
                        r.model_dump() if hasattr(r, "model_dump") else r
                        for r in out_put.tool_calls or []
                    ],
                }
            )
            if out_put.tool_calls:
                return self.ask_stream(out_put.tool_calls, history_start)
            else:
                result = out_put.content or "模型未返回内容"
                print(result)
                return result
        except Exception as err:
            print(trans_ai_err(err))
            self.history = self.history[:history_start]
            return ""


if __name__ == "__main__":
    resumeScreener = ResumeScreener()
    file_path = Path(__file__).resolve().parents[4] / "Resume/杜洋阳-B端版本-现用.md"
    file_path_str = str(file_path)
    jd = read_resume_screener(file_path_str)
    resumeScreener.ask_ai(f"""
                          岗位：agent开发工程师
                          请先调用 check_resume_screener 工具（path 传入下方路径）完成初筛,再以专业的角度筛选以下简历,给出评价：
                          1.是否通过。
                          2.在市场上的梯度排名，并给出评判利用
                          path:{file_path}
                          简历：{jd}
                          """)
