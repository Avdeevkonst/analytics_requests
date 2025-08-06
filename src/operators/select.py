from enum import Enum
from typing import Any, Callable, Iterable, ParamSpec, TypeVar, cast

from src.commons.enums import Compare, Sort

C_S = str
AS_ITRBL = Iterable[C_S]
TO_COMPARE = str | int | Enum
C = TypeVar("C")
T = TypeVar("T", bound="Select")
P = ParamSpec("P")


def builder(func: Callable[P, T]) -> Callable[P, T]:
    """
    Decorator for wrapper "builder" functions.  These are functions on the Select class or other classes used for
    building queries which mutate the query and return self.  To make the build functions immutable, this decorator is
    used which will deepcopy the current instance.  This decorator will return the return value of the inner function
    or the new copy of the instance.  The inner function does not need to return self.
    """
    import copy

    def _copy(self: T, *args: P.args, **kwargs: P.kwargs) -> T:
        self_copy = copy.copy(self) if getattr(self, "immutable", True) else self
        result = func(self_copy, *args, **kwargs)
        return result if result is not None else self_copy

    return cast(Callable[P, T], _copy)


class Column:
    def __init__(self, *columns: C_S) -> None:
        self._columns = columns

    @property
    def columns(self) -> AS_ITRBL:
        return self._columns


class Where:
    def __init__(self) -> None: ...

    def compare(self, op: Compare, column: str, value: TO_COMPARE) -> C_S:
        if isinstance(value, Enum):
            value = value.value
        if isinstance(value, str):
            value = f"'{value}'"
        return f"WHERE {column} {op.value} {value}"


class State:
    def __init__(self) -> None:
        self.select = None
        self.from_ = None
        self.where = None
        self.order = None
        self.offset = None
        self.limit = None

    def __setattr__(self, name: str, value: Any) -> None:
        setattr(self, name, value)

    def __getattribute__(self, name: str) -> Any:
        if hasattr(self, name):
            return getattr(self, name)
        return None


class Select:
    def __init__(self, columns: Column, table: C_S) -> None:  # make table as class to check exists column
        self.columns = columns
        self.table = table
        self._where: str | None = None
        self._or: str | None = None
        self._order_by: str | None = None
        self._limit: str | None = None
        self.states = [self.stmt_select, self.stmt_from]

    @property
    def stmt_select(self) -> C_S:
        return f"SELECT {','.join(self.columns.columns)}"

    @property
    def stmt_from(self) -> C_S:
        return f"FROM {self.table}"

    # @builder
    def where(self, op: Compare, column: str, value: TO_COMPARE) -> "Select":
        self._where = Where().compare(op=op, column=column, value=value)
        self.states.append(self._where)
        return self

    # @builder
    def or_(self) -> "Select":
        self._or = ""
        return self

    # @builder
    def order_by(self, columns: Column, order: Sort = Sort.ASC) -> "Select":
        self._order_by = f"ORDER BY {','.join(columns.columns)} {order.value}"
        self.states.append(self._order_by)
        return self

    # @builder
    def limit(self, limit: int, offset: int | None = None) -> "Select":
        self._limit = f"LIMIT {limit} "
        if offset is not None:
            offset_ = f"OFFSET {offset}"
            self._limit = self.__add_next_step(self._limit, offset_)
        self.states.append(self._limit)
        return self

    def make_query(self) -> C_S:
        query = ""
        for state in self.states:
            if state is not None:
                query += state + " "

        if query.endswith(" "):
            query = query.removesuffix(" ")
        return query + ";"

    def __add_next_step(self, cur: str, next: str) -> C_S:
        if cur.endswith(" "):
            cur += next
        else:
            cur += " ".join(next)
        return cur


columns = Column("asd", "asdasd")

table = "table"

selecttabe = (
    Select(columns=columns, table=table)
    .where(
        op=Compare.EQUAL,
        column="asdasd",
        value=1,
    )
    .order_by(columns=columns)
)
