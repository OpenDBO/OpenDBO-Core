# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/CharServerSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/CharServerSession.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSession import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CQueryServer = object  # forward declaration (python: "what is a forward declaration")

class CCharServerSession(CNtlSession):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CNtlSession(SESSION_SERVER_CON_QUERY_CHAR)

    def __del__(self):
        pass

    # public:  (we are all consenting adults here)
    def OnAccept(self) -> "int": ...
    def OnClose(self) -> None: ...
    def OnDispatch(self, pPacket) -> "int": ...

    # public:  (we are all consenting adults here)

    def RecvCharacterInfoReq(self, pPacket, app) -> None: ...
    def RecvCreateCharReq(self, pPacket, app) -> None: ...
    def RecvCharacterDelReq(self, pPacket, app) -> None: ...
    def RecvCharacterLoadReq(self, pPacket, app) -> None: ...
