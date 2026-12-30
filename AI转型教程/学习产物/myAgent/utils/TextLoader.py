from collections.abc import Iterator
from pathlib import Path

from langchain_core.document_loaders import BaseLoader
from langchain_core.documents import Document


class MyTextLoader(BaseLoader):
    """读取text、md文档,返回Document"""

    def __init__(self, file_path: str | Path, encoding: str = "utf-8") -> None:
        self.path = Path(file_path)
        self.encoding = encoding

    def lazy_load(self) -> Iterator[Document]:
        text = self.path.read_text(encoding=self.encoding)
        yield Document(
            page_content=text,
            metadata={
                "source": str(self.path),
                "file_name": self.path.stem,
                "file_type": self.path.suffix,
            },
        )

    def load(self) -> list[Document]:
        return list(self.lazy_load())
