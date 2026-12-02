from fastapi import HTTPException
from app.repository import wallets as wallets_repo
from app.schemas import CreateWalletRequest


def get_wallet(wallet_name: str | None = None):
    if wallet_name:
        raise HTTPException(status_code=400, detail="Wallet name should not be provided for this endpoint")
    
    if not wallets_repo.is_wallet_exists(wallet_name):
        raise HTTPException(status_code=404, detail="Wallet not found")
    
    balance = wallets_repo.get_wallet_balance_by_name(wallet_name)

    return {
        "wallet": wallet_name, 
        "balance": balance
    }


def create_wallet(wallet: CreateWalletRequest):
    if wallets_repo.is_wallet_exists(wallet.name):
        raise HTTPException(status_code=400, detail="Wallet already exists")

    new_wallet = wallets_repo.create_wallet(wallet.name)

    return {
        "message": f"Wallet {wallet.name} created", 
        "wallet": wallet.name, 
        "balance": new_wallet
    }