from typing import Annotated

from fastapi import APIRouter, Depends

import src.cruds as crud
from src.schemas import ParamsRequestAnalyze, RequestAnalyze

router = APIRouter(prefix="/t")


@router.post(
    "/insert",
    status_code=201,
)
async def insert(payload: RequestAnalyze):
    await crud.insert_(payload=payload)
    return {"msg": "uploaded successfully"}


@router.get(
    "/stat",
    status_code=200,
)
async def get_stat(
    params: Annotated[ParamsRequestAnalyze, Depends(ParamsRequestAnalyze)],
):
    return await crud.retrive(params=params)
