# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSession.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSession.h` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlConnection import *  # noqa: F403 (it is fine)


# Session delete macro
RELEASE_SESSION = lambda p: if(p) { p.Release(); }


class CNtlSession(CNtlConnection):
    # friend class CNtlSessionListBase  (python has no friends)

    # public:  (we are all consenting adults here)

    def __init__(self, sessionType): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def OnConnect(self) -> "int": ...

    def OnAccept(self) -> "int": ...

    def OnClose(self) -> None:
        pass

    def SetDestroy(self) -> None:
        SetStatus(STATUS_DESTROY)

    def OnDispatch(self, pPacket) -> "int": ...

    # true for sessions with game clients: their packets can be shorter than the struct of the opcode,
    # so OnDispatch gets a copy padded with zeros instead of a view into the receive buffer
    def PadsReceivedPackets(self) -> "bool":
        return False

    # public:  (we are all consenting adults here)

    def ProcessPacket(self) -> "int": ...


    # public:  (we are all consenting adults here)

    def GetHandle(self) -> "HSESSION":
        return m_hSession

    def GetAcceptingHandle(self) -> "HSESSION":
        return m_hAcceptingSession

    def GetSessionType(self) -> "SESSIONTYPE":
        return m_sessionType

    def GetUniqueHandle(self) -> "UINT32":
        return m_uniqueHandle


    # public:  (we are all consenting adults here)

    def Acquire(self) -> None: ...

    def Release(self) -> None: ...


    # public:  (we are all consenting adults here)

    def IsInternalConnection(self, pIp) -> "bool": ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...

    def PacketLog(self) -> None:
        pass

    # private:  (we are all consenting adults here)

    self.operator = (CNtlSession&)


    # private:  (we are all consenting adults here)

    self.m_dwReferenceCount: "DWORD" = None

    self.m_hSession: "HSESSION" = None

    self.m_hAcceptingSession: "HSESSION" = None

    self.m_sessionType: "SESSIONTYPE" = None

    self.ALLOWED_DECRYPTION_FAILURE_COUNT = 1

    self.m_nDecryptionFailureCount: "int" = None

    self.m_uniqueHandle: "UINT32" = None
