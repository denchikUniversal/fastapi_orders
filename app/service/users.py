# from fastapi import HTTPException
# from sqlalchemy.orm import Session
# from app.model import User
# from app.repository import users as users_repository
# from app.schemas import UserResponse




# def create_user(db: Session, login: str) -> UserResponse:
#     if users_repository.get_user(db, login):
#         raise HTTPException(status_code=400, detail="User already exists")

#     user = users_repository.create_user(db, login)
#     db.commit()

#     return UserResponse.model_validate(user)


from fastapi import Depends, HTTPException
from app.model import User
from app.repository.users import UserRepository


class UserService:
    def __init__(self, repo: UserRepository = Depends()):
        self.repo = repo

    def create_user(self, login: str) -> User:
        if self.repo.get_by_login(login):
            raise HTTPException(status_code=400, detail="User already exists")

        user = self.repo.create(login)
        self.repo.db.commit()
        return user
