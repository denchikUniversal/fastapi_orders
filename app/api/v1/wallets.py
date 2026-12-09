# from fastapi import APIRouter, Depends

# from app.db import get_db, get_current_user
# from app.model import User
# from app.service import wallets as wallet_service
# from app.schemas import CreateWalletRequest
# from sqlalchemy.orm import Session

# router = APIRouter()

# @router.get("/balance")
# def get_balance(
#     wallet_name: str | None = None, 
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)
#     ):
#     return wallet_service.get_wallet(db, current_user, wallet_name)
    


# @router.post("/wallets")
# def create_wallet(
#     wallet: CreateWalletRequest, 
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)
#     ):
#     return wallet_service.create_wallet(db, current_user, wallet)
    


from fastapi import APIRouter, Depends
from app.dependency import get_current_user
from app.model import User
from app.schemas import CreateWalletRequest, WalletResponse
from app.service.wallets import WalletService

router = APIRouter()

@router.get("/balance")
def get_balance(
    wallet_name: str | None = None,
    current_user: User = Depends(get_current_user),
    service: WalletService = Depends(),
):
    return service.get_balance(current_user, wallet_name)

@router.post("/wallets", response_model=WalletResponse)
def create_wallet(
    wallet: CreateWalletRequest,
    current_user: User = Depends(get_current_user),
    service: WalletService = Depends(),
):
    return service.create_wallet(current_user, wallet)
