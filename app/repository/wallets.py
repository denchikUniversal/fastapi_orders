from decimal import Decimal
from fastapi import Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.enum import CurrencyEnum
from app.model import Wallet

class WalletRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def get_by_name(self, user_id: int, wallet_name: str) -> Wallet | None:
        return (
            self.db.query(Wallet)
            .filter(Wallet.name == wallet_name, Wallet.user_id == user_id)
            .first()
        )

    def get_all(self, user_id: int) -> list[Wallet]:
        return self.db.query(Wallet).filter(Wallet.user_id == user_id).all()

    def update_balance(self, wallet: Wallet, delta: Decimal) -> Wallet:
        wallet.balance += delta
        return wallet

    def create(self, user_id: int, wallet_name: str, amount: Decimal, currency: CurrencyEnum) -> Wallet:
        wallet = Wallet(name=wallet_name, balance=Decimal(amount), user_id=user_id, currency=currency)
        self.db.add(wallet)
        self.db.flush()  # Отправляем в БД до коммита, чтобы получить ID для refresh
        self.db.refresh(wallet)
        return wallet

