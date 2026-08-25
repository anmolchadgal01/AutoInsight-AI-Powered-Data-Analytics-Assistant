from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routes.upload import router as upload_router
from app.routes.profile import router as profile_router
from app.routes.ask import router as ask_router

app = FastAPI(
    title="AutoInsight",
    description="LLM-Augmented EDA Agent for Automated Business Reporting",
    version="1.0.0"
)

# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount(
    "/charts",
    StaticFiles(directory="charts"),
    name="charts"
)

app.include_router(upload_router)
app.include_router(profile_router)
app.include_router(ask_router)

@app.get("/")
def home():
    return {
        "status": "running",
        "project": "AutoInsight",
        "version": "1.0.0"
    }
# from fastapi import FastAPI
# from app.routes.upload import router as upload_router
# from app.routes.profile import router as profile_router
# from app.routes.ask import router as ask_router
# from fastapi.staticfiles import StaticFiles
# app = FastAPI(
#     title="AutoInsight",
#     description="LLM-Augmented EDA Agent for Automated Business Reporting",
#     version="1.0.0"
# )
# app.mount(
#     "/charts",
#     StaticFiles(directory="charts"),
#     name="charts"

# )
# app.include_router(upload_router)
# app.include_router(profile_router)
# app.include_router(ask_router)
# @app.get("/")
# def home():
#     return {
#         "status": "running",
#         "project": "AutoInsight",
#         "version": "1.0.0"
#     }

