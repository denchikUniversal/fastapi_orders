# from decimal import Decimal

# from app.model import User, Wallet
# from sqlalchemy.orm import Session


# def is_wallet_exists(db: Session, user_id: int,  wallet_name: str) -> bool:
# 	return db.query(Wallet).filter(Wallet.wallet_name == wallet_name, Wallet.user_id == user_id).first() is not None


# def get_all_wallets(db: Session, user_id: int) -> list[Wallet]:
#     return db.query(Wallet).filter(User.id == user_id, Wallet.user_id == user_id).all()


# def add_income(db: Session, user_id: int, wallet_name: str, amount: Decimal) -> Wallet:
#     wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name, Wallet.user_id == user_id).first()

#     if not wallet:
#         raise ValueError("Wallet not found")

#     wallet.amount += amount
#     return wallet



# def get_wallet_balance_by_name(db: Session, user_id: int, wallet_name: str) -> Wallet:
#     wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name, Wallet.user_id == user_id).first()

#     if not wallet:
#         raise ValueError("Wallet not found")

#     return wallet


# def add_expense(db: Session, user_id: int, wallet_name: str, amount: Decimal) -> Wallet:
#     wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name, Wallet.user_id == user_id).first()

#     if not wallet:
#         raise ValueError("Wallet not found")

#     wallet.amount -= amount
#     return wallet

# def create_wallet(db: Session, user_id: int, wallet_name: str) -> Wallet:
#     wallet = Wallet(wallet_name=wallet_name, amount=0.0, user_id=user_id)
#     db.add(wallet)
#     db.refresh(wallet)
#     return wallet

from decimal import Decimal
from fastapi import Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.model import Wallet

class WalletRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def get_by_name(self, user_id: int, wallet_name: str) -> Wallet | None:
        return (
            self.db.query(Wallet)
            .filter(Wallet.wallet_name == wallet_name, Wallet.user_id == user_id)
            .first()
        )

    def get_all(self, user_id: int) -> list[Wallet]:
        return self.db.query(Wallet).filter(Wallet.user_id == user_id).all()

    def update_balance(self, wallet: Wallet, delta: Decimal) -> Wallet:
        wallet.amount += delta
        return wallet

    def create(self, user_id: int, wallet_name: str) -> Wallet:
        wallet = Wallet(wallet_name=wallet_name, amount=Decimal("0.0"), user_id=user_id)
        self.db.add(wallet)
        self.db.flush()  # Отправляем в БД до коммита, чтобы получить ID для refresh
        self.db.refresh(wallet)
        return wallet

