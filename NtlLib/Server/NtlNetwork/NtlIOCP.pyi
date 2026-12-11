# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlIOCP.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlIOCP.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	IOCP.h
#
#	Begin		:	2006-12-29
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlBase import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI

class eIOMODE(IntEnum):
    IOMODE_ACCEPT = 1
    IOMODE_CONNECT = auto()
    IOMODE_RECV = auto()
    IOMODE_SEND = auto()
    IOMODE_SEND_EX = auto()

    MAX_IOMODE = auto()


@dataclass  # was a struct
class sIOCONTEXT(OVERLAPPED):
    self.wsabuf: "WSABUF" = None
    self.iomode: "eIOMODE" = None
    self.param: "LPCVOID" = None  # session ptr

    def Clear(self) -> None:
        ZeroMemory( self, len(sIOCONTEXT) )
    def Reset(self) -> None:
        ZeroMemory( self, len(OVERLAPPED) )


CNtlNetwork = object  # forward declaration (python: "what is a forward declaration")
CNtlThread = object  # forward declaration (python: "what is a forward declaration")

class CNtlIocp:
    # friend class CIocpWorkerThread  (python has no friends)

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pNetwork, nCreateThreads, nConcurrentThreads) -> "int": ...

    def Destroy(self) -> None: ...


    # protected:  (we are all consenting adults here)

    def CreateIOCP(self, nConcurrentThreads) -> "int": ...

    def CreateThreads(self, nOpenThreads) -> "int": ...

    def CloseThreads(self) -> None: ...


    # public:  (we are all consenting adults here)

    def Associate(self, hSock, pCompletionKey) -> "int": ...

    def PostIOCPEvent(self, wParam, lParam) -> "int": ...


    # private:  (we are all consenting adults here)

    self.m_pNetworkRef: "CNtlNetwork" = None

    self.m_hIOCP: "HANDLE" = None

    self.m_nCreatedThreads: "int" = None

    list m_lstWorkers
