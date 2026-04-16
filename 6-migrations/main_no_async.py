from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlmodel import Session, SQLModel, create_engine
from models import User

DATABASE_URL = "postgresql+psycopg2://postgres:postgres@localhost:5432/app"
engine = create_engine(DATABASE_URL)

@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/users")
async def create_user(user: User):
    with Session(engine) as session:
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

