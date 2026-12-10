from decimal import Decimal

from fastapi import Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.enum import CurrencyEnum
from app.model import Operation

class OperationsRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create_operation(
            self, 
            wallet_id: int, 
            type: str,
            amount: Decimal,
            currency: CurrencyEnum,
            category: str | None = None,
            subCategory: str | None = None
        ) -> Operation:
            operation = Operation(
                wallet_id=wallet_id,
                type=type,
                amount=amount,
                currency=currency,
                category=category,
                subCategory=subCategory
            )

            self.db.add(operation)
            self.db.flush()
