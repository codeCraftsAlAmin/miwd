from fastapi import APIRouter

router = APIRouter(prefix="/api/auth/user", tags=["Auth"])


@router.post("/register/students")
async def register_user():
    return {"message": "this is register student router"}
