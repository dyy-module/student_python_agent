# day44 学习笔记 · 文档加载与切分:loader / text splitter / chunk_size 与 overlap(学习者本人填写)
## 文档加载器
文档加载器（Document Loader）只做一件事：把某种来源（文件、网页、数据库、API）的原始内容，变成 LangChain 通用的 Document 对象。

两个核心对象(langchain_core)：
- Document:全 LangChain 通用的“数据货币”

```python
from langchain_core.documents import Document

Document(
    page_content="正文文本",                       # 必填
    metadata={"source": "docs/a.md", "page": 1},   # 切分后每个小块都继承它
)

```
- BaseLoader:加载器接口

方法	返回	何时使用
lazy_load()	Iterator[Document]	✅ 生产代码：逐个产出，省内存
load()	list[Document]	原型/Notebook；本质是 list(lazy_load())
load_and_split(splitter)	list[Document]	读完直接切
alazy_load()	AsyncIterator[Document]	并发抓取/读文件

两条接口约定：配置全走 __init__，lazy_load() 不带参数；load() 只用于原型。

### 边界和职责
1. 读进来、转成标准结构、附上来源信息
2. 产出的标准结构：Document
3. 接口：所有加载器都是 BaseLoader
三条硬性设计约定：
- 所有配置走 __init__，绝不通过 lazy_load() 传参
- load() 只是便捷方法，别在处理大文件时用
- Document 不可变，别在 loader 里偷偷改正文
### 文档加载工具现状
加载器的接口在 langchain-core，重型解析在 partner 包（Docling/Unstructured），薄胶水（txt/csv/json/目录）自定义；
langchain-community 已停止维护，报错无人修，包太重，新代码不要使用。

包	角色	加载器相关内容	现状
langchain-core	抽象与接口	BaseLoader、Document、Blob、BaseBlobParser、GenericLoader、FileSystemBlobLoader、PathParser	✅ 稳定，锚定它
Partner 包	重型解析	langchain-docling、langchain-unstructured、langchain-pymupdf-layout 等	✅ 由厂商/作者维护
langchain-classic	老代码避难所	legacy retrievers、indexing API 等	⚠️ 过渡用
langchain-community	旧集成收纳箱	TextLoader、CSVLoader、JSONLoader、DirectoryLoader、PyPDFLoader…	❌ 停止维护，只读不写


### 自定义一个 textLoader demo

```python
from typing import Iterator
from pathlib import Path
from langchain_core.document_loaders import BaseLoader
from langchain_core.documents import Document

class TxtLoader(BaseLoader):
    """一个文件 -> 一个 Document。所有配置走 __init__（v1 硬性要求）"""
 
    def __init__(self, file_path: str | Path, encoding: str = "utf-8") -> None:
        self.file_path = Path(file_path)
        self.encoding = encoding
 
    def lazy_load(self) -> Iterator[Document]:          # 生产代码用这个
        text = self.file_path.read_text(encoding=self.encoding)
        yield Document(
            page_content=text,
            metadata={"source": str(self.file_path)},
        )
 
    def load(self) -> list[Document]:                  # 原型用这个
        return list(self.lazy_load())


```

## 分割器
独立包 langchain-text-splitters

### 类总览
类别	类	切分依据	典型场景
字符（通用）	CharacterTextSplitter	单一分隔符	简单均质文本
	RecursiveCharacterTextSplitter ✅	分隔符列表递归	默认首选
按 token	TokenTextSplitter	tiktoken token 数	严格 token 预算
	RecursiveCharacterTextSplitter.from_tiktoken_encoder / from_tokenizer	字符递归但用 token 计数	想兼顾结构 + token 上限
	SentenceTransformersTokenTextSplitter	指定模型的 tokenizer	嵌入模型有特殊 tokenizer
结构化	MarkdownHeaderTextSplitter	# 标题层级	Markdown 文档
	HTMLHeaderTextSplitter / HTMLSectionSplitter	h1/h2… 标签	网页、HTML
	RecursiveJsonSplitter	JSON 结构	配置、嵌套数据
代码	RecursiveCharacterTextSplitter.from_language(Language.XXX)	该语言的类/函数边界	源码检索
语义	SemanticChunker（实验性，在 langchain_experimental）	句子嵌入距离找断点	高质量 RAG，成本高

### 共同的基类接口（TextSplitter）
所有切分器都继承 TextSplitter， 都有4 方法

方法	输入	输出	用途
split_text(text)	str	list[str]	只要文本片段
create_documents(texts, metadatas=None)	list[str] + 元数据	list[Document]	自己造 Document
split_documents(documents) ✅	Iterable[Document]	list[Document]	加载器 → 切分器的主路径，原 metadata 保留
transform_documents(documents)	Iterable[Document]	Sequence[Document]	实现 DocumentTransformer 协议，给通用管道用

