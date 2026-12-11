# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/InputActionMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/InputActionMap.h` (528 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: InputAction.h
# Author		: HyungSuk, Jang
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 8. 26
# Abstract		: Input action
#
# Desc         :
#
# 1st Refactoring(2008. 1. 15 ~ 1. 20 ) :
# 占쌘료구占쏙옙占쏙옙 占신댐옙占쏙옙占쏙옙 占쏙옙占쏙옙 占싻몌옙( InputActionMap <-> ActionMap )
#

# #ifndef __INPUT_ACTION_MAP_H__  (preprocessor? i barely know her)
__INPUT_ACTION_MAP_H__ = True

from NtlCallbackWidget import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)

# ActionMap
from ActionMap import *  # noqa: F403 (it is fine)

# DashMap Struct
@dataclass  # was a struct
class _SInputDashMap:
    self.byDown: "RwUInt8" = None
    self.fTime: "RwReal" = None
    self.uiMoveFlags: "RwUInt32" = None
    self.bConsumed: "RwBool" = None  # fired on the key down (air forward), the next key up must not count

NTL_KEYBOARD_DBCLICK_TIME = 0.15

#
# \ingroup client
# ActionMap Manager
class CInputActionMap(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CInputActionMap": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...
    def HandleEventActionmapLoadInfo(self, msg) -> None: ...
    def HandleEventsActionMapUpdateRes(self, msg) -> None: ...
    def Reset(self) -> None: ...
    def ResetMoveFlags(self) -> None: ...

    def KeyDownHandler(self, pKeyData) -> "int": ...
    def KeyUpHandler(self, pKeyData) -> "int": ...

    def MouseDownHandler(self, pMouseData) -> "int": ...
    def MouseUpHandler(self, pMouseData) -> "int": ...

    def SetActive(self, bActive) -> None: ...

    # public:  (we are all consenting adults here)
    # CActionMap 占쏙옙占쏙옙占쏙옙占싱쏙옙
    def InitInputMode(self) -> None: ...  #/< 입력 모드 해제
    def GetInputMode(self) -> "RwUInt32": ...  #/< 占쏘떤 ACTION占쏙옙 INPUTMODE占쏙옙占쏙옙
    def SetInputMode(self, nAction) -> None: ...  #/< nAction에 입력 모드 지정

    def GetKeyName(self, nAction) -> "str": ...  #/< 占쌓쇽옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍댐옙 키占쏙옙 占싱몌옙
    def FindKey(self, nAction) -> "short": ...

    def InitDefaultActionMap(self) -> None: ...  #/< 占쏙옙占쏙옙트 占쌓션몌옙占쏙옙占쏙옙 占쏙옙占쏙옙

    def ApplyActionMap(self) -> "RwBool": ...  #/< 占쌓션몌옙占쏙옙 占쏙옙占쏙옙(占쏙옙占쏙옙占쏙옙 占쏙옙킷 占쏙옙占쏙옙)
    def CancleActionMap(self) -> None: ...  #/< 적용 취소

    # Ignore Key
    def RegisterIgnoreKey(self, byKey, nRefCount) -> "RwBool": ...
    def RemoveIgnoreKey(self, byKey) -> "RwBool": ...
    def IsIgnoreKey(self, byKey, bRef=False) -> "RwBool": ...
    def ClearIgnoreKey(self) -> None: ...

    # ActionMap Mode
    def GetActionMapMode(self) -> "RwUInt8": ...

    # protected:  (we are all consenting adults here)
    def GetKeyDownCount(self, uiFlags) -> "RwInt32": ...
    def ConvertServerFlags(self, uiFlags) -> "RwUInt32": ...

    def HitTestDownDbClickDashMap(self, sDashMap, bFireOnDown=False) -> None: ...
    def HitTestUpDbClickDashMap(self, sDashMap) -> None: ...
    def CallDashMove(self, uiServerDashMoveFlags) -> None: ...

    # 액션ID를 넘겨 처리하게 변경된 함수들
    def ActionDownMoveHandler(self, uiAction) -> None: ...  #/< �׼ǿ� ���� �̵� �׼� �ڵ鷯
    def ActionDownDashMoveHandler(self, uiAction) -> None: ...  #/< �׼ǿ� ���� �뽬 �׼� �ڵ鷯
    def ActionDownBehaviorHandler(self, uiAction) -> None: ...  #/< �׼ǿ� ���� �ൿ �׼� �ڵ鷯
    def ActionDownGuiHandler(self, uiAction) -> None: ...  #/< �׼ǿ� ���� GUI �׼� �ڵ鷯

    def ActionUpMoveHandler(self, uiAction) -> None: ...
    def ActionUpDashMoveHandler(self, uiAction) -> None: ...
    def ActionUpBehaviorHandler(self, uiAction) -> None: ...
    def ActionUpGuiHandler(self, uiAction) -> None: ...

    def RegisterFlagMap(self) -> None: ...
    def IsDownAction(self, uiAction) -> "RwBool": ...
    def SetFlagAction(self, uiAction, bDown) -> "RwBool": ...

    def KeyReference(self, byChar, bDown=True) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    self.m_pInstance: "CInputActionMap" = None

    self.m_hKeyDown: "INPUT_HANDLE" = None
    self.m_hKeyUp: "INPUT_HANDLE" = None
    self.m_hMouseDown: "INPUT_HANDLE" = None
    self.m_hMouseUp: "INPUT_HANDLE" = None

    self.m_pCallKeyboardMove: "CNtlCallbackParam1" = None  #/< 키占쏙옙占쏙옙 占싱듸옙
    self.m_pCallKeyboardDashMove: "CNtlCallbackParam1" = None  #/< Ű���� �뽬 �̵�
    self.m_pCallAvatarSelect: "CNtlCallbackParam0" = None  #/< 占싣뱄옙타 占쏙옙占쏙옙
    self.m_pCallJump: "CNtlCallbackParam1" = None  #/< 占쏙옙占쏙옙
    self.m_pCallAirUp: "CNtlCallbackParam1" = None  #/< tw: fly up while the key is held (1 down, 0 up)
    self.m_pCallAirDown: "CNtlCallbackParam1" = None  #/< tw: fly down while the key is held (1 down, 0 up)
    self.m_pCallCharging: "CNtlCallbackParam1" = None  #/< 占쏙옙 占쏙옙占쏙옙占쏙옙
    self.m_pCallBlocking: "CNtlCallbackParam1" = None  #/< 블록 모드
    self.m_pCallSitAndStand: "CNtlCallbackParam1" = None  #/< 占심억옙 占싹어서
    self.m_pCallAutoRun: "CNtlCallbackParam0" = None  #/< 占쌘듸옙 占쌨몌옙占쏙옙
    self.m_pCallSkillQuickSlotDown: "CNtlCallbackParam1" = None  #/< 占쏙옙占쏙옙占쏙옙 占쌕울옙
    self.m_pCallSkillQuickSlotUp: "CNtlCallbackParam1" = None  #/< 占쏙옙占쏙옙占쏙옙 占쏙옙
    self.m_pCallSkillQuickSlotExDown: "CNtlCallbackParam1" = None
    self.m_pCallSkillQuickSlotExUp: "CNtlCallbackParam1" = None
    self.m_pCallSkillQuickSlotEx2Down: "CNtlCallbackParam1" = None
    self.m_pCallSkillQuickSlotEx2Up: "CNtlCallbackParam1" = None
    self.m_pCallSkillQuickSlotChange: "CNtlCallbackParam1" = None  #/< 占쏙옙占쏙옙占쏙옙 PREV, NEXT
    self.m_pCallExit: "CNtlCallbackParam0" = None  #/< Exit
    self.m_pCallLooting: "CNtlCallbackParam0" = None  #/< 占쏙옙占쏙옙占쏙옙 占쌥깍옙
    self.m_pCallDialogAction: "CNtlCallbackParam1" = None  #/< Dialog占쏙옙 占쏙옙占쏙옙 占쌓쇽옙
    self.m_pCallTabKey: "CNtlCallbackParam0" = None  #/< 占쏙옙占쏙옙 占쌓쇽옙
    self.m_pCallAutoTarget: "CNtlCallbackParam0" = None  #/< 가까운 적 선택
    self.m_pCallAutoAttack: "CNtlCallbackParam0" = None  #/< 占쌘듸옙 占쏙옙占쏙옙
    self.m_pCallAutoFollow: "CNtlCallbackParam0" = None  #/< 占쌘듸옙 占쏙옙占쏢가깍옙
    self.m_pCallPartySelect: "CNtlCallbackParam1" = None  #/< 占쏙옙티占쏙옙 占쏙옙占쏙옙
    self.m_pCallPartyAutoSelect: "CNtlCallbackParam0" = None  #/< 占쏙옙티占쏙옙 占쌘듸옙 占쏙옙占쏙옙
    self.m_pCallScouterUse: "CNtlCallbackParam0" = None  #/< 스카우터 사용 (by agebreak)
    self.m_pCallTargetMarking: "CNtlCallbackParam1" = None  #/< 타占쏙옙 占쏙옙킹
    self.m_pCallTargetSelecting: "CNtlCallbackParam1" = None  #/< 타占쏙옙 占쏙옙占쏙옙占쏙옙
    self.m_pCallChatPageChange: "CNtlCallbackParam1" = None  #/< 채占쏙옙 占쏙옙占쏙옙占쏙옙 (0 UP 1 DOWN)


    self.m_uiKey1MoveValidFlags: "RwUInt32" = None
    self.m_uiKey2MoveValidFlags: "RwUInt32" = None
    self.m_uiMoveFlags: "RwUInt32" = None  #/< 클占쏙옙占싱억옙트占쏙옙占쏙옙 占쏙옙占실댐옙 Move Flags
    self.m_bRBtnDown: "RwBool" = None
    self.m_uiServerMoveFlags: "RwUInt32" = None  #/< 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Move Flags
    self.m_bActive: "RwBool" = None  #/< InputActionMap占쏙옙 占쌜듸옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
    self.m_bAcceptServer: "RwBool" = None  #/< 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙

    FLAGMAP = dict  #/< 상태를 회복시켜줘야 할 액션들
    self.m_mapFlag: "FLAGMAP" = None

    IGNOREMAP = dict  #/< 무시되는 키를 모아놓은 맵
    self.m_mapIgnore: "IGNOREMAP" = None

    SPECMAP = dict  #/< 특占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌔억옙占싹댐옙 占쌓쇽옙
    self.m_mapSpecialAction: "SPECMAP" = None

    UPDOWNREF = dict  #/< 키占쏙옙 占쏙옙/占쌕울옙 占실댐옙 횟占쏙옙占쏙옙 체크占싼댐옙.
    self.m_mapUpdownRef: "UPDOWNREF" = None

    self.m_sFrontDashMap: "SInputDashMap" = None
    self.m_sLeftDashMap: "SInputDashMap" = None
    self.m_sRightDashMap: "SInputDashMap" = None
    self.m_sBackDashMap: "SInputDashMap" = None

    # 占쌓션몌옙 클占쏙옙占쏙옙(ActionMap.h) by Kell
    self.m_ActionMapManager: "CActionMapManager" = None

    # public:  (we are all consenting adults here)

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkKeyboardMove(self, cbclass, uiMoveFalgs) -> None: ...
    def UnLinkKeyboardMove(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkKeyboardDashMove(self, cbclass, uiMoveFalgs) -> None: ...
    def UnLinkKeyboardDashMove(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkAvatarSelect(self, cbclass, void) -> None: ...
    def UnLinkAvatarSelect(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkJump(self, cbclass, uiMoveFalgs) -> None: ...
    def UnLinkJump(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkAirUp(self, cbclass, bKeyDown) -> None: ...
    def UnLinkAirUp(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkAirDown(self, cbclass, bKeyDown) -> None: ...
    def UnLinkAirDown(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkCharging(self, cbclass, uiCharging) -> None: ...
    def UnLinkCharging(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkBlocking(self, cbclass, uiBlocking) -> None: ...
    def UnLinkBlocking(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkSitAndStand(self, cbclass, bKeyDown) -> None: ...
    def UnLinkSitAndStand(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkAutoRun(self, cbclass, void) -> None: ...
    def UnLinkAutoRun(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkSkillQuickSlotDown(self, cbclass, uiQuickSlotIdx) -> None: ...
    def UnLinkSkillQuickSlotDown(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkSkillQuickSlotUp(self, cbclass, uiQuickSlotIdx) -> None: ...
    def UnLinkSkillQuickSlotUp(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkSkillQuickSlotExDown(self, cbclass, uiQuickSlotIdx) -> None: ...
    def UnLinkSkillQuickSlotExDown(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkSkillQuickSlotExUp(self, cbclass, uiQuickSlotIdx) -> None: ...
    def UnLinkSkillQuickSlotExUp(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkSkillQuickSlotEx2Down(self, cbclass, uiQuickSlotIdx) -> None: ...
    def UnLinkSkillQuickSlotEx2Down(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkSkillQuickSlotEx2Up(self, cbclass, uiQuickSlotIdx) -> None: ...
    def UnLinkSkillQuickSlotEx2Up(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkSkillQuickSlotChange(self, cbclass, uiQuickSlotChange) -> None: ...
    def UnLinkSkillQuickSlotChange(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkGameExit(self, cbclass, void) -> None: ...
    def UnLinkGameExit(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkLooting(self, cbclass, void) -> None: ...
    def UnLinkLooting(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkDialogHotKey(self, cbclass, uiKey) -> None: ...
    def UnLinkDialogHotKey(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkTabKey(self, cbclass, void) -> None: ...
    def UnLinkTabKey(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkAutoTarget(self, cbclass, void) -> None: ...
    def UnLinkAutoTarget(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkAutoAttack(self, cbclass, void) -> None: ...
    def UnLinkAutoAttack(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkAutoFollow(self, cbclass, void) -> None: ...
    def UnLinkAutoFollow(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkPartySelect(self, cbclass, uiIdx) -> None: ...
    def UnLinkPartySelect(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkPartyAutoSelect(self, cbclass, void) -> None: ...
    def UnLinkPartyAutoSelect(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkScouterUse(self, cbclass, void) -> None: ...
    def UnLinkScouterUse(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkActionMapUpdate(self, cbclass, iChange) -> None: ...
    def UnLinkActionMapUpdate(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkTargetMarking(self, cbclass, uiIdx) -> None: ...
    def UnLinkTargetMarking(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkTargetSelecting(self, cbclass, uiIdx) -> None: ...
    def UnLinkTargetSelecting(self) -> None: ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkChatPageChange(self, cbclass, uiOption) -> None: ...
    def UnLinkChatPageChane(self) -> None: ...

def GetInputActionMap() -> "CInputActionMap":
    return CInputActionMap.GetInstance()


# template <class Callbackclass>  (duck typing has entered the chat)
def LinkKeyboardMove(self, cbclass, uintptr_t) -> None:
    NTL_PRE(m_pCallKeyboardMove == 0)
    m_pCallKeyboardMove = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkKeyboardDashMove(self, cbclass, uiMoveFalgs) -> None:
    NTL_PRE(m_pCallKeyboardDashMove == 0)
    m_pCallKeyboardDashMove = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkAvatarSelect(self, cbclass, void) -> None:
    NTL_PRE(m_pCallAvatarSelect == 0)
    m_pCallAvatarSelect = NTL_NEW CNtlCallbackWidget0<Callbackclass> (cbclass,callback)


# template <class Callbackclass>  (duck typing has entered the chat)
def LinkJump(self, cbclass, uiMoveFalgs) -> None:
    NTL_PRE(m_pCallJump == 0)
    m_pCallJump = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkAirUp(self, cbclass, bKeyDown) -> None:
    NTL_PRE(m_pCallAirUp == 0)
    m_pCallAirUp = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkAirDown(self, cbclass, bKeyDown) -> None:
    NTL_PRE(m_pCallAirDown == 0)
    m_pCallAirDown = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkCharging(self, cbclass, uiCharging) -> None:
    NTL_PRE(m_pCallCharging == 0)
    m_pCallCharging = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkBlocking(self, cbclass, uiBlocking) -> None:
    NTL_PRE(m_pCallBlocking == 0)
    m_pCallBlocking = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkSitAndStand(self, cbclass, bKeyDown) -> None:
    NTL_PRE(m_pCallSitAndStand == 0)
    m_pCallSitAndStand = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkAutoRun(self, cbclass, void) -> None:
    NTL_PRE(m_pCallAutoRun == 0)
    m_pCallAutoRun = NTL_NEW CNtlCallbackWidget0<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkSkillQuickSlotDown(self, cbclass, uiQuickSlotIdx) -> None:
    NTL_PRE(m_pCallSkillQuickSlotDown == 0)
    m_pCallSkillQuickSlotDown = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkSkillQuickSlotUp(self, cbclass, uiQuickSlotIdx) -> None:
    NTL_PRE(m_pCallSkillQuickSlotUp == 0)
    m_pCallSkillQuickSlotUp = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkSkillQuickSlotExDown(self, cbclass, uiQuickSlotIdx) -> None:
    NTL_PRE(m_pCallSkillQuickSlotExDown == 0)
    m_pCallSkillQuickSlotExDown = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkSkillQuickSlotExUp(self, cbclass, uiQuickSlotIdx) -> None:
    NTL_PRE(m_pCallSkillQuickSlotExUp == 0)
    m_pCallSkillQuickSlotExUp = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkSkillQuickSlotEx2Down(self, cbclass, uiQuickSlotIdx) -> None:
    NTL_PRE(m_pCallSkillQuickSlotEx2Down == 0)
    m_pCallSkillQuickSlotEx2Down = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkSkillQuickSlotEx2Up(self, cbclass, uiQuickSlotIdx) -> None:
    NTL_PRE(m_pCallSkillQuickSlotEx2Up == 0)
    m_pCallSkillQuickSlotEx2Up = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkSkillQuickSlotChange(self, cbclass, uiQuickSlotChange) -> None:
    NTL_PRE(m_pCallSkillQuickSlotChange == 0 )
    m_pCallSkillQuickSlotChange = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass, callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkGameExit(self, cbclass, void) -> None:
    NTL_PRE(m_pCallExit == 0)
    m_pCallExit = NTL_NEW CNtlCallbackWidget0<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkLooting(self, cbclass, void) -> None:
    NTL_PRE( m_pCallLooting == 0 )
    m_pCallLooting = NTL_NEW CNtlCallbackWidget0<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkDialogHotKey(self, cbclass, uiKey) -> None:
    NTL_PRE( m_pCallDialogAction == 0 )
    m_pCallDialogAction = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkTabKey(self, cbclass, void) -> None:
    NTL_PRE( m_pCallTabKey == 0 )
    m_pCallTabKey = NTL_NEW CNtlCallbackWidget0<Callbackclass>(cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkAutoTarget(self, cbclass, void) -> None:
    NTL_PRE( m_pCallAutoTarget == 0 )
    m_pCallAutoTarget = NTL_NEW CNtlCallbackWidget0<Callbackclass>(cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkAutoAttack(self, cbclass, void) -> None:
    NTL_PRE( m_pCallAutoAttack == 0 )
    m_pCallAutoAttack = NTL_NEW CNtlCallbackWidget0<Callbackclass>(cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkAutoFollow(self, cbclass, void) -> None:
    NTL_PRE( m_pCallAutoFollow == 0 )
    m_pCallAutoFollow = NTL_NEW CNtlCallbackWidget0<Callbackclass>(cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkPartySelect(self, cbclass, uiIdx) -> None:
    NTL_PRE( m_pCallPartySelect == 0 )
    m_pCallPartySelect = NTL_NEW CNtlCallbackWidget1<Callbackclass>(cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkPartyAutoSelect(self, cbclass, void) -> None:
    NTL_PRE( 0 == m_pCallPartyAutoSelect )
    m_pCallPartyAutoSelect = NTL_NEW CNtlCallbackWidget0<Callbackclass>(cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkScouterUse(self, cbclass, void) -> None:
    NTL_PRE( 0 == m_pCallScouterUse )
    m_pCallScouterUse = NTL_NEW CNtlCallbackWidget0<Callbackclass>(cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkTargetMarking(self, cbclass, uiIdx) -> None:
    NTL_PRE( m_pCallTargetMarking == 0 )
    m_pCallTargetMarking = NTL_NEW CNtlCallbackWidget1<Callbackclass>(cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkTargetSelecting(self, cbclass, uiIdx) -> None:
    NTL_PRE( m_pCallTargetSelecting == 0 )
    m_pCallTargetSelecting = NTL_NEW CNtlCallbackWidget1<Callbackclass>(cbclass,callback)

# template <class Callbackclass>  (duck typing has entered the chat)
def LinkChatPageChange(self, cbclass, uiOption) -> None:
    NTL_PRE( m_pCallChatPageChange == 0 )
    m_pCallChatPageChange = NTL_NEW CNtlCallbackWidget1<Callbackclass>(cbclass,callback)

# #endif
