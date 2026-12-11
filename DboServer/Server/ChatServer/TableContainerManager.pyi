# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/TableContainerManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/TableContainerManager.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_tablecontainer_MANAGER__  (preprocessor? i barely know her)
__SERVER_tablecontainer_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)


class CTableContainerManager(CTableContainer, CNtlSingleton<CTableContainerManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def CreateTableContainer(self, LoadTableFormat, pszPath) -> "bool": ...
    def LoadLocalizedTable(self) -> "bool": ...




GetTableContainerManager = lambda : CTableContainerManager.GetInstance()
g_pTableContainer = GetTableContainerManager()

# #endif
