from fastapi import FastAPI
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession

from models import User

DATABASE_URL = "postgresql+asyncpg://postgres:postgres@localhost:5432/app"

engine = create_async_engine(DATABASE_URL)

app = FastAPI()


@app.post("/users")
async def create_user(user: User):
    async with AsyncSession(engine) as session:
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user
