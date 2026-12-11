# -*- coding: utf-8 -*-
"""
NtlLib/Server/Database/MySQLDatabase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/Database/MySQLDatabase.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __MYSQLDATABASE_H  (preprocessor? i barely know her)
__MYSQLDATABASE_H = True

import mysql  # surely this is on PyPI
from Database import *  # noqa: F403 (it is fine)
from QueryResult import *  # noqa: F403 (it is fine)
import sstream  # surely this is on PyPI

@dataclass  # was a struct
class MySQLDatabaseConnection(DatabaseConnection):
    self.MySql: "MYSQL" = None


class MySQLDatabase(Database):
    # friend class QueryThread  (python has no friends)
    # friend class AsyncQuery  (python has no friends)
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Initialize(self, Hostname, port, Username, Password, DatabaseName, ConnectionCount) -> "str": ...

    def Shutdown(self) -> None: ...

    def EscapeString(self, Escape) -> "str": ...
    def EscapeLongString(self, str, len, out) -> None: ...
    def EscapeString(self, esc, con) -> "str": ...

    def SupportsReplaceInto(self) -> "bool":
        return True
    def SupportsTableLocking(self) -> "bool":
        return True

    def BeginTransaction(self, conn) -> None: ...
    def EndTransaction(self, conn) -> None: ...
    def RollbackTransaction(self, conn) -> None: ...


    # protected:  (we are all consenting adults here)

    def _HandleError(self, arg1, ErrorNumber) -> "bool": ...
    def _SendQuery(self, con, Sql, Self=False) -> "bool": ...

    def _Reconnect(self, conn) -> "bool": ...

    def _StoreQueryResult(self, con) -> "QueryResult": ...


class MySQLQueryResult(QueryResult):
    # public:  (we are all consenting adults here)
    def __init__(self, res, FieldCount, RowCount): ...
    def __del__(self): ...

    def NextRow(self) -> "bool": ...

    # protected:  (we are all consenting adults here)
    self.mResult: "MYSQL_RES" = None



# #endif
