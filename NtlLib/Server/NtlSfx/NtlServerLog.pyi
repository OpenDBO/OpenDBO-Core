# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSfx/NtlServerLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSfx/NtlServerLog.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlServerLog.h
#
#	Begin		:	2007-03-14
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlLog import *  # noqa: F403 (it is fine)

from NtlMemoryPool import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)

import deque  # surely this is on PyPI


#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class CNtlServerLogData:
    def DECLARE_DYNAMIC_MEMORYPOOL_THREADSAFE(self, arg1): ...

    class AnonymousEnum8422(IntEnum):
        SERVER_BUFSIZE_LOG = 2048

    # public:  (we are all consenting adults here)

    def __init__(self):
        # #ifdef _WIN64  (preprocessor? i barely know her)
        def sequence(self, xFFFFFFFFFFFFFFFF):
            # #else
            def sequence(self, xFFFFFFFF):
                pass  # TODO(snake): port the rest of this
                # #endif
            if True:  # scoped block (python does not have those, so here is an if)
                achLogText[0] = '\0'

    def __del__(self):
        pass


    # public:  (we are all consenting adults here)

    def GetBufSize(self) -> "int":
        return SERVER_BUFSIZE_LOG

    # public:  (we are all consenting adults here)

    self.dwSource: "DWORD" = None
    self.byChannel: "BYTE" = None
    self.wStrLen: "WORD" = None
    self.achLogText = [None] * SERVER_BUFSIZE_LOG + 1  # was CHAR[SERVER_BUFSIZE_LOG + 1]

    # #ifdef _WIN64
    self.sequence: "DWORD64" = None
    self.curSequence: "DWORD64" = None
    # #else
    self.sequence: "DWORD" = None
    self.curSequence: "DWORD" = None
    # #endif



#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class CNtlServerLog(CNtlLog):
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    # overrides

    def Log(self, byLogChannel, bDate, lpszFile, nLine, lpszFunc, lpszText, *args) -> None: ...


    # protected:  (we are all consenting adults here)

    def PushLog(self, pLogData) -> "bool": ...

    def PopLog(self) -> "CNtlServerLogData": ...

    def PeekLog(self) -> "CNtlServerLogData": ...


    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Destroy(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_mutex: "CNtlMutex" = None

    list m_logQueue
