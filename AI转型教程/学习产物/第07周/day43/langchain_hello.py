# ===== day43 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:langchain_hello.py | 位置:学习产物\第07周\day43\ | ≤120 行 | 禁:写死 key;Agent/Tool/Memory 等第09周内容;旧版 langchain-classic 链
# 【题目·逐字抄自教程「当日产出」】LangChain 最小问答链(≤120行)
#   在 venv 内 pip 安装 langchain 及所选国产模型对应的 langchain 集成包,并把依赖写入 requirements.txt
#   用 LangChain 封装一个国产大模型(通义千问/DeepSeek/GLM 任一,如 ChatDeepSeek/ChatQwen/ChatOpenAI,见「教材与章节」模型封装);
#   api_key 必须用 os.environ 从环境变量读取,零硬编码
#   用 ChatPromptTemplate 定义一个含至少一个变量占位的提示模板
#   用 LCEL 的 `|` 把"提示模板 | 模型 | 输出解析器"串成一条链
#   输入:一个主题字符串;输出:模型对该主题的一句话解释,print 出来
#   必须覆盖行为:模板变量被正确填充、链的 invoke 调用成功、解析器把结果转为字符串、每步有 print(打印所用模型名、模板、最终回答)(所用知识点清单见教程,指针不重列)
# 【越界→隔离目录】Agent/Tool/Memory、多轮记忆链(第09周,主教材 47-77 集);旧版 LLMChain/ConversationBufferMemory(langchain-classic,非首教)→欲试放 day43/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day43「教材与章节」段(模型封装三选一 / 官方 models 页 / Datawhale C3/2);⚠ 勿顺翻:主教材 47-77 集、智谱页「高级功能」「对话记忆管理」、官方站 agents/tools/middleware 均属第09周
# 【交检】跑通无报错、每步 print;index.md 覆盖全部学习内容(代码块纯 Python 可运行,禁混 JS 语法)并写末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】打印所用模型名/模板/最终回答时用 f-string;或换另一家国产端点比较同一提示的输出差异
# 【复验2026-12-29】通过(4/5/5/4);首验P1两处print已补、"只输出一句话"约束实测生效;requirements与pyproject等价已核销(教程字面待周日对账);f-string/RunnableLambda均属加分非必选
#   P2 ask_ai: print(f"模型{model.name}") 实测输出"模型None"——name 不是模型标识;想一想模型对象上哪个属性存着 qwen4-max(可用 dir() 探索),改打印它,自跑确认即可不需再复验
#   P2可选 ask_ai: os.getenv 缺 key 仍静默 None,显式校验早失败更稳(不卡通过)
# ================= 以下开始盲写(壳不得改动下方实现行) =================
import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
api_key = os.getenv("DASHSCOPE_API_KEY")
base_url = "https://ws-l9ip5sskm8s5scpy.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"


def ask_ai(msg):
    """
    定义调用模型,
    输入:一个主题字符串;
    输出:模型对该主题的一句话解释
    """
    model = init_chat_model(
        model="openai:qwen4-max", base_url=base_url, api_key=api_key
    )

    # 用 ChatPromptTemplate 定义一个含至少一个变量占位的提示模板
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "你是一位文学大师，擅长总结主题"),
            ("human", "主题{msg}，对该主题的一句话评价,只输出一句话"),
        ]
    )
    print(f"模板{prompt}")
    print(f"模型{model.model_name}")
    print(dir(model))
    chain = prompt | model | StrOutputParser()
    result = chain.invoke({"msg": msg})
    print(result)


if __name__ == "__main__":
    ask_ai("2026年的互联网职场")
