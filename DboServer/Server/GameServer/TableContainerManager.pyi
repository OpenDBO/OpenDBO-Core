# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TableContainerManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TableContainerManager.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_tablecontainer_MANAGER__  (preprocessor? i barely know her)
__SERVER_tablecontainer_MANAGER__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)


class CTableContainerManager(CNtlSingleton<CTableContainerManager>, CTableContainer):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def CreateTableContainer(self, LoadTableFormat, pszPath) -> "bool": ...


GetCTableContainerManager = lambda : CTableContainerManager.GetInstance()
g_pTableContainer = GetCTableContainerManager()

# #endif
