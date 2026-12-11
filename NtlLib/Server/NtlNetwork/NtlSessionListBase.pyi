# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSessionListBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSessionListBase.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSessionListBase.h
#
#	Begin		:	25 OCT 17
#
#	Copyright	:	DBO GLOBAL
#
#	Author		:	Daneos
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlLinkArray import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)


CNtlNetwork = object  # forward declaration (python: "what is a forward declaration")
CNtlSession = object  # forward declaration (python: "what is a forward declaration")

class CNtlSessionListBase:
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # protected:  (we are all consenting adults here)

    LIST = CNtlLinkArray_Static<CNtlSession>
    LISTIT = LIST.POSITION

    self.m_sessionList: "LIST" = None

    self.m_mutex: "CNtlMutex" = None

    self.m_pNetworkRef: "CNtlNetwork" = None


    # public:  (we are all consenting adults here)

    def Create(self, pNetwork, nSessionSize, nExtraSize) -> "int": ...

    def Destroy(self) -> None: ...


    # public:  (we are all consenting adults here)

    def Find(self, pos) -> "CNtlSession": ...

    def _Add(self, pSession) -> "HSESSION": ...

    def _Remove(self, hSession) -> "HSESSION": ...
    def _Remove(self, pSession) -> "HSESSION": ...

    @abstractmethod
    def Add(self, pSession) -> "bool": ...

    @abstractmethod
    def Remove(self, pSession) -> "bool": ...

    @abstractmethod
    def ValidCheck(self, dwTickTime) -> None: ...

    #virtual void						RemoveInvalidAcceptSession();

    # public:  (we are all consenting adults here)

    def GetCurCount(self) -> "int": ...

    def GetMaxCount(self) -> "int": ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def PacketLog(self, pSession) -> None: ...

    def SetSessionHandle(self, pSession, hSession) -> None: ...

    def SetAcceptingSessionHandle(self, pSession, hSession) -> None: ...
