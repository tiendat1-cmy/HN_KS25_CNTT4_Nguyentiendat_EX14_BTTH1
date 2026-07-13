from fastapi import FastAPI
from app.rounters import product
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(product.router)