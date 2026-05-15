from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.workflow import router as workflow_router

app = FastAPI(title="Multi-Agent BI Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(workflow_router)


@app.get("/")
def root():
    return {"message": "AI Multi-Agent Platform Running"}