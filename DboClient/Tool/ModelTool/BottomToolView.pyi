# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/BottomToolView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/BottomToolView.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from togglebutton2 import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)


# CBottomToolView form view

class CBottomToolView(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    #/ 현재 Bone의 작업 모드
    class EBoneEditMode(IntEnum):
        BONE_EDIT_NONE = auto()  #/< 아무 작업도 안하는 모드
        BONE_EDIT_SCALE = auto()  #/< Scale 작업 모드
        BONE_EDIT_MOVE = auto()  #/< Move 작업 모드

    # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum1226(IntEnum):
        IDD = IDD_BOTTOMTOOLVIEW
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CBottomToolView":  #/< 싱글톤 반환
        return m_Instance
    def SetInit(self, pCharacter) -> None: ...  #/< 에디트에 사용할 캐릭터객체를 설정하고 관련 UI를 초기화한다.
    def SetBoneEditEnable(self, bEnable) -> None: ...  #/< Bone Edit의 활성화 유무를 설정한다.

    # protected:  (we are all consenting adults here)
    def OnSelectBone(self, nBoneIndex) -> None: ...  #/< 선택한 Bone의 정보를 표시한다.
    def OnChangeBoneLength(self, bPlus) -> None: ...  #/< 선택한 Bone의 Length를 변경한다.
    def OnChangeBoneWidth(self, bPlus) -> None: ...  #/< 선택한 Bone의 Width를 변경한다.
    def OnChangeBoneMove(self, bPlus) -> None: ...  #/< 선택한 Bone의 위치를 변경한다.
    def OnChangeSensitive(self, bPlus) -> None: ...  #/< Bone을 변경할 Sensitive를 변경한다.
    def OnChangeBaseScale(self, bPlus) -> None: ...  #/< Bone의 Base Scale을 변경한다.

    # protected:  (we are all consenting adults here)
    self.m_Instance: "CBottomToolView" = None  #/< 싱글톤 인스턴스
    self.m_nSelectBoneIndex: "int" = None  #/< 현재 선택된 Bone Index;
    self.m_pCharacter: "CMTCharacter" = None  #/< 에디트에 사용할 캐릭터의 포인터
    self.m_pProperty: "CNtlPLCharacterProperty" = None  #/< 에디트에 사용할 모델의 프로퍼티 포인터
    self.m_eBoneEditMode: "EBoneEditMode" = None  #/< 현재 Bone의 작업 모드


    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    self.m_ckEnableBoneEdit: "CButton" = None
    self.m_sBoneName: "CString" = None
    self.m_fBoneLength: "float" = None
    self.m_fBoneWidth: "float" = None
    self.m_fBoneMove: "float" = None
    self.m_fSensitive: "float" = None
    self.m_edBoneLength: "CEdit" = None
    self.m_edBoneWidth: "CEdit" = None
    self.m_edBoneMove: "CEdit" = None
    self.m_edBoneSensitive: "CEdit" = None
    self.m_spBoneLength: "CSpinButtonCtrl" = None
    self.m_spBoneWidth: "CSpinButtonCtrl" = None
    self.m_spBoneMove: "CSpinButtonCtrl" = None
    self.m_spBoneSensitive: "CSpinButtonCtrl" = None
    self.m_ToolTip: "CToolTipCtrl" = None
    self.m_ckEnableBaseScale: "CButton" = None
    self.m_edBoneBaseScale: "CEdit" = None
    self.m_spBaseBoneScale: "CSpinButtonCtrl" = None

    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def OnBnClickedCkBoneEdit(self) -> "afx_msg void": ...
    def OnBnClickedBtBonePrev(self) -> "afx_msg void": ...
    def OnBnClickedBtBoneNext(self) -> "afx_msg void": ...
    def ChangeTgScale(self) -> None: ...
    def ChangeTgMove(self) -> None: ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnEnChangeEdBoneLength(self) -> "afx_msg void": ...
    def OnEnChangeEdBoneWidth(self) -> "afx_msg void": ...
    def OnEnChangeBoneMove(self) -> "afx_msg void": ...
    def OnEnChangeEtSense(self) -> "afx_msg void": ...
    def OnDeltaposSpin1(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnDeltaposSpin2(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnDeltaposSpin3(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnDeltaposSpin4(self, pNMHDR, pResult) -> "afx_msg void": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitialUpdate(self) -> None: ...
    def OnBnClickedCkBoneEdit2(self) -> "afx_msg void": ...
    def OnDeltaposSpin5(self, pNMHDR, pResult) -> "afx_msg void": ...
