# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/SubNeighborServerInfoManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/CharServer/SubNeighborServerInfoManager.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

    # private:  (we are all consenting adults here)

    self.m_pEventHolder: "EventableObjectHolder" = None

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    def StartEvents(self) -> None: ...
    def OnEvent_ServerAliveUpdate(self) -> None: ...

    # public:  (we are all consenting adults here)

    def LoadServerList(self, hSession) -> None: ...


GetServerInfoManager = lambda : CSubNeighborServerInfoManager.GetInstance()
g_pServerInfoManager = GetServerInfoManager()

# #endif
