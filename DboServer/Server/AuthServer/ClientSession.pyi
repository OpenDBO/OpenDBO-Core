# -*- coding: utf-8 -*-
"""
DboServer/Server/AuthServer/ClientSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/AuthServer/ClientSession.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSession import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

##include "NtlPacketEncoder_RandKeyNew.h"

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CAuthServer = object  # forward declaration (python: "what is a forward declaration")

class CClientSession(CNtlSession):
    # public:  (we are all consenting adults here)

    def __init__(self, bAliveCheck=True, bOpcodeCheck=False):
        super().__init__()  # was a C++ initializer list: CNtlSession( SESSION_CLIENT )

        if bAliveCheck:
            SetControlFlag( CONTROL_FLAG_CHECK_ALIVE )
        if bOpcodeCheck:
            SetControlFlag( CONTROL_FLAG_CHECK_OPCODE )

        #		SetControlFlag(CONTROL_FLAG_LIMITED_RECV_SIZE);

        #		SetPacketEncoder( &m_packetEncoder );


    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetMaxRecvPacketCount(self) -> "DWORD":
        return 10

    def GetMaxSendPacketCount(self) -> "DWORD":
        return 10

    def GetAliveCheckTime(self) -> "DWORD":  # 3 Minutes
        return 60000 * 3

    def OnAccept(self) -> "int": ...
    def OnClose(self) -> None: ...
    def OnDispatch(self, pPacket) -> "int": ...

    def PadsReceivedPackets(self) -> "bool":  # packets from the game client
        return True

    # public:  (we are all consenting adults here)

    def SendCharLogInReq(self, pPacket, app) -> None: ...
    def SendLoginDcReq(self, pPacket, app) -> None: ...

    # private:  (we are all consenting adults here)
    #	CNtlPacketEncoder_RandKeyNew	m_packetEncoder;

    self.AccountID: "ACCOUNTID" = None

    self.m_byLoginTrys: "BYTE" = None
