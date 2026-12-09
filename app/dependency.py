
# from typing import Generator

# from fastapi import Depends, HTTPException, status
# from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

# from app.db import SessionLocal
# from sqlalchemy.orm import Session

# from app.model import User
# from app.repository import users as users_repository

# # Security Object
# security = HTTPBearer()


# def get_current_user(
#         credentials: HTTPAuthorizationCredentials = Depends(security),
#         db: Session = Depends(get_db)
#         ) -> User:
#     login = credentials.credentials

#     user = users_repository.get_user(db, login)

#     if not user:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized")

#     return user


# app/dependency.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.model import User
from app.repository.users import UserRepository

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    repo: UserRepository = Depends(),
) -> User:
    login = credentials.credentials
    user = repo.get_by_login(login)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized",  # исправлена опечатка Unathorized
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user
