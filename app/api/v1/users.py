from fastapi import APIRouter, Depends, status
from app.dependency import get_current_user
from app.model import User
from app.schemas import UserRequest, UserResponse
from app.service.users import UserService

router = APIRouter()


@router.post("/user", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    payload: UserRequest,
    service: UserService = Depends(),
):
    return service.create_user(payload.login)


@router.get("/user/me", response_model=UserResponse)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user
