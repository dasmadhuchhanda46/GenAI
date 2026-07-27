import os
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from ingest import extract_embed_ingest
from retrieve import retrieve_pages
from llm import generate_answer
from models import QuestionRequest


app = FastAPI()

UPLOAD_FOLDER = r"C:\Users\Madhuchchhanda Das\GenAI\uploads" 


os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():

    return {
        "message": "RAG API is running."
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = extract_embed_ingest(file_path)

    return {
        "message": "PDF uploaded and ingested successfully.",
        **result
    }

@app.post("/response")
async def response(data: QuestionRequest):

    pages = retrieve_pages(
        data.question,
        data.file_name
    )

    if len(pages) == 0:

        return {
            "status": "fail",
            "response": "File not found."
        }

    answer = generate_answer(
        data.question,
        pages
    )

    return {
        "status": "success",
        "response": answer
    }