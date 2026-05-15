from fastapi import APIRouter
from app.services.workflow_manager import get_status

router = APIRouter(prefix="/status", tags=["status"])


@router.get("/{task_id}")
def workflow_status(task_id: str):

    return {
        "task_id": task_id,
        "status": get_status(task_id)
    }