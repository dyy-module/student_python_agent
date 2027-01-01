# ===== day45 产物任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:vector_store_build.py | 位置:学习产物\第07周\day45\ | ≤120 行 | 禁:query/检索/retriever(Day46 首教);rerank/评测(第08周);Agent/Tool/Memory(第09周)
# 【题目·逐字抄自教程「当日产出」】向量库建库与写入(≤120行)
#   在 venv 内 pip 安装 chromadb,并把依赖登记进 pyproject.toml(与 day43/44 同口径)
#   复用 day44 切分得到的片段(可在程序内重新读文档并切分,或直接内置几条示例片段)
#   用 Chroma 创建本地集合,把片段向量化后写入,每条分配唯一 id
#   若 embedding 走国产模型 API,api_key 必须用 os.environ 读取,零硬编码
#   输入:一组文档片段;输出:打印成功写入的条数、集合名称、以及其中一条片段的向量维度(如可取)
#   必须覆盖行为:写入前后用 count 对比、对同一 id 二次 add 观察并 print 实际行为(抛异常或静默忽略)并用 count 验证是否写入、每步有 print
# 【越界→隔离目录】query/相似度检索/95 集检索方法(Day46)、C4/4 §3.2 起(Day46)、rerank/评测(第08周)→欲试放 day45/beyond/,放对目录即留痕
# 【教材·只读】精读页见周教程 Day45「教材与章节」段;⚠ 勿顺翻:95 集/Day46、C4/4 §3.2 起/Day46、C4/5-6、Chroma Cloud/where 过滤(进阶)、主教材 47-77 集(第09周)
# 【交检】python 跑通无报错、每步 print;index.md 覆盖全部学习内容(代码块纯 Python 可运行,禁混 JS 语法)并写末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】embedding 改走百炼 API 路线对比内置函数;或把重复 id 实测结论记入 index.md
# ================= 以下开始盲写(壳不得改动下方实现行) =================
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

import chromadb
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from myAgent import ChatClient, ModelName
from myAgent.utils import MyTextLoader

client = ChatClient(model_name=ModelName.qwen37_text_embedding)


def read_and_split(file_path: str | Path) -> list[Document]:
    """
    读取文件
    分割为documents
    """
    try:
        text_loader = MyTextLoader(file_path)
        text = text_loader.load()

        split_rec = RecursiveCharacterTextSplitter(
            chunk_size=200, chunk_overlap=20, add_start_index=True
        )
        result_doc = split_rec.split_documents(text)
        return result_doc
    except FileNotFoundError:
        print(f"文件未找到：{file_path}")
    except Exception as err:
        print(f"read_and_split 错误{err}")

    return []


def embedding_by_model(texts: list[str]) -> list[list[float]]:
    """文档向量化，返回向量数据"""
    results_vector = []
    for text in texts:
        try:
            res = client.ask_embedding(input=text)
            results_vector.append(res.data[0].embedding)
        except Exception as err:
            print(f"向量化失败，{text}{err}")
    return results_vector


def get_id_by_keys(texts):
    """根据key 生成id"""
    return [str(uuid5(NAMESPACE_URL, t)) for t in texts]


def main():
    """输入:一组文档片段;输出:打印成功写入的条数、集合名称、以及其中一条片段的向量维度"""
    base_file_path = Path(__file__).resolve().parent
    file_path = base_file_path / "面试题.md"
    file_docs = read_and_split(file_path)
    if len(file_docs) <= 0:
        print("切片为空")
        return
    texts = [r.page_content for r in file_docs]
    embeddings = embedding_by_model(texts)
    print("片段：", texts)
    ids = get_id_by_keys(texts)
    metadatas = [
        {"file_path": file_path.name, "chunk_index": i} for i in range(len(texts))
    ]

    if len(texts) == len(embeddings):
        client = chromadb.PersistentClient(base_file_path / "vector_store")
        collection = client.get_or_create_collection(name="vector_store")
        print("写入前条数", collection.count())
        collection.upsert(
            ids=ids,
            documents=texts,
            embeddings=embeddings,  # type: ignore
            metadatas=metadatas,  # type: ignore
        )

        read_collection = client.get_collection(name="vector_store")

        print("集合名称：", read_collection.name)
        print("成功条数", read_collection.count())

        first = read_collection.get(limit=1, include=["embeddings"])
        print(f"第一条向量维度: {len(first['embeddings'][0])}")  # type: ignore

    else:
        print("切片和向量数量不一致")


if __name__ == "__main__":
    main()
