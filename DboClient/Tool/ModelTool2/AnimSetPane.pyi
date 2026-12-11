# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/AnimSetPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/AnimSetPane.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)
from NtlPLItemParser import *  # noqa: F403 (it is fine)



# CAnimSetPane form view

class CAnimSetPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    class EAnimSet(IntEnum):
        COMMON_ANIM_SET = 0
        ATTACK_ANIM_SET = auto()
        BATTLE_ANIM_SET = auto()
        SKILL_ANIM_SET = auto()
        HTB_ANIM_SET = auto()
        SOCIAL_ANIM_SET = auto()
        TRIGGER_ANIM_SET = auto()
        TRANSFORM_ANIM_SET = auto()
        VEHICLE_SRP1_ANIM_SET = auto()
        VEHICLE_SRP2_ANIM_SET = auto()
        ITEM_USE_ANIM_SET = auto()
        ITEM_ANIM_SET = 0

    #/ AnimSet Pane의 모드
    class EAnimSetMode(IntEnum):
        ANIMSET_CHARACTER = auto()  #/< 캐릭터 애니메이션 설정 모드
        ANIMSET_ITEM = auto()  #/< Item 애니메이션 설정 모드
        ANIMSET_OBJECT = auto()  #/< Object Animation 설정 모드 (트리거 Object 용)
        ANIMSET_VEHICLE = auto()  #/< 탈것 애니메이션 설정

    # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum1962(IntEnum):
        IDD = IDD_ANIMSETPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CAnimSetPane":
        return m_pInstance
    def SetModel(self, pModel) -> None: ...  #/< 사용할 모델을 적용한다.

    def SetEnable(self, bEnable) -> None: ...  #/< UI 활성화 유무를 선택한다
    def SetAnimData(self, uiKey) -> None: ...  #/< 애니메이션을 설정한다.
    def GetAnimSetMode(self) -> "EAnimSet":  #/< 현재 선택중인 Animation Set을 반환한다.
        return m_cbAnimSet.GetCurSel()

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CAnimSetPane" = None

    self.m_eAnimSetMode: "EAnimSetMode" = None  #/< 현재 AnimSet Pane의 모드

    # Character 관련
    self.m_pCharacter: "CMTCharacter" = None  #/< 현재 설정된 캐릭터 객체
    self.m_pAnimTable: "CNtlTypeAnimTable" = None  #/< Edit에 사용할 AnimTable;
    self.m_CharacterPaser: "CNtlPLCharacterParser" = None  #/< 캐릭터 파서 (애니메이션 Set 때문에 사용)

    # Item 관련
    self.m_pItem: "CMTItem" = None  #/< 현재 설정된 아이템 객체
    self.m_ItemParser: "CNtlPLItemParser" = None  #/< 아이템 파서

    # Object 관련
    self.m_pObject: "CMTObject" = None

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnCbnSelchangeCbAnimSet(self) -> "afx_msg void": ...
    def OnLvnItemchangedLtAnimItem(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnNMRclickLtAnimItem(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnMenuAnimSet(self) -> "afx_msg void": ...
    def OnMenuAnimDelete(self) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    self.m_cbAnimSet: "CComboBox" = None
    self.m_ltAnimItem: "CListCtrl" = None
