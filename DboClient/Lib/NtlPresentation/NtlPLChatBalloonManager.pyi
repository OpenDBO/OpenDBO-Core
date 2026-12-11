# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLChatBalloonManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLChatBalloonManager.h` (161 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: NtlPLChatBalloonManager.h
# Desc: PL Layer ChatBalloonManager
#
# 2008.08.07 Peessi@hitel.net
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __NTL_PL_CHAT_BALLOON_MANAGER_H__  (preprocessor? i barely know her)
__NTL_PL_CHAT_BALLOON_MANAGER_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////
# Data

class CNtlPLBalloonGui:
    # public:  (we are all consenting adults here)
    enum TYPE { FIRST_TYPE_LAYER = 0x1000,
    TYPE_SERVER = 0x1001,
    TYPE_QUEST = 0x1002,
    TYPE_NPC_MARK = 0x1004,
    TYPE_NPC = 0x1008,
    TYPE_CHAT = 0x1010,
    SECOND_TYPE_LAYER = 0x2000,
    TYPE_PRIVATESHOP = 0x2001,
    TYPE_BATTLEGAUGE = 0x2002,
    TYPE_SPECTATOR = 0x2004,
    ALL = 0xFFFF }

    class STATE(IntEnum):
        FADE_IN = auto()
        SHOW = auto()
        FADE_OUT = auto()
        HIDE = auto()

    enum PRIORITY { MORE_PRIORITY, EQUAL_PRIORITY, LESS_PRIORITY,  # 같은 레이어인 경우
    UPPER_LAYER, LOWER_LAYER }  # 다른 레이어인 경우

    def __init__(self, fLifeTime, eType):
        super().__init__()  # was a C++ initializer list: m_fCurrentTime( 0.0f ), m_fLifeTime( fLifeTime ), m_eType( eType ), m_eState( FADE_IN )
        def __del__(self, arg1):
            pass

        def SetMessage(self, pMessage) -> "VOID":
            pass
        def FadeoutMessage(self, arg1) -> "VOID":
            pass
        @abstractmethod
        def GetPosition(self, arg1) -> "RwV3d": ...
    @abstractmethod
    def Update(self, fElapsedTime) -> "RwInt32": ...
    @abstractmethod
    def Paint(self, arg1) -> "VOID": ...

    def SetState(self, eState) -> "VOID": ...

    def GetType(self, arg1) -> "RwInt32":
        return m_eType
    def GetState(self, arg1) -> "RwInt32":
        return m_eState

    def PriorityCheck(self, eType) -> "RwInt32": ...  # return value : PRIORITY  객체가 매개변수의 타입에 비해 어떠한가.

    # protected:  (we are all consenting adults here)

    self.m_fCurrentTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None
    self.m_eType: "RwInt32" = None
    self.m_eState: "RwInt32" = None
    self.m_posOffset: "CPos" = None

class CSpectatorBalloonGui(CNtlPLBalloonGui):
    # public:  (we are all consenting adults here)
    def __init__(self, vPos, pMessage, fLifeTime, fFadeInTime, eType, byBalloonType): ...
    def __del__(self, arg1): ...

    def FadeoutMessage(self, arg1) -> "VOID": ...
    def GetPosition(self, arg1) -> "RwV3d":
        return &m_vPos
    def Update(self, fElapsedTime) -> "RwBool": ...
    def Paint(self, arg1) -> "VOID": ...

    def GetBalloonType(self, arg1) -> "RwUInt8":
        return m_byBalloonType

    # protected:  (we are all consenting adults here)
    def PositionUpdate(self, arg1) -> "RwBool": ...
    def FadeEffect(self, arg1) -> "VOID": ...

    self.m_pFlash: "gui.CFlash" = None
    self.m_vPos: "RwV3d" = None
    self.m_byBalloonType: "RwUInt8" = None
    self.m_bStandardSize: "RwBool" = None

    self.m_wstrString: "str" = None  # 원본 메세지 저장.
    self.m_fFadeInTime: "RwReal" = None

#//////////////////////////////////////////////////////////////////////////////
# Manager

BALLOON_MAX_PRESENT = 30

class CNtlPLBalloonManager(CNtlPLGui, RWS.CEventHandler):
    # private:  (we are all consenting adults here)
    #! Constructor
    def __init__(self, pName): ...
    # public:  (we are all consenting adults here)
    #! Typedef
    @dataclass  # was a struct
    class _stDISPLAYBALLOON:
        self.pBalloon: "CNtlPLBalloonGui" = None
        self.fDist: "RwReal" = None

    class RESULT(IntEnum):
        UR_SHOW = auto()
        UR_NOTSHOW = auto()
        UR_DELETE = auto()

    #! Destructor
    def __del__(self, arg1): ...

    #! Access
    def CreateInstance(self, arg1) -> "RwBool": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    def GetInstance(self, arg1) -> "CNtlPLBalloonManager": ...
    def GetTestText(self, arg1) -> "gui.CStaticBox": ...

    def Update(self, fElapsed) -> "VOID": ...

    def Compare(self, valLeft, valRight) -> "RwInt32": ...

    #! Operation
    def AddSpectatorBalloon(self, vPos, pMessage, fLifeTime, fFadeInTime, eType, byBalloonType) -> "VOID": ...
    def FadeoutAllBalloon(self, arg1) -> "VOID": ...
    def RemoveAllBalloon(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def AddBalloonData(self, pBalloon) -> "VOID": ...
    def RemoveBalloonData(self, pBalloon) -> "VOID": ...
    def RemoveAllBalloonData(self, arg1) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    #! CallBack
    def OnPaint(self, arg1) -> "VOID": ...

    self.m_slotPaint: "gui.CSlot" = None

    #! Variable
    list m_listBalloon

    self.m_aDiaplsyBalloon = [None] * BALLOON_MAX_PRESENT  # was stDISPLAYBALLOON[BALLOON_MAX_PRESENT]
    self.m_nDisplayCount: "RwInt32" = None

    self.m_uiVisibleBalloonType: "RwUInt32" = None

    self.m_pTestText: "gui.CStaticBox" = None
    self.m_pInstance: "CNtlPLBalloonManager" = None

def GetNtlPLBalloonManager(arg0) -> "CNtlPLBalloonManager":
    return CNtlPLBalloonManager.GetInstance()
#//////////////////////////////////////////////////////////////////////////////

# #endif//__NTL_PL_CHAT_BALLOON_MANAGER_H__
