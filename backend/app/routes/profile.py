from fastapi import APIRouter, HTTPException
import pandas as pd
from pathlib import Path

from app.profiling.profiler import DataProfiler

router = APIRouter()


@router.get("/profile")
def profile():

    upload_dir = Path("app/uploads")

    csv_files = list(upload_dir.glob("*.csv"))

    if not csv_files:
        raise HTTPException(status_code=404, detail="No CSV uploaded.")

    latest_file = max(csv_files, key=lambda x: x.stat().st_mtime)

    df = pd.read_csv(latest_file)

    profiler = DataProfiler(df)

    return {
        "basic_info": profiler.basic_info(),

        "missing_values": profiler.missing_values(),

        "numeric_columns": profiler.numeric_columns(),

        "categorical_columns": profiler.categorical_columns(),

        "statistics": profiler.statistics(),

        "correlation": profiler.correlation(),

        "unique_values": profiler.unique_values(),

        "memory_usage": profiler.memory_usage(),

        "outliers": profiler.outliers()
    }