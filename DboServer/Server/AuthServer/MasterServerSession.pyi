# -*- coding: utf-8 -*-
"""
DboServer/Server/AuthServer/MasterServerSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/AuthServer/MasterServerSession.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSession import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CAuthServer = object  # forward declaration (python: "what is a forward declaration")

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


    # RECEIVE FROM MASTER SERVER
    def RecvServersInfoAdd(self, pPacket, app) -> None: ...
    def RecvPlayerOnlineCheck(self, pPacket, app) -> None: ...
    def RecvServerInfoChangedNfy(self, pPacket, app) -> None: ...

    # private:  (we are all consenting adults here)
