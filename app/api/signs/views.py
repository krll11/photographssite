from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.models import db_helper
from . import crud
from .schemas import Signs, SignsCreate

router = APIRouter(tags=["Signs"])


@router.get("/", response_model=list[Signs])
async def get_signs(
    session: AsyncSession = Depends(db_helper.scoped_session_dependency),
):
    return await crud.get_signs(session=session)


@router.post("/", response_model=Signs)
async def create_signs(
    sign: SignsCreate,
    session: AsyncSession = Depends(db_helper.scoped_session_dependency),
):
    return await crud.create_sign(session=session, sign=sign)


@router.get("/{sign_id}", response_model=Signs)
async def get_sign(
    sign_id: int, session: AsyncSession = Depends(db_helper.scoped_session_dependency)
):
    product = await crud.get_sign(session=session, sign_id=sign_id)
    if product is not None:
        return product

    raise HTTPException(status_code=404, detail="Sign not found")
