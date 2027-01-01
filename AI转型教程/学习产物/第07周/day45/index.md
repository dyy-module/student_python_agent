# day45 学习笔记 · 向量数据库与 embedding:Chroma 本地建库 / 存取(学习者本人填写)

## 什么是向量
向量就一组有序的数字列表，描述一个事务的特征
维度： 数字的个数 
    [116.4, 39.9] 二维
    [175, 60, 25] 三维
    [0.12, -0.38, ..., 0.91] n维

## 什么是embedding,即向量化
把一段文字映射成向量，让意思相近变成数字相近
原因：大模型不懂意思相近，但能计算向量的相似性

### 怎么衡量“相近”？
方法	含义	特点
余弦相似度	两个向量夹角的余弦值	最常用，只看方向不看长度，值域 [-1, 1]
点积	向量对应位相乘再求和	向量归一化后等价于余弦
欧氏距离	两点之间的直线距离	越小越相似，值域 [0, +∞)

## 向量模型目前大致状况：
开源和闭源的差距已经很小了，真正的差距在工程细节。

模型	阵营	强项	注意点
OpenAI text-embedding-3-large	闭源	生态最成熟、便宜（$0.13/百万 token）、稳定	中文不是最优，但够用
Gemini Embedding 2	闭源	文本、图片、音频、视频统一向量空间，全能选手	单价略高（$0.20/百万 token）
Voyage 4	闭源	专为检索而生，RAG 圈口碑最好，多模型共享向量空间	国内访问不便
Cohere Embed v5	闭源	128K 超长上下文，企业合规成熟	价格偏高
Qwen3-Embedding-8B	开源	开源第一梯队，32K 上下文，MRL 可调维度	8B 需要好显卡
Qwen3-Embedding-0.6B	开源	消费级显卡能跑，性价比极高	效果略逊于 8B，但够用
BGE-M3	开源	多语言、混合检索（稠密、稀疏、多向量）	纯稠密检索不是最强，但工程上最省心

## 向量数据库

层级	代表	本质	适合
索引库	FAISS、hnswlib	一个 Python 库，没有服务	纯本地、单机、数据不常变
通用数据库的向量插件	pgvector、Redis、OpenSearch	在已有数据库上加向量功能	已有 PG/Redis，数据量中小
专用向量数据库	Milvus、Qdrant、Weaviate、Pinecone	独立服务，为向量检索而生	大规模、生产环境

### 主流盘点
产品	类型	规模	混合检索	一句话点评
Chroma	嵌入式	<10 万条	弱	5 分钟上手，新手和 demo 首选
FAISS	库	单机可到千万	无	Meta 出品，纯检索最快，但没有管理功能
pgvector	PG 插件	百万级内	需自己拼	已有 Postgres 的团队最省心，SQL 直接查
Qdrant	专用 DB	百万到千万	✅	Rust 写的，性能好、过滤强、自部署成本低
Weaviate	专用 DB	千万级	✅ 最强	混合检索（向量+BM25+过滤）原生支持最好，文档优秀
Milvus	专用 DB	十亿级	✅	开源规模天花板，存储计算分离，架构最重
Pinecone	云托管	弹性	✅	全托管 Serverless，零运维，但数据出境、长期成本高
Redis	通用+向量	中等	✅	向量+缓存+业务数据一个平台，已有 Redis 的团队好用
### 怎么选？按场景对号入座
你的情况	推荐	理由
学习、做 demo、个人项目	Chroma	零配置，pip install 就能跑
已有 Postgres，数据量 <100 万	pgvector	不用新增服务，SQL 一把梭
需要 metadata 过滤 + 高性能，自己部署	Qdrant	轻量、Rust 性能好、运维简单
需要强混合检索（向量+关键词+条件）	Weaviate	混合检索是它的看家本领
数据上亿、多租户、要水平扩展	Milvus / Zilliz Cloud	存算分离，专为十亿级设计
不想运维、预算充足、数据不敏感	Pinecone	全托管，按用量付费

数据量 < 10 万？
├── 是 → Chroma（学习/demo）
└── 否 → 已有 Postgres？
         ├── 是 → pgvector（<100 万条）
         └── 否 → 需要混合检索？
                  ├── 强需求 → Weaviate
                  └── 一般 → 数据上亿？
                            ├── 是 → Milvus
                            └── 否 → Qdrant

## chromadb
客户端(Client)->集合(Collection)->记录(Record)
Chroma 自带向量模型 all-MiniLM-L6-v2，基于 Sentence Transformers 的轻量级模型，本地运行，免费。
但 all-MiniLM-L6-v2 中文语境效果很差，所以需要替换模型

