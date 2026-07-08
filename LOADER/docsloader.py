from pathlib import Path
from typing import List

from langchain_core.documents import Document

from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    CSVLoader,
    TextLoader,
    UnstructuredExcelLoader,
)


class DocumentLoader:

    def __init__(self):
        self.loader_map = {
            ".pdf": PyPDFLoader,
            ".docx": Docx2txtLoader,
            ".txt": TextLoader,
            ".md": TextLoader,
            ".csv": CSVLoader,
            ".xlsx": UnstructuredExcelLoader,
            ".xls": UnstructuredExcelLoader,
        }

    def _load_file(self, file_path: Path) -> List[Document]:

        suffix = file_path.suffix.lower()

        if suffix not in self.loader_map:
            print(f"Skipping {file_path.name}")
            return []

        try:
            loader = self.loader_map[suffix](str(file_path))
            docs = loader.load()

            print(f"Loaded {file_path.name}")

            return docs

        except Exception as e:
            print(f"Error loading {file_path.name}: {e}")
            return []

    def load(self, path: str):

        path = Path(path)

        if not path.exists():
            raise FileNotFoundError(path)

        documents = []

        if path.is_file():
            documents.extend(self._load_file(path))

        else:
            for file in path.rglob("*"):
                if file.is_file():
                    documents.extend(self._load_file(file))

        return documents