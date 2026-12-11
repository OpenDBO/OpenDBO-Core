# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBGui.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: TBGui.h
# Desc: Tenkaichi Budokai Gui Group
#       천하제일 무도회 관련 Gui. 시즌, 매치에 맞게 생성 삭제된다.
#
# 2007.08.23 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __TB_GUI_H__  (preprocessor? i barely know her)
__TB_GUI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)

CTBMinorMatchInfoGui = object  # forward declaration (python: "what is a forward declaration")
CTBMinorDirectionGui = object  # forward declaration (python: "what is a forward declaration")
CTBMajorMatchInfoGui = object  # forward declaration (python: "what is a forward declaration")
CTBMajorDirectionGui = object  # forward declaration (python: "what is a forward declaration")
CTBFinalMatchInfoGui = object  # forward declaration (python: "what is a forward declaration")
CTBFinalDirectionGui = object  # forward declaration (python: "what is a forward declaration")
CTBTournamentMatchInfoGui = object  # forward declaration (python: "what is a forward declaration")
CTBTournamentGui = object  # forward declaration (python: "what is a forward declaration")
CTBNewsGui = object  # forward declaration (python: "what is a forward declaration")
CTBRequestGui = object  # forward declaration (python: "what is a forward declaration")
CTBMinorMatchResultGui = object  # forward declaration (python: "what is a forward declaration")
CTBMatchResultGui = object  # forward declaration (python: "what is a forward declaration")
CTBAwardResultGui = object  # forward declaration (python: "what is a forward declaration")
CResultNarrationGui = object  # forward declaration (python: "what is a forward declaration")
CCounterGui = object  # forward declaration (python: "what is a forward declaration")
CTBMatchObserverVersusGui = object  # forward declaration (python: "what is a forward declaration")
CTBMatchIndiObRedGui = object  # forward declaration (python: "what is a forward declaration")
CTBMatchIndiObBlueGui = object  # forward declaration (python: "what is a forward declaration")
CTBMatchTeamObRedGui = object  # forward declaration (python: "what is a forward declaration")
CTBMatchTeamObBlueGui = object  # forward declaration (python: "what is a forward declaration")

TB_MATCH_RESULT_REMAIN_TIME = 10.99

class CTBGui(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Destructor
    def __del__(self, arg1):
        pass

    #! Operation
    def CreateInstance(self, arg1) -> "VOID": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    def Create(self, byMatchType) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...

    # 소식지 생성 및 삭제
    def CreateBudokaiNewsOnce(self) -> "VOID": ...  #/< 로딩 후 한번만 실행
    def CreateBudokaiNews(self) -> "VOID": ...
    def DestroyBudokaiNews(self) -> "VOID": ...

    #! Access
    def GetInstance(self, arg1) -> "CTBGui": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # 각 Match State의 Update 때 참가자와 관전자를 구분하여 처리한다.
    def HandleEventMinorMatchStateUpdateEntrance(self, msg) -> "VOID": ...
    def HandleEventMinorMatchStateUpdateObserver(self, msg) -> "VOID": ...
    def HandleEventMajorMatchStateUpdateEntrance(self, msg) -> "VOID": ...
    def HandleEventMajorMatchStateUpdateObserver(self, msg) -> "VOID": ...
    def HandleEventFinalMatchStateUpdateEntrance(self, msg) -> "VOID": ...
    def HandleEventFinalMatchStateUpdateObserver(self, msg) -> "VOID": ...

    # 객체가 중간에 생성 되었을 때 SetGauge를 해주기 위해
    def HandleEventSobCreate(self, msg) -> "VOID": ...

    #! Implements
    def SetPlayerState(self, hSerial) -> "VOID": ...
    def SetBattleGauge(self, arg1) -> "VOID": ...
    def UnsetBattleGauge(self, arg1) -> "VOID": ...
    def ProgressMessageNotify(self, byMsgId) -> "VOID": ...
    def DirectionMode(self, bDirection) -> "VOID": ...
    def SetCounterPosition(self, nScreenHeight) -> "VOID": ...
    def SetCounterTime(self, fTime) -> "VOID": ...
    def HideCounterTime(self, arg1) -> "VOID": ...

    #! Variable
    self.m_pMinorMatchInfoGui: "CTBMinorMatchInfoGui" = None
    self.m_pMinorDirectionGui: "CTBMinorDirectionGui" = None
    self.m_pMajorMatchInfoGui: "CTBMajorMatchInfoGui" = None
    self.m_pMajorDirectionGui: "CTBMajorDirectionGui" = None
    self.m_pFinalMatchInfoGui: "CTBFinalMatchInfoGui" = None
    self.m_pFinalDirectionGui: "CTBFinalDirectionGui" = None
    self.m_pTournamentGui: "CTBTournamentGui" = None
    self.m_pTournamentMatchInfoGui: "CTBTournamentMatchInfoGui" = None
    self.m_pMatchResultGui: "CTBMatchResultGui" = None
    self.m_pAwardResultGui: "CTBAwardResultGui" = None
    self.m_pMinorMatchResultGui: "CTBMinorMatchResultGui" = None
    self.m_pResultNarration: "CResultNarrationGui" = None
    self.m_pCounter: "CCounterGui" = None

    # 관전자 GUI
    self.m_pObserverVersusGui: "CTBMatchObserverVersusGui" = None
    self.m_pMatchIndiObRedGui: "CTBMatchIndiObRedGui" = None
    self.m_pMatchIndiObBlueGui: "CTBMatchIndiObBlueGui" = None
    self.m_pMatchTeamObRedGui: "CTBMatchTeamObRedGui" = None
    self.m_pMatchTeamObBlueGui: "CTBMatchTeamObBlueGui" = None

    # 천하제일 무도회 소식지
    self.m_pNewsGui: "CTBNewsGui" = None
    self.m_pRequestGui: "CTBRequestGui" = None

    self.m_bCreate: "RwBool" = None

    self.m_pInstance: "CTBGui" = None

    #! Prevented default constructor
    def __init__(self, arg1): ...

def GetTBGuiInstance(arg0) -> "CTBGui":
    return CTBGui.GetInstance()

# #endif//__TB_GUI_H__
