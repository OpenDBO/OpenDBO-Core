# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DTServer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DTServer.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

class CDTServer:
    # private:  (we are all consenting adults here)

    self.m_pInstace: "CDTServer" = None

    self.m_uiTargetSerialId: "RwUInt32" = None

    @dataclass  # was a struct
    class _SPacketData:
        self.nSize: "int" = None
        self.chData = [None] * 4096  # was char[4096]
    ListPacket = list
    self.m_listPacket: "ListPacket" = None

    # private:  (we are all consenting adults here)

    def PacketProcTargetSelect(self, pPacket) -> None: ...
    def PacketProcHTBReq(self, pPacket) -> None: ...

    def PacketProc(self, iDataLen, pPacket) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CDTServer": ...

    def Update(self, fElapsed) -> None: ...

    def PushPacket(self, iDataLen, pPacket) -> None: ...


def DTServerPacketProc(iDataLen, pData) -> "bool": ...
