# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/RightToolView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/RightToolView.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from stdafx import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)

MapAnimFile = dict

# CRightToolView form view

class CRightToolView(CFormView):
    # public:  (we are all consenting adults here)
    class EAnimSet(IntEnum):
        COMMON_ANIM_SET = auto()
        ATTACK_ANIM_SET = auto()
        BATTLE_ANIM_SET = auto()
        SKILL_ANIM_SET = auto()

    class ECtrlEnable(IntEnum):
        DISABLE_ALL = auto()
        ENABLE_ANIMSET = auto()

    #/ 활성화된 왼쪽 뷰의 종류
    class ELeftPage(IntEnum):
        LEFT_PAGE_PC = auto()
        LEFT_PAGE_MOB = auto()

    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum690(IntEnum):
        IDD = IDD_RIGHTTOOLVIEW
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CRightToolView":
        return m_Instance
    def SetInit(self, pCharacter) -> None: ...  #/< Edit에 사용할 모델 객체를 설정한다.
    def SetEnable(self, eEnable) -> None: ...  #/< 전체 UI의 활성화/비활성화를 선택한다.
    def SetActiveLeftView(self, eActiveLeftPage) -> None: ...  #/< 현재 작업중인 왼쪽 Page의 종류를 설정한다.
    def SetAnimEventData(self, pAnimData) -> None: ...  #/< Anim Data들을 세팅한다.

    # protected:  (we are all consenting adults here)
    def GetAnimPath(self, sPathName) -> "str": ...  #/< Anim 파일들의 경로를 상대경로로 반환한다.
    def SetAnimData(self, uiKey) -> None: ...  #/< Anim Data를 설정한다.
    def SetUIStatus(self, eAnimSet) -> None: ...  #/< Anim Set에 따라서 UI를 활성/비활성화 시킨다.
    def CreateAnimFileMap(self) -> None: ...  #/< 디폴트로 사용할 Anim FIle Map을 생성한다.

    # UI 변경에 따른 적용 메소드들
    def ChangeDamage(self, nIndex) -> None: ...  #/< Dmage값을 변경한다.

    # protected:  (we are all consenting adults here)
    self.m_Instance: "CRightToolView" = None
    self.m_CharacterPaser: "CNtlPLCharacterParser" = None  #/< 캐릭터 파서 (애니메이션 Set 때문에 사용)
    self.m_pCharacter: "CMTCharacter" = None  #/< 사용할 모델객체의 포인터
    self.m_pAnimTable: "CNtlTypeAnimTable" = None  #/< Edit에 사용할 AnimTable;
    self.m_pCurrentAnimData: "STypeAnimData" = None  #/< 현재 Edit중엔 AnimData;
    self.m_nCurrentAnimKey: "RwUInt32" = None  #/< Edit에 사용되는 현재 애니메이션의 Key
    self.m_eAnimSetKind: "EAnimSet" = None  #/< 현재 작업하고 있는 AnimSet 종류
    self.m_vEventAnimHit = [None] * MAX_HIT_EVENT_COUNT  # was SEventAnimHit[MAX_HIT_EVENT_COUNT]  #/< Hit Event
    self.m_eActiveLeftPage: "ELeftPage" = None  #/< 현재 작업중인 외쪽 PAGE의 종류
    self.m_mapAnimFile: "MapAnimFile" = None  #/< 디폴트로 사용할 Anim File들의 맵

    # public:  (we are all consenting adults here)
    self.m_cbAnimSet: "CComboBox" = None

    # protected:  (we are all consenting adults here)
    self.m_edDamage = [None] * MAX_HIT_EVENT_COUNT  # was CEdit[MAX_HIT_EVENT_COUNT]
    self.m_raPhysical: "CButton" = None
    self.m_raEnergy: "CButton" = None
    self.m_ltAnimItem: "CListCtrl" = None
    self.m_ltUpperAnim: "CListCtrl" = None

    # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnCbnSelchangeCbAnimSet(self) -> "afx_msg void": ...
    def OnNMRclickLtAnimItem(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnMenuAnimSet(self) -> "afx_msg void": ...
    def OnMenuAnimDelete(self) -> "afx_msg void": ...
    def OnLvnItemchangedLtAnimItem(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnBnClickedRaEnergy(self) -> "afx_msg void": ...
    def OnBnClickedRaPhysical(self) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnEnChangeEdDamage00(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage01(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage02(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage03(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage04(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage05(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage06(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage07(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage08(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage09(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage10(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage11(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage12(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage13(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage14(self) -> "afx_msg void": ...
    def OnEnChangeEdDamage15(self) -> "afx_msg void": ...
