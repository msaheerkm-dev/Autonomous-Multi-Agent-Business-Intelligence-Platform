from fastapi import APIRouter
from pydantic import BaseModel

from app.tasks.workflow_task import run_workflow_task
from app.core.celery_app import celery

router = APIRouter(
    prefix="/workflow",
    tags=["workflow"]
)


class InputData(BaseModel):
    company_description: str
    product_details: str
    target_audience: str
    goals: str
    constraints: str


@router.post("/start")
def start_workflow(data: InputData):

    task = run_workflow_task.delay(data.dict())

    return {
        "status": "started",
        "task_id": task.id
    }


@router.get("/status/{task_id}")
def get_status(task_id: str):

    res = celery.AsyncResult(task_id)
    state = res.state.lower()
    if state == "success":
        state = "completed"
    elif state == "failure":
        state = "failed"

    return {
        "task_id": task_id,
        "status": state,
        "result": res.result if state == "completed" else None
    }