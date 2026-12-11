# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/QueryServerSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/CharServer/QueryServerSession.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSession import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlPacketQC import *  # noqa: F403 (it is fine)


CNtlPacket = object  # forward declaration (python: "what is a forward declaration")

class CQueryServerSession(CNtlSession):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CNtlSession(SESSION_SERVER_CON_QUERY_CHAR)

    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def OnConnect(self) -> "int": ...
    def OnClose(self) -> None: ...
    def OnDispatch(self, pPacket) -> "int": ...

    # public:  (we are all consenting adults here)

    def OnInvalid(self, pPacket) -> None: ...

    def RecvCreateCharRes(self, pPacket) -> None: ...
    def RecvCharacterLoadRes(self, pPacket) -> None: ...
