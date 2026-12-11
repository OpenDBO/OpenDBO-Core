# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/AnimAttrView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/AnimAttrView.h` (110 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from PropTree import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from MTCharacter import *  # noqa: F403 (it is fine)


# CAnimAttrView form view

class CAnimAttrView(CFormView):
    # public:  (we are all consenting adults here)

    #/ 항목들의 ID
    class EControlID(IntEnum):
        ID_PROP_ITEM_HITTIME = auto()
        ID_PROP_ITEM_TARGETBEHAVIOR = auto()
        ID_PROP_ITEM_ATTACKPOWER = auto()
        ID_PROP_ITEM_HANDTYPE = auto()
        ID_PROP_ITEM_BONE = auto()
        ID_PROP_ITEM_EFFECTTYPE = auto()
        ID_PROP_ITEM_LUAID = auto()
        ID_PROP_ITEM_SOUND_TIME = auto()
        ID_PROP_ITEM_SOUND_FILE = auto()

    #/ 프로퍼티 윈도우의 모드
    class EPropertyMode(IntEnum):
        MODE_NONE = auto()
        MODE_HIT_EVENT = auto()
        MODE_SOUND_EVENT = auto()

    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum3594(IntEnum):
        IDD = IDD_ANIMATTRVIEW
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CAnimAttrView":
        return m_pInstance
    def SetPropertyMode(self, ePropertyMode) -> None: ...  #/< 프로퍼티 윈도우의 상태를 설정한다.
    def SetInit(self, pCharacter, pEventAnim) -> None: ...  #/< 뷰의 데이터를 적용한다.

    # protected:  (we are all consenting adults here)
    def InitHitPropertyItem(self) -> None: ...  #/< Hit Event 항목들을 세팅한다.
    def InitSoundPropertyItem(self) -> None: ...  #/< 사운드 프로퍼티 항목들을 세팅한다.
    def SetBoneList(self) -> None: ...  #/< Bone 리스트 항목을 세팅한다.
    def SetLuaIDList(self) -> None: ...  #/< Lua ID 리스트 항목을 세팅한다.
    def SetEffectTypeList(self) -> None: ...  #/< Effect Type 리스트 항목을 세팅한다.
    def SetSoundFileList(self) -> None: ...  #/< SoundFile 리스트 항목을 세팅한다.

    # 이벤트 처리
    def OnChangeHitTime(self) -> None: ...  #/< Hit Time 값을 변경한다.
    def OnChangeBehavior(self) -> None: ...  #/< Behavior 값을 변경한다.
    def OnChangePowerEffect(self) -> None: ...  #/< Power Effect 값을 변경한다.
    def OnChangeHandType(self) -> None: ...  #/< HandType 값을 변경한다.
    def OnChangeBone(self) -> None: ...  #/< 적용 Bone 값을 변경한다
    def OnChangeEffectType(self) -> None: ...  #/< Effect Type값을 변경한다.
    def OnChangeLuaID(self) -> None: ...  #/< Lua ID 값을 변경한다.
    def OnChangeSoundTime(self) -> None: ...  #/< Sound Time을 변경한다.
    def OnChangeSoundFile(self) -> None: ...  #/< Sound File을 변경한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CAnimAttrView" = None

    self.m_pCharacter: "CMTCharacter" = None  #/< 속성을 지정할 캐릭터
    self.m_pEventAnim: "SEventAnim" = None  #/< Event를 적용할 데이터

    self.m_HitPropertyTree: "CPropTree" = None  #/< Hit Event 프로퍼티 윈도우 컨트롤
    self.m_pHitPropRoot: "CPropTreeItem" = None  #/< 루트 항목
    self.m_pPropHitTime: "CPropTreeItemEdit" = None  #/< HitTime 항목
    self.m_pPropTargetBehavior: "CPropTreeItemCombo" = None  #/< TargetBehavior 항목
    self.m_pPropAttackPower: "CPropTreeItemCombo" = None  #/< AttackPower 항목
    self.m_pPropHandType: "CPropTreeItemCombo" = None  #/< HandType 항목
    self.m_pPropBone: "CPropTreeItemCombo" = None  #/< Bone 항목
    self.m_pPropEffectType: "CPropTreeItemCombo" = None  #/< EffectType 항목
    self.m_pPropLuaID: "CPropTreeItemCombo" = None  #/< LUA ID 항목

    self.m_SoundProperyTree: "CPropTree" = None  #/< Sound Event 프로퍼티 윈도우 컨트롤
    self.m_pSoundPropRoot: "CPropTreeItem" = None  #/< Sound 프로퍼티의 Root 항목
    self.m_pPropSoundTime: "CPropTreeItemEdit" = None  #/< Sound Time 항목
    self.m_pPropSoundFile: "CPropTreeItemCombo" = None  #/< Sound File 항목

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnItemChanged(self, pNotifyStruct, plResult) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    self.m_staticFrame: "CStatic" = None
