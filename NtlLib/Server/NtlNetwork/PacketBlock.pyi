# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/PacketBlock.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/PacketBlock.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from MemStream import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)


class CTmpAttachBuffer:
    # public:  (we are all consenting adults here)

    def __init__(self):
        memset(m_buffer, 0, len(m_buffer))

    # public:  (we are all consenting adults here)

    def GetBuffer(self) -> "BYTE":
        return m_buffer

    # private:  (we are all consenting adults here)

    self.m_buffer = [None] * 16380  # was BYTE[16380]


class CPacketBlock(CMemStream):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def CreateBlock(self, dwSize) -> None: ...

    def IsShared(self) -> "bool": ...

    def SetReference(self) -> None: ...

    def Release(self) -> "bool": ...

    def ReleaseRecyclic(self) -> "bool": ...


    # private:  (we are all consenting adults here)

    self.m_Access: "CNtlMutex" = None

    self.m_nRefCount: "long" = None

    self.m_pTmpBuffer: "CTmpAttachBuffer" = None
