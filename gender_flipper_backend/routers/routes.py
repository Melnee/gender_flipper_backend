from fastapi import APIRouter

router = APIRouter(prefix="/scripts")

@router.get("/")

