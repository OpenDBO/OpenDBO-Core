# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatBalloonManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ChatBalloonManager.h` (360 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: ChatBalloonManager.h
# Desc: ChatBalloon
#
# 2006.08.22 Peessi@hitel.net
# 2007.08.28 Peessi@hitel.net
#    - 오브젝트에 레이어가 서로 다른 복수개의 풍선도움말이 달릴 수 있다.
#	  - 타입에 따라 랜더되는 우선순위를 정하고 랜더 여부를 정할 수 있다.
#	  - 복수개의 풍선도움말의 위치지정이 매우 하드하게 코딩되어있다. -_-
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __CHAT_BALLOON_MANAGER_H__  (preprocessor? i barely know her)
__CHAT_BALLOON_MANAGER_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

BALLOON_CHAT_DISPTIME = 6.0
BALLOON_NPC_DISPTIME = 10.0

#//////////////////////////////////////////////////////////////////////////////
# Data

class CBalloonGui:
    # public:  (we are all consenting adults here)
    enum TYPE { FIRST_TYPE_LAYER = 0x1000,
    TYPE_SERVER = 0x1001,
    TYPE_QUEST = 0x1002,
    TYPE_NPC_MARK = 0x1004,
    TYPE_NPC = 0x1008,
    TYPE_DICE = 0x1010,
    TYPE_AVATAR_CHAT = 0x1020,
    TYPE_PLAYER_CHAT = 0x1040,
    SECOND_TYPE_LAYER = 0x2000,
    TYPE_PRIVATESHOP = 0x2001,
    TYPE_BATTLEGAUGE = 0x2002,
    ALL = 0xFFFF }

    class STATE(IntEnum):
        FADE_IN = auto()
        SHOW = auto()
        FADE_OUT = auto()
        HIDE = auto()

    enum PRIORITY { MORE_PRIORITY, EQUAL_PRIORITY, LESS_PRIORITY,  # 같은 레이어인 경우
    UPPER_LAYER, LOWER_LAYER }  # 다른 레이어인 경우

    def __init__(self, pOwnerObject, fLifeTime, posOffsetDelta, eType):
        super().__init__()  # was a C++ initializer list: m_fCurrentTime( 0.0f ), m_pOwnerSobObject( pOwnerObject ), m_hSerialID( pOwnerObject->GetSerialID() ), m_fLifeTime( fLifeTime ),
        def m_eType(self, TRUE):
            pass
        def __del__(self, arg1):
            pass

        def SetMessage(self, uiNumber) -> "VOID":
            pass
        def SetMessage(self, pMessage) -> "VOID":
            pass
        def SetMessage(self, pMessage, bTimeProc) -> "VOID":
            pass
        def SetMessage(self, wstrData) -> "VOID":
            pass
        def SetMessage(self, wstrData, bTimeProc, uiID) -> "VOID":
            pass
        def SetMessage(self, pMessage, bReady, bTimeProc) -> "VOID":
            pass
        def FadeoutMessage(self, arg1) -> "VOID":
            pass
        @abstractmethod
        def Update(self, fElapsedTime) -> "RwInt32": ...
    @abstractmethod
    def Paint(self, arg1) -> "VOID": ...

    def SetState(self, eState) -> "VOID": ...
    def SetVisible(self, bVisible) -> "VOID":
        m_bVisible = bVisible
    def SetOffsetDelta(self, posOffsetDelta) -> "VOID":
        m_posOffsetDelta = posOffsetDelta

    def GetOwnerObject(self, arg1) -> "CNtlSob":
        return m_pOwnerSobObject
    def GetType(self, arg1) -> "RwInt32":
        return m_eType
    def GetState(self, arg1) -> "RwInt32":
        return m_eState
    def GetVisible(self, arg1) -> "RwBool":
        return m_bVisible
    def GetOffset(self, arg1) -> "CPos":
        return m_posOffset
    def GetOffsetDelta(self, arg1) -> "CPos":
        return m_posOffsetDelta

    def PriorityCheck(self, eType) -> "RwInt32": ...  # return value : PRIORITY  객체가 매개변수의 타입에 비해 어떠한가.

    def Show3DName(self, bShow) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    self.m_fCurrentTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None
    self.m_pOwnerSobObject: "CNtlSob" = None
    self.m_hSerialID: "RwUInt32" = None

    self.m_bVisible: "RwBool" = None
    self.m_eType: "RwInt32" = None
    self.m_eState: "RwInt32" = None
    self.m_posOffsetDelta: "CPos" = None
    self.m_posOffset: "CPos" = None

