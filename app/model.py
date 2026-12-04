from decimal import Decimal

from app.db import Base
from sqlalchemy.orm import Mapped, mapped_column


class Wallet(Base):
    __tablename__ = "wallets"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str]
    balance: Mapped[Decimal] = mapped_column(default=0.0)