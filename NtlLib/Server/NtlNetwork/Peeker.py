# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/Peeker.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/Peeker.cpp` (136 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Peeker import *  # noqa: F403 (it is fine)
from PacketBlock import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pBlock = None
    m_pStart = None
    m_pEnd = None

def __init__(self, pBlock):
    m_pBlock = pBlock
    m_pStart = m_pBlock.GetFilledPos()
    m_pEnd = m_pStart

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetReference(self) -> None:
    m_pBlock.SetReference()

def IsEmpty(self) -> "bool":
    assert(m_pBlock != None)

    return m_pBlock.IsEmptyBlock()

def Release(self, rdwBytesRemoved) -> "bool":
    dwSending = (m_pEnd - m_pStart)

    if dwSending <= rdwBytesRemoved:
        rdwBytesRemoved -= dwSending
        m_pStart = m_pEnd

        if m_pBlock.GetEndPos() == m_pEnd:
            return Release()
    else:
        m_pStart += rdwBytesRemoved
        rdwBytesRemoved = 0

    return False

def Release(self) -> "bool":
    if m_pBlock.Release() == False:
        return False

    SAFE_DELETE(m_pBlock)

    return True

def ReleaseRecyclic(self, rdwBytesRemoved) -> "bool":
    dwSending = (m_pEnd - m_pStart)

    if dwSending <= rdwBytesRemoved:
        rdwBytesRemoved -= dwSending
        m_pStart = m_pEnd

        if m_pBlock.GetEndPos() == m_pEnd:
            return ReleaseRecyclic()
    else:
        m_pStart += rdwBytesRemoved
        rdwBytesRemoved = 0

    return False

def ReleaseRecyclic(self) -> "bool":
    if m_pBlock.ReleaseRecyclic():
        m_pStart = m_pBlock.GetFilledPos()
        m_pEnd = m_pStart

        return False

    return True

def GetPacketBlock(self, dwRequiredSize) -> "CPacketBlock":
    if m_pBlock:
        if m_pBlock.IsShared() == False:
            if m_pBlock.IsEnough(dwRequiredSize):
                return m_pBlock

    return None

def CreatePacketBlock(self, dwRequiredSize) -> "CPacketBlock":
    m_pBlock = CPacketBlock

    m_pBlock.CreateBlock(dwRequiredSize)

    m_pStart = m_pBlock.GetFilledPos()
    m_pEnd = m_pStart

    return m_pBlock
##include <iostream>
def ReadyForSending(self, wb) -> "bool":
    wb.buf = m_pStart
    m_pEnd = m_pBlock.GetEndPos()
    wb.len = (m_pEnd - m_pStart)
    #printf("m_pEnd %I64u, m_pStart %i64u, m_pEnd %i,  m_pStart %i\n", sizeof(m_pEnd), sizeof(m_pStart), m_pEnd, m_pStart);

    return wb.len != 0
