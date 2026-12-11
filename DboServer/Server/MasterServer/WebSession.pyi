# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/WebSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/MasterServer/WebSession.h` (34 lines of C++)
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

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")


class CWebSession(CNtlSession):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CNtlSession(SESSION_SERVER_CON_WEB)
        SetControlFlag(CONTROL_FLAG_CHECK_ALIVE)

    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def GetMaxRecvPacketCount(self) -> "DWORD":
        return 10

    def GetMaxSendPacketCount(self) -> "DWORD":
        return 10

    def GetAliveCheckTime(self) -> "DWORD":
        return 5000

    def OnAccept(self) -> "int": ...
    def OnClose(self) -> None: ...
    def OnDispatch(self, pPacket) -> "int": ...
