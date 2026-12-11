# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/MasterServerSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/MasterServerSession.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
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
        super().__init__()  # was a C++ initializer list: CNtlSession(SESSION_SERVER_CON_GAME_TO_MASTER)

    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def OnConnect(self) -> "int": ...
    def OnClose(self) -> None: ...
    def OnDispatch(self, pPacket) -> "int": ...


    # public:  (we are all consenting adults here)

    def OnInvalid(self, pPacket) -> None: ...

    def RecvPingRes(self, pPacket) -> None: ...

    def RecvServerInfoAdd(self, pPacket) -> None: ...

    def RecvGameServerChannelInfo(self, pPacket) -> None: ...

    def RecvCharServerUpdate(self, pPacket) -> None: ...
    def RecvGameServerUpdate(self, pPacket) -> None: ...

    def RecvUserLogin(self, pPacket) -> None: ...
    def RecvUserMove(self, pPacket) -> None: ...
    def RecvPlayerSwitchChannel(self, pPacket) -> None: ...
    def RecvCharServerTeleportRes(self, pPacket) -> None: ...
