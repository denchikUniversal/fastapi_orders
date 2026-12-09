# from fastapi import HTTPException
# from app.model import User
# from app.repository import wallets as wallets_repo
# from app.schemas import CreateWalletRequest
# from sqlalchemy.orm import Session

# def get_wallet(db: Session, current_user: User, wallet_name: str | None = None):
#     if wallet_name is None:
#         wallets = wallets_repo.get_all_wallets(db, current_user.id)
#         return {
#             "total_balance": sum([w.balance for w in wallets])
#         }

#     if not wallets_repo.is_wallet_exists(db, wallet_name):
#         raise HTTPException(status_code=404, detail="Wallet not found")

#     balance = wallets_repo.get_wallet_balance_by_name(db, wallet_name)
#     return {
#         "wallet": wallet_name,
#         "balance": balance.amount
#     }


# def create_wallet(db: Session, current_user: User, wallet: CreateWalletRequest):
#     if wallets_repo.is_wallet_exists(db, wallet.name):
#         raise HTTPException(status_code=400, detail="Wallet already exists")

#     new_wallet = wallets_repo.create_wallet(wallet.name)
#     db.commit()
#     return {
#         "message": f"Wallet {wallet.name} created", 
#         "wallet": wallet.name, 
#         "balance": new_wallet
#     }

from decimal import Decimal
from fastapi import Depends, HTTPException
from app.model import User
from app.repository.wallets import WalletRepository
from app.schemas import CreateWalletRequest

class WalletService:
    def __init__(self, repo: WalletRepository = Depends()):
        self.repo = repo

    def get_balance(self, user: User, wallet_name: str | None = None):
        if wallet_name is None:
            wallets = self.repo.get_all(user.id)
            total = sum((w.amount for w in wallets), Decimal("0.0"))
            return {"total_balance": total}

        wallet = self.repo.get_by_name(user.id, wallet_name)
        if not wallet:
            raise HTTPException(status_code=404, detail="Wallet not found")

        return {
            "wallet": wallet.wallet_name,
            "balance": wallet.amount,
        }

    def create_wallet(self, user: User, data: CreateWalletRequest):
        existing_wallet = self.repo.get_by_name(user.id, data.name)
        if existing_wallet:
            raise HTTPException(status_code=400, detail="Wallet already exists")

        new_wallet = self.repo.create(user.id, data.name)
        self.repo.db.commit()

        return {
            "message": f"Wallet {new_wallet.wallet_name} created",
            "wallet": new_wallet.wallet_name,
            "balance": new_wallet.amount,
        }
