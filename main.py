from http.client import HTTPException

from fastapi import FastAPI
from fastapi.responses import Response
from pydantic import BaseModel, Field, field_validator

app = FastAPI()


BALANCE = {}

class OperationRequest(BaseModel):
    wallet_name: str = Field(..., description="Name of the wallet", max_length=127)
    amount: float = Field(..., description="Amount of the operation", gt=0)
    description: str | None = Field(None, description="Description of the operation", max_length=255)

    @field_validator("amount")
    def amount_must_be_positive(cls, value) -> float:
        if value <= 0:
            raise ValueError("Amount must be positive")
        return value

    @field_validator("wallet_name")
    def wallet_name_must_not_be_empty(cls, value) -> str:
        v = value.strip()
        if not v:
            raise ValueError("Wallet name must not be empty")
        return v


class CreateWalletRequest(BaseModel):
    name: str = Field(..., description="Name of the wallet", max_length=127)
    initial_balance: float = Field(..., description="Initial balance of the wallet", ge=0)

    @field_validator("name")
    def wallet_name_must_not_be_empty(cls, value) -> str:
        v = value.strip()
        if not v:
            raise ValueError("name must not be empty")
        return v

    @field_validator("initial_balance")
    def balance_not_negative(cls, value) -> float:
        if value < 0:
            raise ValueError("initial_balance must be a non-negative number")
        return value
    


@app.get("/balance")
def get_balance(wallet_name: str | None = None):
    if wallet_name is None:
        return {"total_balance": sum(BALANCE.values())}
    
    if wallet_name not in BALANCE:
        raise HTTPException(status_code=404, detail="Wallet not found")
    
    return {"balance": BALANCE[wallet_name]}


@app.post("/wallets")
def create_wallet(wallet: CreateWalletRequest):
    if wallet.name in BALANCE:
        raise HTTPException(status_code=400, detail="Wallet already exists")

    BALANCE[wallet.name] = wallet.initial_balance

    return {
        "message": f"Wallet {wallet.name} created", 
        "wallet": wallet.name, 
        "balance": BALANCE[wallet.name]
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

    if BALANCE[operation.wallet_name] < operation.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds", available_balance=BALANCE[operation.wallet_name])
    
    BALANCE[operation.wallet_name] -= operation.amount

    return {
        "message": f"Expense added to wallet {operation.wallet_name}",
        "wallet": operation.wallet_name,
        "new_balance": BALANCE[operation.wallet_name]
    }
