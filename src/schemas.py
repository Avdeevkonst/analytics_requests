import json
from datetime import datetime
from typing import Sequence
from uuid import UUID

from pydantic import BaseModel, Field

from src.commons.enums import Compare, RQMethod


class RequestAnalyze(BaseModel):
    service_name: str = Field(..., examples=["auth-service"])
    request_id: UUID
    request_path: str
    request_time: float  # в миллисекундах
    response_size: int | None = None
    query_params: dict[str, str] | None = None
    error_message: str | None = None
    http_method: RQMethod = Field(..., examples=["GET"])
    status_code: int = Field(..., examples=[200])
    timestamp: datetime = Field(default_factory=datetime.now)
    user_id: UUID | None = None  # если запрос анонимный
    ip_address: str | None = None
    user_agent: str | None = None

    def to_ch(
        self,  # format to clickhouse insert like list
    ) -> Sequence[str | UUID | float | int | datetime | None | dict[str, str]]:
        return [
            self.service_name,
            self.request_id,
            self.request_path,
            self.request_time,
            self.response_size,
            json.dumps(self.query_params),
            self.error_message,
            self.http_method.value,
            self.status_code,
            self.timestamp,
            self.user_id,
            self.ip_address,
            self.user_agent,
        ]


class Response(RequestAnalyze): ...


class ParamsRequestAnalyze(BaseModel):
    service_name: str | None = None
    request_id: UUID | None = None
    request_path: str | None = None
    request_time_compare: Compare | None = None
    request_time: float | None = None
    response_size_compare: Compare | None = None
    response_size: int | None = None
    http_method: RQMethod | None = None
    status_code_compare: Compare | None = None
    status_code: int | None = None
    timestamp_compare: Compare | None = None
    timestamp: datetime | None = None
    user_id: UUID | None = None
    ip_address: str | None = None
    user_agent: str | None = None


class ColumnRequestAnalyze(BaseModel):
    service_name: str | None = None
    request_id: UUID | None = None
    request_path: str | None = None
    request_time: float | None = None
    response_size: int | None = None
    http_method: RQMethod | None = None
    status_code: int | None = None
    timestamp: datetime | None = None
    user_id: UUID | None = None
    ip_address: str | None = None
    user_agent: str | None = None
