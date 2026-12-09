from decimal import Decimal
from fastapi import Depends, HTTPException
from app.model import User
from app.repository.wallets import WalletRepository
from app.schemas import CreateWalletRequest, WalletResponse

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
            "wallet": wallet.name,
            "balance": wallet.balance,
        }

    def create_wallet(self, user: User, data: CreateWalletRequest) -> WalletResponse:
        existing_wallet = self.repo.get_by_name(user.id, data.name)
        if existing_wallet:
            raise HTTPException(status_code=400, detail="Wallet already exists")

        new_wallet = self.repo.create(user.id, data.name, data.initial_balance, data.currency)
        self.repo.db.commit()

        return WalletResponse.model_validate(new_wallet)
