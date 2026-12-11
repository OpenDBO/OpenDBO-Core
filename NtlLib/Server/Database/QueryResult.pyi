# -*- coding: utf-8 -*-
"""
NtlLib/Server/Database/QueryResult.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/Database/QueryResult.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _QUERYRESULT_H  (preprocessor? i barely know her)
_QUERYRESULT_H = True

from Field import *  # noqa: F403 (it is fine)

class QueryResult:
    # public:  (we are all consenting adults here)
    def __init__(self, fields, NULL):
        pass
    def __del__(self):
        pass

    @abstractmethod
    def NextRow(self) -> "bool": ...
    def Delete(self) -> None:
        del self

    def Fetch(self) -> "Field":
        return mCurrentRow
    def GetFieldCount(self) -> "UINT32":
        return mFieldCount
    def GetRowCount(self) -> "UINT32":
        return mRowCount
    def __operator__5b_5d__(self, i) -> "Field":
        return &mCurrentRow[i]

    # protected:  (we are all consenting adults here)
    self.mFieldCount: "UINT32" = None
    self.mRowCount: "UINT32" = None
    self.mCurrentRow: "Field" = None



# #endif
