# ===== day43 跟练任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:extra_chain_two_steps.py | 位置:学习产物\第07周\day43\extra\ | 规模为主产物子集 | 禁:写死 key;Agent/Tool/Memory 等第09周内容;旧版 langchain-classic 链
# 【题目·逐字抄自教程「跟练清单」】搭一条两级链——第一级让模型把一个主题扩写成三个关键词,第二级把关键词拼成一句广告语;
# 体会 `|` 可以把任意多个组件串起来,每级 print 中间结果。
# 【越界→隔离目录】Agent/Tool/Memory、多轮记忆链(第09周,主教材 47-77 集);
#   旧版 LLMChain/ConversationBufferMemory(langchain-classic,非首教)→欲试放 day43/beyond/,放对目录即留痕
# 【教材·只读】同周教程 Day43「教材与章节」段(模型封装与 LCEL 的指针),不重列 URL
# 【交检】python 跑通无报错;两级链每级都有 print 中间结果;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】顺手 print 第一级输出的类型(看它是消息对象还是字符串)再交给第二级;或把主题换成商品卖点类主题比较效果
# 【复验2026-12-29】通过;P1 partial死代码已删、invoke传参正确,两级print齐全,"仅输出一句话"约束实测生效;合并单链(RunnableLambda)仅加分非必选
#   P2可选 chain_ask: from_messages 单 tuple 写法与列表惯例不一致(不影响运行),顺手统一即可
# ================= 以下开始盲写(壳不得改动下方实现行) =================
import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()
base_url = "https://ws-l9ip5sskm8s5scpy.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
api_key = os.getenv("DASHSCOPE_API_KEY")


model = init_chat_model(
    model="qwen4-max", model_provider="openai", base_url=base_url, api_key=api_key
)


def chain_ask(msg: str):
    """
    让模型把一个主题扩写成三个关键词,
    第二级把关键词拼成一句广告语
    """
    prompt_1 = ChatPromptTemplate.from_messages(
        [
            ("system", "你是一位文学工作者，善于根据主题 总结关键词，扩写内容"),
            ("human", "主题：{msg}，根据主题，扩写成三个关键词,仅输出关键词"),
        ]
    )
    chain_1 = prompt_1 | model | StrOutputParser()
    result_1 = chain_1.invoke({"msg": msg})
    print("关键词:", result_1)

    prompt_2 = ChatPromptTemplate.from_messages(
        ("human", "关键词:{result},把关键词拼成一句广告语,仅输出一句话")
    )
    chain_2 = prompt_2 | model | StrOutputParser()
    result_2 = chain_2.invoke({"result": result_1})
    print(f"广告语：{result_2}")


if __name__ == "__main__":
    chain_ask("2026年的第一场雪")
