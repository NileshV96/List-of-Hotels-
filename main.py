# main.py

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
from agents import HotelAgent
from hotel_pdf_loader import load_pdfs
import shutil
import os

app = FastAPI(title="Hotel QA Agent")

agent = HotelAgent()
UPLOAD_FOLDER = "hotel_data"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# -------------------- Upload PDF --------------------
@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    # Re-load PDFs into structured data
    load_pdfs()
    return {"status": "success", "filename": file.filename}

# -------------------- Ask Hotel Query --------------------
@app.get("/ask")
async def ask_hotel_query(query: str = Form(...)):
    result = agent.handle_query(query)
    return JSONResponse(content=result)

# -------------------- View Memory --------------------
@app.get("/memory")
async def view_memory():
    return agent.memory.get_history()


# comment added into the main.py