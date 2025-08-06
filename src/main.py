from contextlib import asynccontextmanager
from typing import Awaitable, Callable

from fastapi import APIRouter, FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.requests import Request
from loguru import logger

from src.commons.project_utils import time_counter
from src.operators.select import selecttabe
from src.router import router
from src.services.db import create_tables_if_not_exists


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan for the FastAPI application.
    """
    print(selecttabe.make_query())
    await create_tables_if_not_exists()
    yield


app = FastAPI(
    title="requests_analytics",
    version="0.1.0",
    lifespan=lifespan,
    description="",
)


# Setup API routes
v1_router = APIRouter(prefix="/api/v1")
v1_router.include_router(router)
app.include_router(v1_router)

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
@time_counter
async def add_process_time_header(request: Request, call_next: Callable[[Request], Awaitable[Response]]):
    """
    Middleware for logging request information.
    Logs the start time of the request and the time it took to process.
    """
    logger.info(f"Start processing request {request.url}")
    logger.info(f"Client ip_address:{request.headers.get('x-forwarded-for', None)}")
    response = await call_next(request)

    return response
