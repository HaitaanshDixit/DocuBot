from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
from src.loader import load_document
from src.rag import load_vectorstore, save_vectorstore, get_answer
from pathlib import Path

app = FastAPI()

# Load vectorstore at startup (persistent FAISS)
vectorstore = load_vectorstore()

@app.post("/upload/")
async def upload(file: UploadFile = File(...), query: str = Form(...)):
    # Save file temporarily
    temp_path = Path(f"temp_files/{file.filename}")
    temp_path.parent.mkdir(exist_ok=True)
    with open(temp_path, "wb") as f:
        f.write(await file.read())

    # Load documents from file
    docs = load_document(temp_path)

    # Add to vectorstore
    vectorstore.add_documents(docs)
    save_vectorstore(vectorstore)

    # Get answer to user query
    result = get_answer(vectorstore, query)

    return JSONResponse({"answer": result})
