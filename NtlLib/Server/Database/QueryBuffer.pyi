# -*- coding: utf-8 -*-
"""
NtlLib/Server/Database/QueryBuffer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/Database/QueryBuffer.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _QUERYBUFFER_H  (preprocessor? i barely know her)
_QUERYBUFFER_H = True

import vector  # surely this is on PyPI
import string  # surely this is on PyPI

class QueryBuffer:
    # public:  (we are all consenting adults here)
    list queries

    # friend class Database  (python has no friends)
    def AddQuery(self, format, *args) -> None: ...
    def AddQueryNA(self, str) -> None: ...
    def AddQueryStr(self, str) -> None: ...




# #endif
