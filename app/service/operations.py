from fastapi import HTTPException

from app.schemas import OperationRequest
from app.repository import wallets as wallets_repository
from app.db import SessionLocal
from sqlalchemy.orm import Session


def add_income(db: Session, operation: OperationRequest):
    if not wallets_repository.is_wallet_exists(db, operation.wallet_name):
        raise HTTPException(status_code=404, detail="Wallet not found")

    wallet = wallets_repository.add_income(db, operation.wallet_name, operation.amount)
    
    db.commit()
    return {
        "message": "Income added successfully", 
        "balance": wallet.amount
    }



def add_expense(db: Session, operation: OperationRequest):
    if not wallets_repository.is_wallet_exists(db, operation.wallet_name):
        raise HTTPException(status_code=404, detail="Wallet not found")

    wallet = wallets_repository.add_expense(db, operation.wallet_name, operation.amount)

    db.commit()
    return {
        "message": "Expense added successfully",
        "balance": wallet.amount
    }
