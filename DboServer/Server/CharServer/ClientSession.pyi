# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/ClientSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/CharServer/ClientSession.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSession import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)


CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CCharServer = object  # forward declaration (python: "what is a forward declaration")
CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CClientSession(CNtlSession):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CNtlSession( SESSION_CLIENT )
        SetControlFlag( CONTROL_FLAG_CHECK_ALIVE )

        SetControlFlag(CONTROL_FLAG_LIMITED_RECV_SIZE)

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetMaxRecvPacketCount(self) -> "DWORD":
        return 100

    def GetMaxSendPacketCount(self) -> "DWORD":
        return 100

    def OnAccept(self) -> "int": ...
    def OnClose(self) -> None: ...
    def OnDispatch(self, pPacket) -> "int": ...

    def PadsReceivedPackets(self) -> "bool":  # packets from the game client
        return True

    # Packet functions

    def OnInvalid(self, pPacket) -> None: ...

    def SendCharServerReq(self, pPacket) -> None: ...
    def SendCharLoadReq(self, pPacket) -> None: ...
    def SendCharCreateReq(self, pPacket) -> None: ...

    def SendCharDeleteReq(self, pPacket) -> None: ...
    def SendCancelCharDeleteReq(self, pPacket) -> None: ...

    def SendCharExitReq(self, pPacket) -> None: ...
    def SendCharWaitCheckReq(self, pPacket) -> None: ...
    def SendCharRenameReq(self, pPacket) -> None: ...
    def SendCharSelectReq(self, pPacket) -> None: ...
    def SendCancelWaitReq(self, pPacket) -> None: ...

    def LoadOneServerList(self, pPacket) -> None: ...
    def LoadServerChannelInfo(self) -> None: ...
    def LoadServerFarmInfo(self) -> None: ...
    def LoadAllServerFarmInfo(self) -> None: ...

    def SendServerListRes(self, pPacket) -> None: ...


    # public:  (we are all consenting adults here)

    def SetPlayer(self, pPlayer) -> None:
        m_pPlayer = pPlayer
    def GetPlayer(self) -> "CPlayer":
        return m_pPlayer

    # private:  (we are all consenting adults here)

    self.m_pPlayer: "CPlayer" = None

    self.eUserState: "eNTL_USER_CONNECTION_STATE" = None
