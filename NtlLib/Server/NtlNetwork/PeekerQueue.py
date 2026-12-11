# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/PeekerQueue.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/PeekerQueue.cpp` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PeekerQueue import *  # noqa: F403 (it is fine)
from assert import *  # noqa: F403 (it is fine)



def __init__(self, nBufferLimit):
    m_nBufferLimit = nBufferLimit

def __del__(self):
    Clear()

def Clear(self) -> None:
    peeker: "CPeeker" = None

    while self.size():
        peeker = self.front()
        peeker.Release()

        self.pop_front()

    self.clear()

def IsEmpty(self) -> "bool":
    if self.size() == 0:
        return True

    if self.size() == 1:
        return self.front().IsEmpty()

    return False

def SetBufferLimit(self, nLimit) -> None:
    m_nBufferLimit = nLimit

def Add(self, pBlock) -> None:
    CPeeker peeker(pBlock)

    self.push_back(peeker)

def Add(self, peek) -> None:
    if peek.IsEmpty() == False:
        for d in :deque<CPeeker>.iterator it = self.begin(); it != self.end(); it += 1:
            peeker = *it

            peek.push_back(peeker)

            peeker.SetReference()

def GetPacketBlock(self, dwRequiredSize) -> "CPacketBlock":
    peeker: "CPeeker" = None
    pBlock = None

    if self.size():
        peeker = self.back()
        pBlock = peeker.GetPacketBlock(dwRequiredSize)

    if pBlock == None:
        if m_nBufferLimit and self.size() > m_nBufferLimit:
            return None

        if dwRequiredSize < c_nDefaultLimit:
            dwRequiredSize = c_nDefaultLimit

        pBlock = peeker.CreatePacketBlock(dwRequiredSize)

        self.push_back(peeker)

    return pBlock

def RemoveMsg(self, dwBytesRemoved) -> None:
    while dwBytesRemoved > 0:
        assert(size() > 0)

        peeker = self.front()

        if self.size() == 1:
            if peeker.ReleaseRecyclic(dwBytesRemoved):
                self.pop_front()

            return

        if peeker.Release(dwBytesRemoved):
            self.pop_front()

def PeekBuf(self, pWsaBuf, nWsaBufCount, rnSendBufCount) -> "int":
    rnSendBufCount = 0

    if IsEmpty():
        return 1

    for d in :deque<CPeeker>.iterator it = self.begin(); it != self.end(); it += 1:
        peeker = *it

        if nWsaBufCount > rnSendBufCount:
            if peeker.ReadyForSending(pWsaBuf):
                rnSendBufCount += 1

    return rnSendBufCount
