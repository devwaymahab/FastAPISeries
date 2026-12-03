from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)



@router.get("/")
def get_users():
    return {"users":["testuser1","testuser2"]}
