from http.client import HTTPException

from fastapi import FastAPI
from fastapi.responses import Response
from pydantic import BaseModel

app = FastAPI()


BALANCE = {}

class OperationRequest(BaseModel):
    wallet_name: str
    amount: float
    description: str | None = None
    

@app.get("/balance")
def get_balance(wallet_name: str | None = None):
    if wallet_name is None:
        return {"total_balance": sum(BALANCE.values())}
    
    if wallet_name not in BALANCE:
        raise HTTPException(status_code=404, detail="Wallet not found")
    
    return {"balance": BALANCE[wallet_name]}


@app.post("/wallets/{name}")
def create_wallet(name: str, initial_balance: float = 0):
    if name in BALANCE:
        raise HTTPException(status_code=400, detail="Wallet already exists")

    BALANCE[name] = initial_balance

    return {
        "message": f"Wallet {name} created", 
        "wallet": name, 
        "balance": BALANCE[name]
        }


@app.post("/operations/income")
def add_income(operation: OperationRequest):
    if operation.wallet_name not in BALANCE:
        raise HTTPException(status_code=404, detail="Wallet not found")

    if operation.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")

    BALANCE[operation.wallet_name] += operation.amount

    return {
        "message": f"Income added to wallet {operation.wallet_name}",
        "wallet": operation.wallet_name,
        "new_balance": BALANCE[operation.wallet_name]
    }


@app.post("/operations/expense")
def add_expense(operation: OperationRequest):
    if operation.wallet_name not in BALANCE:
        raise HTTPException(status_code=404, detail="Wallet not found")

    if operation.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")

    if BALANCE[operation.wallet_name] < operation.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds", available_balance=BALANCE[operation.wallet_name])
    
    BALANCE[operation.wallet_name] -= operation.amount

    return {
        "message": f"Expense added to wallet {operation.wallet_name}",
        "wallet": operation.wallet_name,
        "new_balance": BALANCE[operation.wallet_name]
    }