#### 通用构造参数
参数	默认	含义
chunk_size	4000	单块最大长度（单位由 length_function 决定）
chunk_overlap	200	相邻块重叠长度，缓解边界信息丢失
length_function	len	怎么量长度，默认字符数
keep_separator	False	分隔符留在块里还是丢掉
add_start_index	False	在 metadata["start_index"] 记录块在原文的偏移
strip_whitespace	True	去掉块首尾空白

RecursiveCharacterTextSplitter 额外参数：
参数	默认	含义
separators	["\n\n", "\n", " ", ""]	切分优先级列表，先段落→行→词→字符
is_separator_regex	False	把 separators 当正则解释

它的三个类方法：
类方法	作用
from_language(Language, chunk_size=..., chunk_overlap=...)	用该语言预设分隔符（类、函数、import 块）
from_tiktoken_encoder(encoding_name=..., chunk_size=...)	用 tiktoken 计数，chunk_size 单位变 token
from_tokenizer(tokenizer, chunk_size=...)	用任意 HuggingFace tokenizer 计数

### 方法
####  通用：RecursiveCharacterTextSplitter（默认首选）
```python
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

sample = (
    "# 安装\n\n"
    "首先安装依赖。执行 pip install 即可，通常需要几分钟。\n\n"
    "## 配置环境\n\n"
    "安装完成后，需要设置环境变量 LANGCHAIN_API_KEY，"
    "否则运行时会报错。建议写在 .env 文件中，避免硬编码到源码里。\n\n"
    "## 验证\n\n"
    "运行 python -c 'import langchain_core; print(langchain_core.__version__)' 查看版本。"
)

# 为什么 sample 得到的是字符串
# Python 有一个隐式字符串拼接，相邻的字符串字面量会被自动合并成一个字符串。
# 长文本、Markdown、SQL、提示词模板时很常见，可以分多行写，源码可读性好；每行末尾不需要写 +；每段字符串可以单独加注释。

splitter = RecursiveCharacterTextSplitter(
    chunk_size=60,  # 中文演示用小值；生产常见 300–800
    chunk_overlap=10,  # 约chunk_size 的 10–20%
    separators=["\n\n", "\n", "。", "，", " ", ""],  # 中文友好：加句号、逗号
    add_start_index=True,
)


# 三种输出形态
print("split_text:", splitter.split_text(sample))  # → list[str]

create_doc = splitter.create_documents(
    [sample], [{"source": "readme.md"}]
)  # 手造 Document
print("\n create_doc:", create_doc)

docs = [Document(page_content=sample, metadata={"source": "readme.md"})]
chunks = splitter.split_documents(docs)  # ✅ 保留 metadata，并追加 start_index
print("\nchunks:", chunks)

```
 split_text(不同分割器自定义) , create_documents(TextSplitter基类) , split_documents(TextSplitter基类) 的本质:
 split_documents： 通过循环 documents，每个子documents 调用create_documents
 create_documents：循环 [sample]字符串列表，将每个字符串通过split_text切割成块，将每个字符块 拼metadata 信息后，返回Document对象
 split_text：按separator 顺序 递归切分，超出长度则按下一级符号再次切分，直到按字符数切分。然后合并过于小的块
 ```text
text, separators
      │
      ▼
  选分隔符 ──► separator / new_separators
      │
      ▼
  切成 splits
      │
      ▼
  ┌─── 遍历每个片段 s ───┐
  │                      │
  │  len(s) < chunk_size?│
  │   ├─ 是 → good_splits.append(s)
  │   └─ 否 → 冲缓冲区
  │            ├─ new_separators 空 → final.append(s)
  │            └─ 否则 → 递归切成更小块，并入 final
  └──────────────────────┘
      │
      ▼
  缓冲区剩余 → 合并 → final
      │
      ▼
   return final_chunks
 ```

#### CharacterTextSplitter 
暴力切割，只按唯一字符 separator 和 长度切割。相比RecursiveCharacterTextSplitter 切的更碎更生硬
```python
from langchain_text_splitters import CharacterTextSplitter
sample = (
    "# 安装\n\n"
    "首先安装依赖。执行 pip install 即可，通常需要几分钟。\n\n"
    "## 配置环境\n\n"
    "安装完成后，需要设置环境变量 LANGCHAIN_API_KEY，"
    "否则运行时会报错。建议写在 .env 文件中，避免硬编码到源码里。\n\n"
    "## 验证\n\n"
    "运行 python -c 'import langchain_core; print(langchain_core.__version__)' 查看版本。"
)

c = CharacterTextSplitter(chunk_size=60, chunk_overlap=10, separator="\n")   # 只认一个分隔符
print(c.split_text(sample))

```

## 两行自检
- ① 我说不出出处的知识点:无
- ② 学了但没落进任何行为的知识点:无