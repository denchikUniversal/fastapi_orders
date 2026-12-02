from pydantic import BaseModel, Field, field_validator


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
    
