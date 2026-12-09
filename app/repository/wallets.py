from decimal import Decimal

from app.model import User, Wallet
from sqlalchemy.orm import Session


def is_wallet_exists(db: Session, user_id: int,  wallet_name: str) -> bool:
	return db.query(Wallet).filter(Wallet.wallet_name == wallet_name, Wallet.user_id == user_id).first() is not None


def get_all_wallets(db: Session, user_id: int) -> list[Wallet]:
    return db.query(Wallet).filter(User.id == user_id, Wallet.user_id == user_id).all()


def add_income(db: Session, user_id: int, wallet_name: str, amount: Decimal) -> Wallet:
    wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name, Wallet.user_id == user_id).first()

    if not wallet:
        raise ValueError("Wallet not found")

    wallet.amount += amount
    return wallet



def get_wallet_balance_by_name(db: Session, user_id: int, wallet_name: str) -> Wallet:
    wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name, Wallet.user_id == user_id).first()

    if not wallet:
        raise ValueError("Wallet not found")

    return wallet


def add_expense(db: Session, user_id: int, wallet_name: str, amount: Decimal) -> Wallet:
    wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name, Wallet.user_id == user_id).first()

    if not wallet:
        raise ValueError("Wallet not found")

    wallet.amount -= amount
    return wallet

def create_wallet(db: Session, user_id: int, wallet_name: str) -> Wallet:
    wallet = Wallet(wallet_name=wallet_name, amount=0.0, user_id=user_id)
    db.add(wallet)
    db.refresh(wallet)
    return wallet
