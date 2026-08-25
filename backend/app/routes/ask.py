# from pathlib import Path
# import pandas as pd
# from fastapi import APIRouter
# from pydantic import BaseModel
# from app.agent.eda_agent import EDAAgent

# router = APIRouter()
# class AskRequest(BaseModel):
#     question: str
# @router.post("/ask")
# def ask(request: AskRequest):

#     upload_dir = Path("app/uploads")

#     latest_file = max(
#         upload_dir.glob("*.csv"),
#         key=lambda x: x.stat().st_mtime
#     )

#     df = pd.read_csv(latest_file)

#     agent = EDAAgent()

#     return agent.ask(request.question, df)

from pathlib import Path

import pandas as pd

from fastapi import APIRouter
from pydantic import BaseModel

from app.agent.eda_agent import EDAAgent

router = APIRouter()


class AskRequest(BaseModel):
    question: str


@router.post("/ask")
def ask(request: AskRequest):

    question = request.question.strip()

    # ----------------------------------
    # Greeting handling
    # ----------------------------------

    greetings = [
        "hi",
        "hello",
        "hey",
        "hii",
        "good morning",
        "good evening",
        "bye"
    ]

    if question.lower() in greetings:
        return {
            "question": question,
            "generated_code": None,
            "type": "answer",
            "answer": "Hello! How can I help you analyze your dataset today?",
            "chart": None,
            "insight": None,
        }

    # ----------------------------------
    # Check upload folder
    # ----------------------------------

    upload_dir = Path("app/uploads")

    if not upload_dir.exists():
        return {
            "question": question,
            "generated_code": None,
            "type": "error",
            "answer": "Upload directory not found.",
            "chart": None,
            "insight": None,
        }

    csv_files = list(upload_dir.glob("*.csv"))

    if not csv_files:
        return {
            "question": question,
            "generated_code": None,
            "type": "error",
            "answer": "Please upload a dataset first.",
            "chart": None,
            "insight": None,
        }

    # ----------------------------------
    # Load latest uploaded CSV
    # ----------------------------------

    latest_file = max(
        csv_files,
        key=lambda x: x.stat().st_mtime
    )

    try:
        df = pd.read_csv(latest_file)

    except Exception as e:
        return {
            "question": question,
            "generated_code": None,
            "type": "error",
            "answer": f"Unable to read dataset: {str(e)}",
            "chart": None,
            "insight": None,
        }

    # ----------------------------------
    # Run EDA Agent
    # ----------------------------------

    agent = EDAAgent()

    return agent.ask(
        question,
        df
    )