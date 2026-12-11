# -*- coding: utf-8 -*-
"""
DboServer/Server/AuthServer/SubNeighborServerInfoManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/AuthServer/SubNeighborServerInfoManager.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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



GetServerInfoManager = lambda : CSubNeighborServerInfoManager.GetInstance()
g_pServerInfoManager = GetServerInfoManager()

# #endif
