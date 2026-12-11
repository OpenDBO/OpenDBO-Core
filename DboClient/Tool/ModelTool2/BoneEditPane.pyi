# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/BoneEditPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/BoneEditPane.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)



# CBoneEditPane form view

class CBoneEditPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum794(IntEnum):
        IDD = IDD_BONEEDITPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CBoneEditPane":
        return m_pInstance

    def SetModel(self, pCharacter) -> None: ...
    def SetEnable(self, bEnable) -> None: ...

    # protected:  (we are all consenting adults here)
    def OnChangeBoneLength(self, bPlus) -> None: ...  #/< 선택한 Bone의 Length를 변경한다.
    def OnChangeBoneWidth(self, bPlus) -> None: ...  #/< 선택한 Bone의 Width를 변경한다.
    def OnChangeBoneMove(self, bPlus) -> None: ...  #/< 선택한 Bone의 위치를 변경한다.
    def OnChangeSensitive(self, bPlus) -> None: ...  #/< Bone을 변경할 Sensitive를 변경한다.
    def OnChangeBaseScale(self, bPlus) -> None: ...  #/< Bone의 Base Scale을 변경한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CBoneEditPane" = None

    self.m_pCharacter: "CMTCharacter" = None
    self.m_pProperty: "CNtlPLCharacterProperty" = None
    self.m_nSelectBoneIndex: "int" = None  #/< 현재 선택된 Bone Index;

    # protected:  (we are all consenting adults here)
    self.m_ckEnableBoneEdit: "CButton" = None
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
    self.m_cbBoneName: "CComboBox" = None

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnBnClickedCkBoneEdit(self) -> "afx_msg void": ...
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
    def OnBnClickedCkBoneEdit2(self) -> "afx_msg void": ...
    def OnDeltaposSpin5(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnEnChangeEdBoneLength2(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeCbBone(self) -> "afx_msg void": ...
