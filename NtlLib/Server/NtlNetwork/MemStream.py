# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/MemStream.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/MemStream.cpp` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MemStream import *  # noqa: F403 (it is fine)
from assert import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pMemBlock = None
    m_pMemBlockEnd = None
    m_pDataPosStart = None
    m_pDataPosEnd = None

def Attach(self, pBlock, nBlockSize) -> None:
    m_pMemBlock = pBlock
    m_pDataPosStart = pBlock
    m_pDataPosEnd = pBlock
    m_pMemBlockEnd = m_pMemBlock[nBlockSize]

def Detach(self) -> "BYTE":
    pMemBlock = m_pMemBlock

    m_pMemBlockEnd = None
    m_pMemBlock = None
    m_pDataPosEnd = None
    m_pDataPosStart = None

    return pMemBlock

def Reset(self) -> None:
    assert(m_pMemBlock != None)

    m_pDataPosStart = m_pMemBlock
    m_pDataPosEnd = m_pDataPosStart

def GetFilledPos(self) -> "BYTE":
    return m_pDataPosStart

def GetEndPos(self) -> "BYTE":
    return m_pDataPosEnd

def IsEmptyBlock(self) -> "bool":
    return m_pDataPosEnd == m_pDataPosStart
##include <iostream>
def Push(self, p, dwSize) -> "CMemStream":
    memcpy(m_pDataPosEnd, p, dwSize)

    m_pDataPosEnd += dwSize
    #	printf("CMemStream::Push: %I64u, %i %lu \n", sizeof(m_pDataPosEnd), m_pDataPosEnd, dwSize);
    return *self

def IsEnough(self, dwSize) -> "bool":
    return &m_pDataPosEnd[dwSize] <= m_pMemBlockEnd
