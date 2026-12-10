from fastapi import APIRouter, Depends
from app.dependency import get_current_user
from app.model import User
from app.schemas import OperationRequest
from app.service.operations import OperationService

router = APIRouter()

@router.post("/operations/income")
def add_income(
    operation: OperationRequest,
    current_user: User = Depends(get_current_user),
    service: OperationService = Depends(),
):
    return service.add_income(current_user, operation)

@router.post("/operations/expense")
def add_expense(
    operation: OperationRequest,
    current_user: User = Depends(get_current_user),
    service: OperationService = Depends(),
):
    return service.add_expense(current_user, operation)