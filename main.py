from fastapi import FastAPI
from app.api.v1.wallets import router as wallets_router
from app.api.v1.operations import router as operations_router
from app.api.v1.users import router as users_router
from app.db import Base, engine



app = FastAPI()

app.include_router(wallets_router, prefix="/api/v1")
app.include_router(operations_router, prefix="/api/v1")
app.include_router(users_router, prefix="/api/v1")

# Create the database tables if they don't exist
Base.metadata.create_all(bind=engine)
