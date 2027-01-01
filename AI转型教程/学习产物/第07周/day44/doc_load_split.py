# ===== day44 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:doc_load_split.py | 位置:学习产物\第07周\day44\ | ≤120 行 | 禁:embedding/向量化/Chroma(Day45 首教);rerank/评测(第08周);Agent/Tool/Memory(第09周)
# 【题目·逐字抄自教程「当日产出」】文档加载与切分器(≤120行)
#   确认 langchain-text-splitters 在 venv 内并显式写入 requirements.txt(day43 装 langchain 时已连带安装,今日直接 import);
#   若选 loader 路线体验 TextLoader,另装 langchain-community 并登记(官方已标停维护,仅作教学体验)
#   用文件读写(已学 open/with)或 LangChain 文档加载器读入一份本地文本文档(可先在程序内用 with open("w") 生成一份中英文混合的 sample 文档,保证文件必存在)
#   用文本切分器按设定的 chunk_size 与 chunk_overlap 把文档切成若干片段
#   输入:本地文档路径 + 切分参数;输出:打印片段总数、每个片段的长度、首片段与尾片段的内容
#   必须覆盖行为:切分参数可调(至少演示两组不同 chunk_size 的效果并对比片段数)、每步有 print、片段内容非空校验(所用知识点清单见教程,指针不重列)
# 【越界→隔离目录】embedding/向量化/Chroma(Day45);SemanticChunker/token/结构类切分器(进阶,主教材 88-90 集);rerank/评测(第08周)→欲试放 day44/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day44「教材与章节」段;⚠ 勿顺翻:主教材 88-90 集(只作了解)与 47-77 集(第09周;其中 47-59 旧Memory/65-77 旧Agent 过时勿看)、splitters 页 token/结构类子页、Datawhale C4/4-6(Day45-47)
# 【交检】跑通无报错、每步 print;index.md 覆盖全部学习内容(代码块纯 Python 可运行,禁混 JS 语法)并写末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】打印相邻片段的重叠文字直观感受 chunk_overlap;或换一份中文占比更高的文档观察切分差异
# 【复验待修】(2026-12-30 复验)全部销项:非空校验已补(len>0 守卫);依赖以 pyproject.toml 登记为唯一载体(不判 requirements 字面欠项);index 已补 Document 导入;sum 属往期已学(day25 等),②无需回填
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from myAgent.utils import MyTextLoader
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter


def main(path: Path):
    """读取文件，切割并打印"""
    try:
        text_loader = MyTextLoader(path)
        text_document = text_loader.load()
        print(f"正文document{text_document}")

        split_100 = RecursiveCharacterTextSplitter(
            chunk_size=100, chunk_overlap=10, add_start_index=True
        )
        chunk_100 = split_100.split_documents(text_document)
        chunk_100_len = len(chunk_100)
        if chunk_100_len > 0:
            print(f"chunk_100 分片{chunk_100_len}")
            print(f"chunk_100 首片：{chunk_100[0].page_content}")
            print(f"chunk_100 尾片：{chunk_100[-1].page_content}")
            print(f"chunk_100 片长 {[len(r.page_content) for r in chunk_100]}")
        else:
            print("chunk_100切片失败")

        split_200 = RecursiveCharacterTextSplitter(
            chunk_size=200, chunk_overlap=20, add_start_index=True
        )
        chunk_200 = split_200.split_documents(text_document)
        chunk_200_len = len(chunk_200)
        if chunk_200_len > 0:
            print(f"chunk_200 分片{chunk_200_len}")
            print(f"chunk_200 首片：{chunk_200[0].page_content}")
            print(f"chunk_200 尾片：{chunk_200[-1].page_content}")
            print(f"chunk_200 片长 {[len(r.page_content) for r in chunk_200]}")
        else:
            print("chunk_200切片失败")
    except FileNotFoundError as err:
        print(f"未找到文件{err}")
    except Exception as err:
        print(f"未知错误{err}")


if __name__ == "__main__":
    file_path = Path(__file__).resolve().parent / "面试题.md"
    main(file_path)
