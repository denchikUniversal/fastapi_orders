# from fastapi import APIRouter, Depends
# from app.db import get_db, get_current_user
# from app.model import User
# from app.schemas import OperationRequest
# from app.service import operations as operation_service
# from sqlalchemy.orm import Session

# router = APIRouter()

# @router.post("/operations/income")
# def add_income(
#     operation: OperationRequest, 
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)
#     ):
#    return operation_service.add_income(db, current_user, operation)


# @router.post("/operations/expense")
# def add_expense(
#     operation: OperationRequest, 
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)
#     ):
#     return operation_service.add_expense(db, current_user, operation)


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