from threading import Lock

from clickhouse_connect.driver.types import Matrix
from loguru import logger

from src.commons.enums import Table
from src.schemas import ParamsRequestAnalyze, RequestAnalyze
from src.services.db import click_house_client_factory


async def insert_(payload: RequestAnalyze) -> None:
    async with click_house_client_factory() as client:
        await client.insert(
            Table.REQUEST_ANALYZE.value,
            [payload.to_ch()],
        )
    logger.info(f"insert ended with {payload=}")


async def retrive(
    params: ParamsRequestAnalyze,
) -> Matrix:
    with Lock():
        # select = "SELECT * "
        select = "SELECT {columns} "
        from_ = "FROM request_analyze "
        where = "WHERE "
        add_and = True

        to_query = {
            "service_name": "service_name == '{v}'",
            "request_id": "request_id == '{v}'",
            "request_path": "request_path == '{v}'",
            "request_time": "request_time {c} {v}",
            "response_size": "response_size {c} {v}",
            "http_method": "http_method == '{v}'",
            "status_code": "status_code {c} {v}",
            "timestamp": "timestamp {c} '{v}'",
            "user_id": "user_id == '{v}'",
            "ip_address": "ip_address == '{v}'",
            "user_agent": "user_agent == '{v}'",
        }
        columns = set()
        params_dict = params.model_dump()
        for key, val in params_dict.items():
            if val is None:
                continue

            column = to_query.get(key, "")

            if not column:
                continue

            columns.add(key)
            if key in ["request_time", "response_size", "status_code", "timestamp"]:
                compare = params_dict.get(key + "_compare", "")
                if not compare:
                    columns.pop()
                    continue
                if not add_and:
                    where += " and "
                where += column.format(c=compare.value, v=val)
            elif key == "http_method":
                if not add_and:
                    where += " and "
                where += column.format(v=val.value)
            else:
                if not add_and:
                    where += " and "
                where += column.format(v=val)

            add_and = False
        select = select.format(columns=",".join(columns))

        query = select + from_ + where + ";"
        logger.info(query)

        async with click_house_client_factory() as client:
            result = await client.query(query)

        logger.info(result)

        return result.result_set
