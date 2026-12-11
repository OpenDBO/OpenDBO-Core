# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/CharSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/MasterServer/CharSession.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSession import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CMasterServer = object  # forward declaration (python: "what is a forward declaration")


class CCharServerPassiveSession(CNtlSession):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CNtlSession(SESSION_SERVER_CON_CHAR_TO_MASTER),
        def serverIndex(self, arg1):
            SetControlFlag( CONTROL_FLAG_CHECK_ALIVE )

    def __del__(self):
        pass


    # public:  (we are all consenting adults here)

    def GetAliveCheckTime(self) -> "DWORD":
        return 60000

    def OnAccept(self) -> "int": ...
    def OnClose(self) -> None: ...
    def OnDispatch(self, pPacket) -> "int": ...


    def Cm_NfyServerBegin(self, pPacket, app) -> None: ...
    def Cm_UserLogin(self, pPacket, app) -> None: ...
    def Cm_UserLeave(self, pPacket, app) -> None: ...
    def Cm_CharExit(self, pPacket, app) -> None: ...
    def Cm_UserMove(self, pPacket, app) -> None: ...


    # private:  (we are all consenting adults here)

    self.serverIndex: "SERVERINDEX" = None

    # public:  (we are all consenting adults here)

    def GetServerIndex(self) -> "SERVERINDEX":
        return serverIndex
