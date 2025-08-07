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


# For the web app version where files uploaded during real time
"""
def load_document(filename, content_bytes):
    if filename.endswith(".pdf"):
        # Save temporarily
        with open("temp.pdf", "wb") as f:
            f.write(content_bytes)
        # Use PyPDFLoader
        loader = PyPDFLoader("temp.pdf")
        docs = loader.load()
        return docs

    elif filename.endswith(".docx"):
        with open("temp.docx", "wb") as f:
            f.write(content_bytes)
        loader = UnstructuredWordDocumentLoader("temp.docx")
        docs = loader.load()
        return docs
    
    elif filename.endswith(".eml"):
        with open("temp.eml", "wb") as f:
            f.write(content_bytes)
        loader = UnstructuredEmailLoader("temp.eml")
        docs = loader.load()
        return docs
"""    