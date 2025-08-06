from contextlib import asynccontextmanager
from typing import Any, AsyncGenerator

import clickhouse_connect
from clickhouse_connect.driver.asyncclient import AsyncClient
from loguru import logger

from src.config import settings


@asynccontextmanager
async def click_house_client_factory() -> AsyncGenerator[AsyncClient, Any]:
    try:
        client = await clickhouse_connect.get_async_client(
            host=settings.CH_HOST,
            port=settings.CH_PORT,
            username=settings.CH_USER,
            password=settings.CH_PASS,
        )
        yield client
    finally:
        await client.close()


async def create_tables_if_not_exists() -> None:
    async with click_house_client_factory() as client:
        create_table_query = """
            CREATE TABLE IF NOT EXISTS request_analyze (
            service_name String,
            request_id UUID,
            request_path String,
            request_time Float64,
            response_size Nullable(Int32),
            query_params Nullable(String),
            error_message Nullable(String),
            http_method String,
            status_code Int32,
            timestamp DateTime,
            user_id Nullable(UUID),
            ip_address Nullable(String),
            user_agent Nullable(String)
            )
            ENGINE = MergeTree()
            ORDER BY (timestamp, service_name, request_id)
            """
        await client.command(create_table_query)
        logger.info("tables create successfully")
