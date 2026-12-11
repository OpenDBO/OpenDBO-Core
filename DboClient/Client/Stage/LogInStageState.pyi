# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/LogInStageState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Stage/LogInStageState.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
#
# File			: LogInStageState.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 12. 11
# Abstract		: Login stage state
#
# Desc         :
#

# #ifndef __LOGIN_STAGE_STATE_H__  (preprocessor? i barely know her)
__LOGIN_STAGE_STATE_H__ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# gui
from eventtimer import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)

class CLogInStageState(RWS.CEventHandler):
    # private:  (we are all consenting adults here)

    class AnonymousEnum120(IntEnum):
        LSS_TIME_SERVER_CONNECT = 30000  # 3분.
        LSS_TIMER_LOGIN_REQ = 180000  # 3분.

    @dataclass  # was a struct
    class sCHAR_SERVER_LOGIN:
        self.bDisconnectedAuthServer: "RwBool" = None
        self.bConnectedCharServer: "RwBool" = None
        self.bAskedLoginCharServer: "RwBool" = None

    self.m_pLoginState: "CLogInStageState" = None
    self.m_eState: "ELogInStageState" = None
    self.m_hTimer: "CTimerHandle" = None
    self.m_tCHAR_SERVER_LOGIN: "sCHAR_SERVER_LOGIN" = None

    self.m_fNotifyTime: "RwReal" = None
    self.m_bNotifyShow: "RwBool" = None

    # typedef void (CLogInStageState::*FuncUpdate)(RwReal fElapsed)
    self.m_fnUpdate = [None] * LOGIN_STATE_END  # was FuncUpdate[LOGIN_STATE_END]

    # private:  (we are all consenting adults here)

    def CreateTimeOutTimer(self, eState) -> None: ...

    def EnterState(self, eState) -> None: ...
    def ExitState(self, eState) -> None: ...

    def UpdateServerConnect(self, fElapsed) -> None: ...
    def UpdateLoginReq(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CLogInStageState": ...

    def Update(self, fElapsed) -> None: ...

    def ChangeState(self, eState) -> None: ...

    def GetCurrentState(self) -> "ELogInStageState": ...

    def IsState(self, eState) -> "RwBool": ...

    def OnTimer(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

def GetLogInStageState() -> "CLogInStageState":
    return CLogInStageState.GetInstance()

# #endif
