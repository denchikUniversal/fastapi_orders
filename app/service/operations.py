from fastapi import HTTPException

from app.schemas import OperationRequest
from app.repository import wallets as wallets_repository


def add_income(operation: OperationRequest):
    if not wallets_repository.is_wallet_exists(operation.wallet_name):
        raise HTTPException(status_code=404, detail="Wallet not found")

    new_balance = wallets_repository.add_income(operation.wallet_name, operation.amount)
    return {
        "message": "Income added successfully", 
        "balance": new_balance
    }



def add_expense(operation: OperationRequest):
    if not wallets_repository.is_wallet_exists(operation.wallet_name):
        raise HTTPException(status_code=404, detail="Wallet not found")

    balance = wallets_repository.get_wallet_balance_by_name(operation.wallet_name)
    if balance < operation.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    new_balance = wallets_repository.add_expense(operation.wallet_name, operation.amount)
    return {
        "message": "Expense added successfully",
        "balance": new_balance
    }
