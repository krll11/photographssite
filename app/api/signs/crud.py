from sqlalchemy import select
from sqlalchemy.engine import Result
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.models import Signs
from .schemas import SignsCreate


async def get_signs(session: AsyncSession) -> list[Signs]:
    stmt = select(Signs).order_by(Signs.id)
    result: Result = await session.execute(stmt)
    products = result.scalars().all()
    return list(products)


async def get_sign(session: AsyncSession, sign_id: int) -> Signs | None:
    return await session.get(Signs, sign_id)


async def create_sign(session: AsyncSession, sign: SignsCreate) -> Signs:
    sign = Signs(**sign.model_dump())
    session.add(sign)
    await session.commit()
    await session.refresh(sign)
    return sign