### 客户端(Client):连接 Chroma 的三种方式
- EphemeralClient（内存模式） ：数据在进程结束后丢失，适合测试和原型验证。
- PersistentClient （本地持久化） ：数据写入磁盘，是最常用的本地开发模式。
- CloudClient （远程服务）(老版本httpClient) ：连接已启动的 Chroma 服务器。需要先运行
- chromadb.Client()：在 Python 中启动内存服务器并返回客户端的便捷入口，本质上仍属于内存/临时范式，与 EphemeralClient 高度重叠。
#### 客户端参数
- name： 集合的唯一标识 必填
- embedding_function： 决定向量化方式，如果不传，默认使用 Chroma 内置的  all-MiniLM-L6-v2，本地运行 免费 中文不友好

- metadata：集合的描述性信息,键名可以自由定义，但值的类型受到严格限制
    基本类型：字符串（str）、整数（int）、浮点数（float）、布尔值（bool）
    数组类型：上述基本类型的数组，例如 ["tag1", "tag2"] 或 [1, 2, 3]
    需要遵守的约束：
        None 会被直接拒绝：传入 None 作为 metadata 的值会抛出 ValueError。
        数组元素必须同类型：一个数组里不能混用字符串和数字，且不允许空数组 []


- configuration：索引与性能调优的核心
这是参数最丰富、也最影响性能的部分。它决定了集合底层向量索引（单节点默认为 HNSW 索引）的构建和检索方式。
配置通过嵌套的 configuration={"hnsw": {...}} 结构传入
cosine：余弦相似度，适合文本和归一化向量
l2：欧氏距离，默认值，对向量模长敏感。
ip：内积，常用于推荐系统。

参数	作用	默认值	创建后可修改？
space	距离度量函数，决定“相似”的定义	l2	不可修改
ef_construction	建索引时的候选列表大小，越高索引质量越好，但构建越慢	100	不可修改
max_neighbors	图中每个节点的最大连接数，越高召回率越好，但内存占用越大	16	不可修改
ef_search	查询时的候选列表大小，越高检索越准，但查询越慢	100	可修改
num_threads	构建或搜索时使用的线程数	CPU 核心数	可修改
batch_size	索引操作中每批处理的向量数量	100	可修改
sync_threshold	索引同步到持久化存储的阈值	1000	可修改
resize_factor	索引扩容时的增长比例	1.2	可修改

```text
import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from chromadb.api.types import EmbeddingFunction, Documents, Embeddings 

class MyCustomEmbeddingFunction(EmbeddingFunction[Documents]):
    def __init__(self, some_param: str):
        self.some_param = some_param
        # 在这里初始化你的模型，例如加载本地模型或设置 API 客户端

    def __call__(self, input: Documents) -> Embeddings:
        # input 是一个 List[str]
        # 返回一个 List[List[float]]，每个内层列表是一个向量
        embeddings = [your_model.encode(text) for text in input]
        return embeddings

# ---------- 1. 连接持久化客户端 ----------
client = chromadb.PersistentClient(path="./chroma_demo")

# ---------- 2. 创建集合：带齐所有参数 ----------
collection = client.create_collection(
    name="docs_v1",                                  # 必需：3–512 字符，小写字母/数字开头结尾
    metadata={                                        # 可选：集合级描述信息（整体覆盖式更新）
        "description": "产品文档向量库",
        "created_by": "demo_script",
        "version": 1,
    },
    embedding_function=DefaultEmbeddingFunction(),   # 可选：不传则用内置 all-MiniLM-L6-v2
    configuration={                                   # 可选：底层索引调优
        "hnsw": {
            # —— 创建后不可修改 ——
            "space": "cosine",              # 距离度量：cosine / l2 / ip，默认 l2
            "ef_construction": 200,         # 建索引候选列表大小，默认 100
            "max_neighbors": 32,            # 每节点最大连接数，默认 16
            # —— 创建后可修改 ——
            "ef_search": 150,               # 查询候选列表大小，默认 100
            "num_threads": 4,               # 线程数，默认 CPU 核心数
            "batch_size": 200,              # 每批处理向量数，默认 100
            "sync_threshold": 1000,         # 持久化同步阈值，默认 1000
            "resize_factor": 1.2,           # 索引扩容比例，默认 1.2
        }
    },
)

print("创建完成，配置如下：")
print("name        :", collection.name)
print("metadata    :", collection.metadata)
print("configuration:", collection.configuration)
```

