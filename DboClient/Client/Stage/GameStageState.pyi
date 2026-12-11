# -*- coding: utf-8 -*-
"""
DboClient/Client/Stage/GameStageState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Stage/GameStageState.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
#
# File			: GameStageState.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2007. 09. 13
# Abstract		: Game stage state
#
# Desc         :
#

# #ifndef __GAME_STAGE_STATE_H__  (preprocessor? i barely know her)
__GAME_STAGE_STATE_H__ = True

# gui
from eventtimer import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)


class CGameStageState(RWS.CEventHandler):
    # private:  (we are all consenting adults here)

    class AnonymousEnum604(IntEnum):
        GSS_TIME_SERVER_CONNECT = 30000  # 3분.

    self.m_pGameState: "CGameStageState" = None
    self.m_eState: "EGameStageState" = None
    self.m_hTimer: "CTimerHandle" = None

    self.m_fNotifyTime: "RwReal" = None
    self.m_bNotifyShow: "RwBool" = None

    # typedef void (CGameStageState::*FuncUpdate)(RwReal fElapsed)
    self.m_fnUpdate = [None] * GAME_STATE_END  # was FuncUpdate[GAME_STATE_END]

    self.m_fNPCheckTime: "float" = None

    self.m_bNPCheck: "RwBool" = None

    # private:  (we are all consenting adults here)

    def CreateTimeOutTimer(self, eState) -> None: ...

    def CharServerConnectEnter(self) -> None: ...
    def CharServerLoginEnter(self) -> None: ...

    def EnterState(self, eState) -> None: ...
    def ExitState(self, eState) -> None: ...

    def UpdateServerConnect(self, fElapsed) -> None: ...


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CGameStageState": ...

    def Update(self, fElapsed) -> None: ...

    def ChangeState(self, eState) -> None: ...

    def GetCurrentState(self) -> "EGameStageState": ...

    def IsState(self, eState) -> "RwBool": ...

    def SetNPCheck(self, bCheck) -> None: ...

    def OnTimer(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

def GetGameStageState() -> "CGameStageState":
    return CGameStageState.GetInstance()



# #endif
