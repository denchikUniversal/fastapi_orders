from fastapi import HTTPException
from app.repository import wallets as wallets_repo
from app.schemas import CreateWalletRequest
from app.db import SessionLocal
from sqlalchemy.orm import Session

def get_wallet(db: Session, wallet_name: str | None = None):
    if wallet_name is None:
        raise HTTPException(status_code=400, detail="Wallet name is required")

    if not wallets_repo.is_wallet_exists(db, wallet_name):
        raise HTTPException(status_code=404, detail="Wallet not found")

    balance = wallets_repo.get_wallet_balance_by_name(db, wallet_name)
    return {
        "wallet": wallet_name,
        "balance": balance.amount
    }


def create_wallet(db: Session, wallet: CreateWalletRequest):
    if wallets_repo.is_wallet_exists(db, wallet.name):
        raise HTTPException(status_code=400, detail="Wallet already exists")

    new_wallet = wallets_repo.create_wallet(wallet.name)
    db.commit()
    return {
        "message": f"Wallet {wallet.name} created", 
        "wallet": wallet.name, 
        "balance": new_wallet
    }