# -*- coding: utf-8 -*-
"""
DboClient/Client/Thread/Thread.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Thread/Thread.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: Thread.h
# Author		: Jeong Ho, Rho
# Copyright	: (주)NTL
# Date			: 2007. 1. 3
# Abstract		: Thread
#
# Desc         :
#


# #ifndef __THREAD_H__  (preprocessor? i barely know her)
__THREAD_H__ = True


from CriticalSection import *  # noqa: F403 (it is fine)


RESULT_THREAD_SUCCESS = (0)
RESULT_THREAD_ERROR = (1)
RESULT_THREAD_FORCE_EXIT = (2)

class CWorkTreadMgr:
    # public:  (we are all consenting adults here)
    mapdef_ThreadList = dict

    # protected:  (we are all consenting adults here)
    self.m_defTreadList: "mapdef_ThreadList" = None

    # public:  (we are all consenting adults here)
    def AddThread(self, hHandle) -> None: ...
    def RemoveTread(self, hHandle) -> None: ...
    def GetThreadCnt(self) -> "int": ...

g_clWorkThreadMgr: "CWorkTreadMgr" = None


class CThread:
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_hThread: "HANDLE" = None
    self.m_uiThreaID: "int" = None

    self.m_clCSExit: "CCriticalSection" = None
    self.m_bExit: "bool" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def SuspendThread(self) -> None: ...
    def ResumeThread(self) -> None: ...

    def ThreadCallBackFunc(self, pParam) -> "int": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def IsExit(self) -> "bool": ...
    def SetExit(self, bExit) -> None: ...

    def ThreaFuncCB(self, pParam) -> "int __stdcall": ...


# #endif
