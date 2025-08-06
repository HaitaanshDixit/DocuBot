from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import UnstructuredWordDocumentLoader
from langchain_community.document_loaders import UnstructuredEmailLoader

def load_documents(file_paths):

    docs = []

    for path in file_paths:
        ext = Path(path).suffix.lower()
        if ext == '.pdf':
            loader = PyPDFLoader(path)
        elif ext == '.docx':
            loader = UnstructuredWordDocumentLoader(path)
        elif ext in ['.eml', '.msg']:
            loader = UnstructuredEmailLoader(path)
        else:
            print(f"Unsupported file type: {path}")
            continue
        docs.extend(loader.load())
    return docs