class CChatBalloonGui(CBalloonGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pOwnerObject, posOffsetDelta, pMessage, eType, bPartyMsg=False): ...
    def __del__(self, arg1): ...

    def SetMessage(self, pMessage) -> "VOID": ...
    def FadeoutMessage(self, arg1) -> "VOID": ...
    def Update(self, fElapseTime) -> "RwInt32": ...
    def Paint(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def PositionUpdate(self, arg1) -> "RwBool": ...
    def FadeEffect(self, arg1) -> "VOID": ...

    self.m_pGuiBalloon: "gui.CBalloon" = None
    self.m_pName: "gui.CStaticBox" = None
    self.m_bIsPartyMessage: "RwBool" = None

class CNPCBalloonGui(CBalloonGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pOwnerObject, posOffsetDelta, pMessage, fLifeTime, eType, byBalloonType, bTimeProc): ...
    def __del__(self, arg1): ...

    def SetMessage(self, pMessage, bTimeProc) -> "VOID": ...
    def FadeoutMessage(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "RwBool": ...
    def Paint(self, arg1) -> "VOID": ...

    def GetText(self, arg1) -> "str": ...
    def GetBalloonType(self, arg1) -> "RwUInt8":
        return m_byBalloonType

    # protected:  (we are all consenting adults here)
    def PositionUpdate(self, arg1) -> "RwBool": ...
    def FadeEffect(self, arg1) -> "VOID": ...

    self.m_pFlash: "gui.CFlash" = None
    self.m_bTimeProc: "RwBool" = None
    self.m_byBalloonType: "RwUInt8" = None
    self.m_bStandardSize: "RwBool" = None

    self.m_wstrString: "str" = None  # 원본 메세지 저장.

class CPrivateShopBalloonGui(CBalloonGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pOwnerObject, posOffsetDelta, bReady, pMessage): ...
    def __del__(self, arg1): ...

    def SetMessage(self, pMessage, bReady) -> "VOID": ...
    def FadeoutMessage(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "RwBool": ...
    def Paint(self, arg1) -> "VOID": ...

    def GetSurface(self, bReady) -> "gui.CSurface": ...
    def SetTextBkColor(self, bReady) -> "VOID": ...
    def SetTextColor(self, bReady) -> "VOID": ...
    def SetBackground(self, bReady) -> "VOID": ...

    def OnMovePanel(self, param1, param2) -> "VOID": ...
    def OnPaintPanel(self) -> "VOID": ...

    def ResizeBackground(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def PositionUpdate(self, arg1) -> "RwBool": ...
    def FadeEffect(self, arg1) -> "VOID": ...

    self.m_wbBackground: "CWindowby3" = None

    self.m_slotMovePanel: "gui.CSlot" = None
    self.m_slotPaintPanel: "gui.CSlot" = None

    self.m_pPanel: "gui.CPanel" = None
    self.m_pText: "gui.CStaticBox" = None

class CQuestBalloonGui(CBalloonGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pOwnerObject, posOffsetDelta, wstrHtmlData, uiID, bTimeProc): ...
    def __del__(self, arg1): ...

    def SetMessage(self, wstrHtmlData, bTimeProc, uiID) -> "VOID": ...
    def FadeoutMessage(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "RwInt32": ...
    def Paint(self, arg1) -> "VOID": ...

    def GetTextID(self, arg1) -> "RwUInt32":
        return m_uiID

    # protected:  (we are all consenting adults here)
    def PositionUpdate(self, arg1) -> "RwBool": ...
    def FadeEffect(self, arg1) -> "VOID": ...

    self.m_pBalloon: "gui.CBalloon" = None
    self.m_pMark: "gui.CPanel" = None
    self.m_pName: "gui.CStaticBox" = None

    self.m_uiID: "RwUInt32" = None
    self.m_bTimeProc: "RwBool" = None

class CMarkBalloonGui(CBalloonGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pOwnerObject, posOffsetDelta, wstrHtmlData): ...
    def __del__(self, arg1): ...

    def SetMessage(self, strHtmlData) -> "VOID": ...
    def FadeoutMessage(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "RwInt32": ...
    def Paint(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def PositionUpdate(self, arg1) -> "RwBool": ...
    def FadeEffect(self, arg1) -> "VOID": ...

    self.m_pBalloon: "gui.CBalloon" = None
    self.m_pMark: "gui.CPanel" = None
    self.m_pName: "gui.CStaticBox" = None

class CDiceBalloonGui(CBalloonGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pOwnerObject, posOffsetDelta, uiNumber): ...
    def __del__(self, arg1): ...

    def SetMessage(self, uiNumber) -> "VOID": ...
    def FadeoutMessage(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "RwInt32": ...
    def Paint(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def PositionUpdate(self, arg1) -> "RwBool": ...
    def FadeEffect(self, arg1) -> "VOID": ...

    self.m_pPanel: "gui.CPanel" = None
    self.m_NumberGui: "CNumberGui" = None

class CBattleGaugeGui(CBalloonGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pOwnerObject, posOffsetDelta, pName, uiMaxLp, uiLp, bMyTeam): ...
    def __del__(self, arg1): ...

    def SetData(self, uiMaxLp, uiLp) -> "VOID": ...
    def FadeoutMessage(self, arg1) -> "VOID": ...
    def Update(self, fElapsedTime) -> "RwInt32": ...
    def Paint(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def PositionUpdate(self, arg1) -> "RwBool": ...
    def FadeEffect(self, arg1) -> "VOID": ...

    self.m_pBack: "gui.CPanel" = None
    self.m_pLPGauge: "gui.CProgressBar" = None
    self.m_pName: "gui.CStaticBox" = None

#//////////////////////////////////////////////////////////////////////////////
# Manager

BALLOON_MAX_PRESENT = 30

class CBalloonManager(CNtlPLGui, RWS.CEventHandler):
    # private:  (we are all consenting adults here)
    #! Constructor
    def __init__(self, pName): ...
    # public:  (we are all consenting adults here)
    #! Typedef
    MMAP_OBJ_BALLOON = std.multimap<CNtlSob,CBalloonGui>
    MMAP_OBJ_BALLOON_IT = std.multimap<CNtlSob,CBalloonGui>.iterator
    MMAP_OBJ_IT_PAIR = std.pair<MMAP_OBJ_BALLOON_IT,MMAP_OBJ_BALLOON_IT>
    MMAP_TYPE_BALLOON = std.multimap<RwInt32,CBalloonGui>
    MMAP_TYPE_BALLOON_IT = std.multimap<RwInt32,CBalloonGui>.iterator
    MMAP_TYPE_IT_PAIR = std.pair<MMAP_TYPE_BALLOON_IT,MMAP_TYPE_BALLOON_IT>

    @dataclass  # was a struct
    class _stDISPLAYBALLOON:
        self.pBalloon: "CBalloonGui" = None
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

    def GetInstance(self, arg1) -> "CBalloonManager": ...
    def GetTestText(self, arg1) -> "gui.CStaticBox": ...

    def Update(self, fElapsed) -> "VOID": ...

    def Compare(self, valLeft, valRight) -> "RwInt32": ...

    #! Operation
    def AddAvatarBalloon(self, pMessage, bPartyMsg=False) -> "VOID": ...
    def AddPlayerBalloon(self, pSobObject, pMessage, bPartyMsg=False) -> "VOID": ...
    def AddNPCBalloon(self, pSobObject, pMessage, fLifeTime, bServer=False, bTimeProc=True, byBalloonType=7) -> "VOID": ...
    def AddPrivateShopBalloon(self, pSobObject, pMessage, bReady) -> "VOID": ...
    def AddQuestBalloon(self, pSobObject, wstrHtmlData, uiID, bTimeProc=True) -> "VOID": ...
    def AddMarkBalloon(self, pSobObject, wstrHtmlData) -> "VOID": ...
    def AddDiceBalloon(self, pSobObject, uiNumber) -> "VOID": ...
    def AddBattleGauge(self, pSobObject, pName, uiMaxLp, uiLp, bMyTeam) -> "VOID": ...

    def FadeOutBalloon(self, pSobObject, eBalloonType) -> "VOID": ...

    def SetBattleGaugeData(self, pSobObject, uiMaxLp, uiLp) -> "VOID": ...
    def VisibleBalloon(self, pSobObject, bVisible, flagExceptType) -> "VOID": ...

    def HasNPCBalloon(self, pSobObject) -> "RwBool": ...
    def HasQuestBalloon(self, pSobObject) -> "RwBool": ...

    def SetVisibleBalloonType(self, eBalloonType) -> "VOID":
        m_uiVisibleBalloonType = eBalloonType

    def RemoveAllBalloonData(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def AlreadyExist(self, pSobObject) -> "CBalloonManager.MMAP_OBJ_BALLOON.size_type": ...

    def AddBalloonData(self, pGui) -> "VOID": ...
    def RemoveBalloonData(self, pGui, bDeleteFromTypeMap=True) -> "VOID": ...
    def RemoveBalloonData(self, pObj) -> "VOID": ...
    def RemoveBalloonDataFromRenderQueue(self, pBalloon) -> "VOID": ...

    def IsEnableToCreate(self, eBalloonType) -> "RwBool": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    #! CallBack
    def OnPaint(self, arg1) -> "VOID": ...

    self.m_slotPaint: "gui.CSlot" = None

    #! Variable
    self.m_mmapObjBalloon: "MMAP_OBJ_BALLOON" = None
    self.m_mmapTypeBalloon: "MMAP_TYPE_BALLOON" = None

    self.m_aDiaplsyBalloon = [None] * BALLOON_MAX_PRESENT  # was stDISPLAYBALLOON[BALLOON_MAX_PRESENT]
    self.m_nDisplayCount: "RwInt32" = None

    self.m_uiVisibleBalloonType: "RwUInt32" = None
    self.m_bAvatarDie: "RwBool" = None

    self.m_pTestText: "gui.CStaticBox" = None

    self.m_pInstance: "CBalloonManager" = None

def GetBalloonManager(arg0) -> "CBalloonManager":
    return CBalloonManager.GetInstance()
#//////////////////////////////////////////////////////////////////////////////

# #endif//__CHAT_BALLOON_MANAGER_H__
