# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/SubNeighborServerInfoManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/ChatServer/SubNeighborServerInfoManager.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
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

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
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

    # private:  (we are all consenting adults here)

    dict mapGameServerChannelSession

    # public:  (we are all consenting adults here)
    def AddGameServerChannel(self, channelid, sessionId) -> None: ...
    def GetGsSession(self, channelid) -> "HSESSION": ...

    def Broadcast(self, pPacket, exception=INVALID_SERVERCHANNELID) -> None: ...


GetServerInfoManager = lambda : CSubNeighborServerInfoManager.GetInstance()
g_pServerInfoManager = GetServerInfoManager()

# #endif
