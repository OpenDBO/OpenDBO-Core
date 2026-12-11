# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/PatchServerManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/PatchServerManager.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PatchServerManager.h : main header file for the PROJECT_NAME application
#

# pragma once: Python only imports a module once, so this is now a feature


# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error "include 'stdafx.h' before including this file for PCH"
# #endif


from resource import *  # noqa: F403 (it is fine)
from EventSys import *  # noqa: F403 (it is fine)
from PSMngConfig import *  # noqa: F403 (it is fine)
from UpdateDataMng import *  # noqa: F403 (it is fine)



class CPatchServerManagerApp(CWinApp, CEventBase):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_nExitCode: "int" = None

    self.m_clEventSys: "CEventSys" = None

    self.m_clPSMngConfig: "CPSMngConfig" = None

    self.m_clUpdateDataMng: "CUpdateDataMng" = None


    # Constructions and Destruction
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Attributes
    # public:  (we are all consenting adults here)
    def GetEventSys(self) -> "CEventSys":
        return m_clEventSys
    def GetPSMngConfig(self) -> "CPSMngConfig":
        return m_clPSMngConfig

    def GetExitCode(self) -> "int":
        return m_nExitCode
    def SetExitCode(self, nExitCode) -> None:
        m_nExitCode = nExitCode


    # Overrides
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...
    def ExitInstance(self) -> "int": ...

    def MessageProc(self, eMsg, pData) -> None: ...

    # protected:  (we are all consenting adults here)
    def GetCalendar(self) -> "TCHAR": ...
    def SetWorkingDirectory(self) -> None: ...  #/< 현재 실행파일 경로를 작업 경로로 설정한다.

    def ConsoleHandlerRoutine(self, dwCtrlType) -> "BOOL WINAPI": ...


    # Implementation
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this


    theApp: "CPatchServerManagerApp" = None
