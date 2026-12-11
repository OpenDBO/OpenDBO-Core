# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/ActionMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/ActionMap.h` (165 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
* File : ActionMap.h
* Author : Haesung, Cho
* Copyright : (주)NTL
* Date : 2007. 9. 20
* Abstract : Action Map
*****************************************************************************
* Desc : 액션맵의 자료구조를 정의하고 액션맵의 매니저를 작성한다.
* History -----
* 2008. 2. 22 : 리팩토링, 기존의 액션맵 방식에서 자료구조와 매니저를 분리( 속성 추가 )
*****************************************************************************/

# #ifndef __ACTION_MAP_H__  (preprocessor? i barely know her)
__ACTION_MAP_H__ = True

# Simulation
from NtlActionMapDef import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)

# shared
from NtlCharacter import *  # noqa: F403 (it is fine)

import map  # surely this is on PyPI
import vector  # surely this is on PyPI
import set  # surely this is on PyPI

CActionMapManager = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup simulation
# \brief NTL ActionMap의 자료구조
class CActionMap:
    # public:  (we are all consenting adults here)
    # 생성자 & 소멸자
    def __init__(self): ...
    def __init__(self, pManager): ...
    def __init__(self, rhs): ...
    def __del__(self): ...

    def FindAction(self, wKey) -> "WORD": ...  # Key 값으로 Action을 찾는다.
    def FindKey(self, wAction) -> "WORD": ...  # Action 으로 Key를 찾는다.

    def SetAction(self, wKey, wAction) -> "BYTE": ...  # 키를 지정
    def SetLastReleaseAction(self, wOldAction) -> "VOID": ...
    def GetLastReleaseAction(self) -> "WORD": ...

    def Clear(self) -> "VOID": ...  # ActionMap을 초기화한다.
    def ClearReleaseAction(self) -> "VOID": ...

    def CaptureMap(self, pCaptureMap) -> "VOID": ...
    def RestoreMap(self, pCaptureMap) -> "VOID": ...
    def CheckMap(self, mapCapture) -> "BOOL": ...

    def GetActionMap(self) -> "ACTIONMAP":
        return m_mapAction
    def GetKeyMap(self) -> "ACTIONMAP":
        return m_mapKey

    self.operator = (const CActionMap& rhs)  # 연산자 오버로딩

    # protected:  (we are all consenting adults here)
    self.m_mapKey: "ACTIONMAP" = None  # 자료구조 < ACTION , KEY >
    self.m_mapAction: "ACTIONMAP" = None  # 자료구조 < KEY, ACTION >
    self.m_vecReleaseAction: "ACTIONVEC" = None  # 해제된 액션을 기억하기 위한 자료구조
    self.m_pManager: "CActionMapManager" = None

#
# \ingroup simulation
# \brief NTL ActionMap의 Manager
class CActionMapManager:
    # public:  (we are all consenting adults here)
    #/< Construction & Destruction
    def __init__(self): ...
    def __del__(self): ...

    #/< Create & Destroy
    def Create(self, arg1) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...

    #/< Basic action map settings (hard-coding)
    def InitDefaultActionMap(self) -> "VOID": ...

    def SetSingleKey(self, byKey, wAction) -> "BYTE": ...  #/< Single key setting
    def SetCombineKey(self, wKey, wAction) -> "BYTE": ...  #/< Combination key setting

    def FindAction(self, wKey) -> "WORD": ...
    def FindKey(self, wAction) -> "WORD": ...

    def GetInputAction(self) -> "WORD":
        return m_wInputAction
    def SetInputAction(self, wAction) -> "BOOL": ...  #/< Specify input mode
    def ClearInputAction(self) -> "VOID":
        m_wInputAction = ACTION_INVALID

    def GetLastResult(self) -> "BYTE": ...
    def SetLastResult(self, byResult) -> "VOID": ...

    def ClearResult(self) -> "VOID": ...

    def GetLastReleaseAction(self) -> "WORD":
        return m_pActionMap.GetLastReleaseAction()
    def ClearReleaseAction(self) -> "VOID":
        m_pActionMap.ClearReleaseAction()

    def GetKeyName(self, wAction) -> "str": ...

    def InputHandlerDown(self, byKey) -> "WORD": ...
    def InputHandlerUp(self, byKey, listUpAction) -> "WORD": ...
    def InputActionDown(self, wAction) -> None: ...
    def InputActionUp(self, wAction) -> None: ...

    def CheckDownActionWithCombineKey(self, byKey, listUpAction) -> None: ...

    def InputClear(self) -> None: ...

    def CaptureActionMap(self) -> "VOID": ...
    def RestoreActionMap(self) -> "VOID": ...

    def AddUpdateData(self, byType, wActionID, wKey) -> None: ...
    def GetUpdateData(self, pData, byCount) -> "RwBool": ...

    def ClearActionMap(self) -> "VOID": ...

    def SetActionMapMode(self, byActionMapMode) -> "VOID": ...
    def GetActionMapMode(self) -> "BYTE":
        return m_byActionMapMode
    # protected:  (we are all consenting adults here)
    def MakeKey(self, byKey) -> "WORD": ...
    def MakeComposition(self, uMakeKey) -> None: ...

    def RegisterKeyName(self, arg1) -> "VOID": ...

    def RegisterKeyType(self, arg1) -> "VOID": ...
    def RegisterActionType(self, arg1) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def IsFixedKey(self, wKey) -> "BOOL":
        return IsMapType( TYPE_FIXED, wKey, m_mapKeyType )
    def IsFixedAction(self, wAction) -> "BOOL":
        return IsMapType( TYPE_FIXED, wAction, m_mapActionType )
    def IsCombineKey(self, wKey) -> "BOOL":
        return IsMapType( TYPE_COMBINE, wKey, m_mapKeyType )
    def IsExclusiveAction(self, wAction) -> "BOOL":
        return IsMapType( TYPE_EXCLUSIVE, wAction, m_mapActionType )

    def IsMapType(self, nType, wKeyType, mapType) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    self.m_mapKeyName: "KEYNAMEMAP" = None
    self.m_mapKeyType: "TYPEMAP" = None
    self.m_mapActionType: "TYPEMAP" = None

    mapdef_InputAction = dict
    self.m_mapInputAction: "mapdef_InputAction" = None  #/< 현재 InputHandlerDown으로 검출된 Action들의 참조 리스트

    self.m_vecResult: "RESULTVEC" = None

    self.m_wInputAction: "WORD" = None  #/< 키 입력을 받을 때는 ACTION_INVALID 이외의 값을 가지고 있는다.

    self.m_pActionMap: "CActionMap" = None  #/< 클라이언트에서 사용되는 ActionMap
    self.m_pCaptureMap: "CActionMap" = None  #/< 서버에 저장된 것을 가지고 있는다.
    self.m_pDefaultMap: "CActionMap" = None  #/< 가장 기본적으로 지정되는 ActionMap

    self.m_asUpdateData = [None] * NTL_SHORTCUT_MAX_COUNT  # was sSHORTCUT_UPDATE_DATA[NTL_SHORTCUT_MAX_COUNT]  #/< 변경된 사항을 저장하는 배열
    self.m_byUpdateCount: "BYTE" = None  #/< 키의 변경사항이 있을때

    self.m_byActionMapMode: "BYTE" = None  #/< ACTIONMAP의 사용 모드


# #endif // __ACTION_MAP_H__
