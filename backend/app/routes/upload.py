from fastapi import APIRouter, UploadFile, File, HTTPException
import pandas as pd
from app.utils.file_handler import save_uploaded_file
router = APIRouter()

@router.post("/upload")
async def upload_csv(file: UploadFile = File(...)):

    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Upload a CSV file only.")

    path = save_uploaded_file(file)
    df = pd.read_csv(path)
    return {
        "filename": file.filename,
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": list(df.columns)
    }