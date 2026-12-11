# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/MemStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/MemStream.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


class CMemStream:

    # protected:  (we are all consenting adults here)

    self.m_pMemBlock: "BYTE" = None
    self.m_pMemBlockEnd: "BYTE" = None
    self.m_pDataPosStart: "BYTE" = None
    self.m_pDataPosEnd: "BYTE" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def Attach(self, pBlock, nBlockSize) -> None: ...

    def Detach(self) -> "BYTE": ...

    def Reset(self) -> None: ...

    def GetFilledPos(self) -> "BYTE": ...

    def GetEndPos(self) -> "BYTE": ...

    #GetFilledSize

    #GetEmptySize

    def IsEmptyBlock(self) -> "bool": ...

    #Push

    def Push(self, p, dwSize) -> "CMemStream": ...

    #Pop

    def IsEnough(self, dwSize) -> "bool": ...

    #Refine
