# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/Peeker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/Peeker.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CPacketBlock = object  # forward declaration (python: "what is a forward declaration")

class CPeeker:

    self.m_pBlock: "CPacketBlock" = None
    self.m_pStart: "BYTE" = None
    self.m_pEnd: "BYTE" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, pBlock): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def SetReference(self) -> None: ...

    def IsEmpty(self) -> "bool": ...

    def Release(self, rdwBytesRemoved) -> "bool": ...

    def Release(self) -> "bool": ...

    def ReleaseRecyclic(self, rdwBytesRemoved) -> "bool": ...

    def ReleaseRecyclic(self) -> "bool": ...

    def GetPacketBlock(self, dwRequiredSize) -> "CPacketBlock": ...

    def CreatePacketBlock(self, dwRequiredSize) -> "CPacketBlock": ...

    def ReadyForSending(self, wb) -> "bool": ...
