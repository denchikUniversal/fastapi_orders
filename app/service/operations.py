# from fastapi import HTTPException

# from app.model import User
# from app.schemas import OperationRequest
# from app.repository import wallets as wallets_repository
# from sqlalchemy.orm import Session


# def add_income(db: Session, current_user: User, operation: OperationRequest):
#     if not wallets_repository.is_wallet_exists(db, current_user.id, operation.wallet_name):
#         raise HTTPException(status_code=404, detail="Wallet not found")

#     wallet = wallets_repository.add_income(db, current_user.id, operation.wallet_name, operation.amount)

#     db.commit()
#     return {
#         "message": "Income added successfully", 
#         "balance": wallet.amount
#     }



# def add_expense(db: Session, current_user: User, operation: OperationRequest):
#     if not wallets_repository.is_wallet_exists(db, current_user.id, operation.wallet_name):
#         raise HTTPException(status_code=404, detail="Wallet not found")

#     wallet = wallets_repository.add_expense(db, current_user.id, operation.wallet_name, operation.amount)

#     db.commit()
#     return {
#         "message": "Expense added successfully",
#         "balance": wallet.amount
#     }

from fastapi import Depends, HTTPException
from app.model import User
from app.schemas import OperationRequest
from app.repository.wallets import WalletRepository

class OperationService:
    def __init__(self, repo: WalletRepository = Depends()):
        self.repo = repo

    def add_income(self, user: User, operation: OperationRequest):
        wallet = self.repo.get_by_name(user.id, operation.wallet_name)
        if not wallet:
            raise HTTPException(status_code=404, detail="Wallet not found")

        self.repo.update_balance(wallet, operation.amount)
        self.repo.db.commit()  # Или лучше вынести commit в саму зависимость get_db
        
        return {
            "message": "Income added successfully",
            "balance": wallet.balance,
        }

    def add_expense(self, user: User, operation: OperationRequest):
        wallet = self.repo.get_by_name(user.id, operation.wallet_name)
        if not wallet:
            raise HTTPException(status_code=404, detail="Wallet not found")

        if wallet.balance < operation.amount:
            raise HTTPException(status_code=400, detail="Insufficient funds")

        self.repo.update_balance(wallet, -operation.amount)
        self.repo.db.commit()

        return {
            "message": "Expense added successfully",
            "balance": wallet.balance,
        }

