# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SubNeighborServerInfoManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SubNeighborServerInfoManager.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_NEIGHBORSERVERINFOMANAGER_MANAGER__  (preprocessor? i barely know her)
__SERVER_NEIGHBORSERVERINFOMANAGER_MANAGER__ = True


from NtlSingleton import *  # noqa: F403 (it is fine)
from NeighborServerInfoManager import *  # noqa: F403 (it is fine)
from EventableObject import *  # noqa: F403 (it is fine)


class CSubNeighborServerInfoManager(CNeighborServerInfoManager, EventableObject, CNtlSingleton<CSubNeighborServerInfoManager>):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def SendMasterServerAlive(self) -> None: ...




GetServerInfoManager = lambda : CSubNeighborServerInfoManager.GetInstance()
g_pServerInfoManager = GetServerInfoManager()

# #endif
