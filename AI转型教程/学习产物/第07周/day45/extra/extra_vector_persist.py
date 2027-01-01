# ===== day45 跟练任务说明 v3.1(实现由你本人盲写于本注释下方) =====
# 文件:extra_vector_persist.py | 位置:学习产物\第07周\day45\extra\ | 规模为主产物子集 | 禁:query/检索(Day46);rerank/评测(第08周)
# 【题目·逐字抄自教程「跟练清单」】把 Chroma 从内存版换成持久化到本地目录,写入几条片段后重建客户端再读回,验证数据仍在,体会"持久化 vs 内存"的差别。
# 【越界→隔离目录】同主产物:query/相似度检索(Day46)、rerank(第08周)→欲试放 day45/beyond/,放对目录即留痕
# 【教材·只读】同周教程 Day45「教材与章节」段指针,不重列 URL;⚠ PersistentClient 用法见 Chroma Python Client 参考页,勿顺翻 CloudClient
# 【交检】python 跑通无报错;重建客户端后读回并 print 验证(如 count/内容)数据仍在;index.md 末两行自检(①我说不出出处的知识点,没有写"无";②学了但没落进任何行为的知识点)
# 【加分可选】对比内存版与持久化版在进程结束后的差别,结论记入 index.md
# ================= 以下开始盲写(壳不得改动下方实现行) =================
import os
import uuid
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import chromadb
from dotenv import load_dotenv
from langchain_core.document_loaders import BaseLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from openai import (
    AuthenticationError,
    OpenAI,
    OpenAIError,
)

load_dotenv()
api_key = os.getenv("DASHSCOPE_API_KEY")
base_url = os.getenv("DASHSCOPE_BASE_URL")

client = OpenAI(api_key=api_key, base_url=base_url)


def make_id_v5(key: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_URL, key))


class TextLoader(BaseLoader):
    """文本读取器"""

    def __init__(self, path: str | Path, encoding: str = "utf-8") -> None:
        self.path = Path(path)
        self.encoding = encoding

    def lazy_load(self) -> Iterator[Document]:
        with self.path.open("r", encoding=self.encoding) as f:
            yield Document(
                page_content=f.read(), metadata={"file_path": str(self.path)}
            )

    def load(self) -> list[Document]:
        return list(self.lazy_load())


def embedding_ask(msg: str):
    """文本向量化模型调用,返回向量数据"""
    try:
        res = client.embeddings.create(input=msg, model="qwen3.7-text-embedding")
        result = res.data[0].embedding
        return result
    except AuthenticationError as err:
        print(f"身份校验失败{err}")
    except OpenAIError as err:
        print(f"未知错误：{err}")
    return []


def split_document(path: str | Path) -> list[Document]:
    """读取文档，切割文本,返回Document"""
    try:
        text_loader = TextLoader(path)
        text_documents = text_loader.lazy_load()

        text_split = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=20)
        result = text_split.split_documents(text_documents)
        return result
    except FileNotFoundError:
        print(f"文件未找到:{path}")
        return []
    except Exception as err:
        print(f"{err}")
        return []


def main():
    """把 Chroma 从内存版换成持久化到本地目录,写入几条片段后重建客户端再读回"""
    file_path = Path(__file__).parents[1] / "面试题.md"
    file_doc = split_document(file_path)

    texts = [r.page_content for r in file_doc]
    print(f"texts:{texts}")
    result_vector = []
    if len(texts) > 0:
        for doc_text in texts:
            vector_result = embedding_ask(doc_text)
            result_vector.append(vector_result)
    else:
        print("切片内容为空，请检查")

    ids = [make_id_v5(t) for t in texts]
    metadatas: Any = [
        {"file_path": file_path.name, "chunk_index": i} for i in range(len(texts))
    ]

    if len(result_vector) == len(texts):
        # ---ephemeralclient 内存缓存
        temporary_client = chromadb.EphemeralClient()
        temporary_collection = temporary_client.get_or_create_collection(
            name="temporary"
        )

        temporary_collection.upsert(
            ids=ids, documents=texts, embeddings=result_vector, metadatas=metadatas
        )

        # ---- 持久缓存
        file_path = Path(__file__).resolve().parent / "test"
        persistent_client = chromadb.PersistentClient(path=str(file_path))
        persistent_collection = persistent_client.get_or_create_collection(
            name="persistent",
        )

        persistent_collection.upsert(
            ids=ids, documents=texts, embeddings=result_vector, metadatas=metadatas
        )

        # ---- 重开连接
        persistent_client2 = chromadb.PersistentClient(path=str(file_path))
        persistent_collection2 = persistent_client2.get_collection(
            name="persistent",
        )
        print("count:", persistent_collection2.count())
        print(persistent_collection2.get(ids=[ids[0]]))

    else:
        print("切片和向量长度不一致")


if __name__ == "__main__":
    main()
