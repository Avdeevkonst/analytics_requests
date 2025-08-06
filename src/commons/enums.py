import enum


class Table(enum.Enum):
    REQUEST_ANALYZE = "request_analyze"


class RQMethod(enum.Enum):
    GET = "GET"
    POST = "POST"
    PATCH = "PATCH"
    PUT = "PUT"
    DELETE = "DELETE"


class Compare(enum.Enum):
    EQUAL = "=="
    LESS_E = "<="
    GREATER_E = ">="
    LESS = "<"
    GREATER = ">"
    NOT_EQUAL = "!="


class Sort(enum.Enum):
    ASC = "ASC"
    DESC = "DESC"
