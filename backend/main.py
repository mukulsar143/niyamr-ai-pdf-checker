from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pdf_utils import extract_pdf_text
from llm_checker import check_rule_with_llm
import asyncio

app = FastAPI(title="NIYAMR AI PDF Checker")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/check")
async def check_document(
    pdf: UploadFile = File(...),
    rule1: str = Form(...),
    rule2: str = Form(...),
    rule3: str = Form(...)
):
    if not pdf.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Uploaded file is not a PDF.")

    pdf_bytes = await pdf.read()
    text = extract_pdf_text(pdf_bytes)

    rules = [rule1.strip(), rule2.strip(), rule3.strip()]
    tasks = [check_rule_with_llm(text, r) for r in rules]

    # Run LLM checks concurrently
    results = await asyncio.gather(*tasks)

    return {"results": results}