### 集合（Collection）：数据的基本容器
```python
import chromadb

client = chromadb.EphemeralClient()

#创建集合
# metadata "hnsw:space"  可选 "cosine" / "l2" / "ip"
collection = client.create_collection(name="test", metadata={"hnsw:space": "cosine"})

#获取集合
test_set = client.get_collection(name="test")

# 获取或创建结合，（推荐） ：不存在则创建，存在则直接返回，避免先查后建的竞态问题。
get_or_create = client.get_or_create_collection(name="test_2")

# 列表
list_collection = client.list_collections()
print("list_collection:", list_collection)
# list_collection: [Collection(name=test_2), Collection(name=test)]

# 删除
client.delete_collection(name="test_2")
list_collection2 = client.list_collections()
print("list_collection:", list_collection2)
# list_collection: [Collection(name=test)]

```

### 操作数据
add： 仅插入新记录
update： 仅更新已有记录
upsert： 插入或更新（最常用）
参数：
ids: list[str] 必填
documets: list[str]  doc.page_content
embeddings: list[list[float]] 对 doc.page_content 调模型得到
metadatas:list[dict] doc.metadata

delete： 按条件删除
    ids: 按id删除
    where:它会删除集合中所有符合where筛选条件的项 {"chapter": "20"}

#### id:内容哈希 ID 步骤：
1. 规范化文本，哈希前必须先消除“无意义差异”，否则同一段话换个换行符就变成新 ID
2. 构造确定性的复合键
3. 生成 ID：UUID v5 或 SHA-256 截断
4. 配合 upsert 实现幂等写入

id 生成
- UUID v5（推荐，标准且直接输出合法 UUID 字符串）
- 方案 B：SHA-256 截断成 UUID 格式（更现代，碰撞概率同量级）

```python
import uuid

# 固定命名空间，全局唯一，不要每次运行重新生成
# UUID(name) name 为命名空间,一个合法的 UUID 字符串必须包含正好 32 个十六进制数字（0-9, a-f）
# 内置命名空间有四个可选
# uuid.NAMESPACE_URL	通用内容键，最常用
# uuid.NAMESPACE_DNS	域名/主机名相关
# uuid.NAMESPACE_OID	ISO 对象标识符
# uuid.NAMESPACE_X500	X.500 目录名
# 命名空间+key 一致，生成的id 一致
NAMESPACE = uuid.UUID(uuid.NAMESPACE_URL)
NAMESPACE = uuid.UUID("6f1b8c2a-3d4e-5f60-9a7b-8c9d0e1f2a3b")

def make_id_v5(key: str) -> str:
    return str(uuid.uuid5(NAMESPACE, key))

import hashlib

def make_id_sha256(key: str) -> str:
    digest = hashlib.sha256(key.encode("utf-8")).digest()
    return str(uuid.UUID(bytes=digest[:16]))  # 取前 128 bit

```

#### document 和 embedding
1. 只传 documents（自动嵌入）
    Chroma 会使用集合配置的 embedding_function，在内部自动为这些文档生成向量
2. 只传 embeddings（纯向量）
    适用于你已经有向量、且不需要保留原始文本的场景。此时集合通常应配置为 embedding_function=None，以避免自动嵌入。
3. 同时传 documents 和 embeddings（最常用）
    Chroma 会将两者原样存储，不会对你的文档重新进行嵌入计算。这让你可以自由选择：用外部模型生成向量，同时保留原文用于展示或关键词过滤


### 读取检索
query :向量相似度搜索,query 执行最近邻搜索，返回按相似度排序的结果
get:无条件检索,不做相似度排序，用于按 ID 或条件取回记录，支持分页

```python
from typing import TypedDict

class QueryResult(TypedDict):
    ids: List[IDs]
    embeddings: Optional[List[Embeddings]]
    documents: Optional[List[List[Document]]]
    uris: Optional[List[List[URI]]]
    metadatas: Optional[List[List[Metadata]]]
    distances: Optional[List[List[float]]]
    included: Include

class GetResult(TypedDict):
    ids: List[ID]
    embeddings: Optional[Embeddings]
    documents: Optional[List[Document]]
    uris: Optional[URIs]
    metadatas: Optional[List[Metadata]]
    included: Include
    
```

默认情况下，Query 返回documents、metadatas和distances，而 Get 返回documents和metadatas。
用于include控制返回的内容。ids始终返回
include ['embeddings']

### 过滤
where ：元数据过滤（where） 支持等值、比较和逻辑组合
where_document：文档内容过滤（where_document） 支持 $contains 等操作，对文档文本进行子串匹配

### record
字段	必填	说明
id	✅	唯一字符串，如 "doc_001"
document	可选	原文，Chroma 会自动 embedding 
embedding	可选	你自己算好的向量。
metadata	可选	字典，用于过滤，如 {"source": "faq", "page": 3}

## 两行自检
- ① 我说不出出处的知识点:无
- ② 学了但没落进任何行为的知识点: CloudClient,add,update,delete 等
