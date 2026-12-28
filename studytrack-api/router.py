from fastapi import APIRouter

from endpoint import router as task_router


router = APIRouter()


router.include_router(task_router)
