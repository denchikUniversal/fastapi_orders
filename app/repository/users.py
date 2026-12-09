# from sqlalchemy.orm import Session

# from app.model import User

# def get_user(db: Session, login: str) -> User | None:
#     return db.query(User).filter(User.login == login).scalar()


# def create_user(db: Session, login: str) -> User:
#     user = User(login=login)
#     db.add(user)
#     db.flush()

#     return user

from fastapi import Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.model import User


class UserRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def get_by_login(self, login: str) -> User | None:
        return self.db.query(User).filter(User.login == login).first()

    def create(self, login: str) -> User:
        user = User(login=login)
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)
        return user
