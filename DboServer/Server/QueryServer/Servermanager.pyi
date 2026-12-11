# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Servermanager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Servermanager.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacket import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)


CMasterServerSession = object  # forward declaration (python: "what is a forward declaration")

class CServerManager(CNtlSingleton<CServerManager>):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    dict mapGameServerChannelSession

    # public:  (we are all consenting adults here)

    def AddGameServer(self, byChannel, sessionId) -> None: ...
    def RemoveGameServer(self, byChannel) -> None: ...

    def GetGsSession(self, channelid) -> "HSESSION": ...

    def Broadcast(self, pPacket, exception=INVALID_SERVERCHANNELID) -> None: ...

    # public:  (we are all consenting adults here)

    self.m_pMasterServerSession: "CMasterServerSession" = None


GetServerManager = lambda : CServerManager.GetInstance()
g_SrvMgr = GetServerManager()
