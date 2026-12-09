from decimal import Decimal

from pydantic import BaseModel, Field, field_validator

from app.enum import CurrencyEnum

class OperationRequest(BaseModel):
    wallet_name: str = Field(..., description="Name of the wallet", max_length=127)
    amount: Decimal = Field(..., description="Amount of the operation", gt=0)
    description: str | None = Field(None, description="Description of the operation", max_length=255)

    @field_validator("amount")
    def amount_must_be_positive(cls, value) -> Decimal:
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
    initial_balance: Decimal = Field(..., description="Initial balance of the wallet", ge=0)
    currency: CurrencyEnum = CurrencyEnum.UAH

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


class UserRequest(BaseModel):
    login: str = Field(..., max_length=120)

class UserResponse(UserRequest):
    # model_config превращает SQLAlchemy model в Pydantic model
    model_config = {"from_attributes": True}
    id: int
    

class WalletResponse(BaseModel):
    model_config = {"from_attributes": True}
    
    id: int
    name: str
    balance: Decimal
    currency: CurrencyEnum