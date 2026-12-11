# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/MasterServerSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/CharServer/MasterServerSession.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSession import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")

class CMasterServerSession(CNtlSession):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CNtlSession(SESSION_SERVER_CON_AUTH_TO_MASTER)

    def __del__(self):
        pass

    # public:  (we are all consenting adults here)
    def OnConnect(self) -> "int": ...
    def OnClose(self) -> None: ...
    def OnDispatch(self, pPacket) -> "int": ...


    # public:  (we are all consenting adults here)

    def OnInvalid(self, pPacket) -> None: ...

    # RECEIVE FROM MASTER SERVER
    def RecvServerInfoAdd(self, pPacket) -> None: ...

    def RecvGameServarFarmInfo(self, pPacket) -> None: ...
    def RecvGameServerChannelInfo(self, pPacket) -> None: ...

    def RecvGameServerFarmInfoChangedNfy(self, pPacket) -> None: ...
    def RecvGameServerChannelUpdated(self, pPacket) -> None: ...

    def RecvUserLoginRes(self, pPacket) -> None: ...
    def RecvCharExit(self, pPacket) -> None: ...
    def RecvUserMove(self, pPacket) -> None: ...
