from decimal import Decimal

from app.db import SessionLocal
from app.model import Wallet
from sqlalchemy.orm import Session


def is_wallet_exists(db: Session, wallet_name: str) -> bool:
	return db.query(Wallet).filter(Wallet.wallet_name == wallet_name).first() is not None


def get_all_wallets(db: Session) -> list[Wallet]:
    return db.query(Wallet).all()


def add_income(db: Session, wallet_name: str, amount: Decimal) -> Wallet:
    wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name).first()

    if not wallet:
        raise ValueError("Wallet not found")

    wallet.amount += amount
    return wallet



def get_wallet_balance_by_name(db: Session, wallet_name: str) -> Wallet:
    wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name).first()

    if not wallet:
        raise ValueError("Wallet not found")

    return wallet


def add_expense(db: Session, wallet_name: str, amount: Decimal) -> Wallet:
    wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name).first()

    if not wallet:
        raise ValueError("Wallet not found")

    wallet.amount -= amount
    return wallet

def create_wallet(db: Session, wallet_name: str) -> Wallet:
    wallet = db.query(Wallet).filter(Wallet.wallet_name == wallet_name).first()
    
    if is_wallet_exists(db, wallet_name):
        raise ValueError("Wallet already exists")

    wallet = Wallet(wallet_name=wallet_name, amount=0.0)
    db.add(wallet)
    db.refresh(wallet)
    return wallet
