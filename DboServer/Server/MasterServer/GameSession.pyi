# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/GameSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/MasterServer/GameSession.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSession import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CMasterServer = object  # forward declaration (python: "what is a forward declaration")


class CGameServerPassiveSession(CNtlSession):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CNtlSession(SESSION_SERVER_CON_GAME_TO_MASTER),
        serverFarmID(INVALID_SERVERFARMID),
    def serverChannelID(self, arg1):
        SetControlFlag( CONTROL_FLAG_CHECK_ALIVE )

    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def GetAliveCheckTime(self) -> "DWORD":
        return 60000

    def OnAccept(self) -> "int": ...
    def OnClose(self) -> None: ...
    def OnDispatch(self, pPacket) -> "int": ...


    def Gm_NfyServerBegin(self, pPacket, app) -> None: ...
    def Gm_PlayerEnter(self, pPacket, app) -> None: ...
    def Gm_PlayerLeave(self, pPacket, app) -> None: ...
    def Gm_PlayerMove(self, pPacket, app) -> None: ...
    def Gm_PlayerSwitchChannel(self, pPacket, app) -> None: ...
    def RecvCharServerTeleportReq(self, pPacket, app) -> None: ...

    def Gm_RecvServerShutdownNfy(self, pPacket, app) -> None: ...

    def RecvDragonballScrambleSeasonStateNfy(self, pPacket, app) -> None: ...

    # private:  (we are all consenting adults here)

    self.serverFarmID: "SERVERFARMID" = None
    self.serverChannelID: "SERVERCHANNELID" = None

    # public:  (we are all consenting adults here)

    def GetFarmID(self) -> "SERVERFARMID":
        return serverFarmID
    def GetChannelID(self) -> "SERVERCHANNELID":
        return serverChannelID
