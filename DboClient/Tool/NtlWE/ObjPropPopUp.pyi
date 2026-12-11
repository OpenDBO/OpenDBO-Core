# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/ObjPropPopUp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/ObjPropPopUp.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from checkcombobox import *  # noqa: F403 (it is fine)


# CObjPropPopUp 대화 상자입니다.

class CObjPropPopUp(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum9957(IntEnum):
        IDD = IDD_OBJ_PROP

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
    def OnBnClickedTrigger(self) -> "afx_msg void": ...
    def OnEnChangeVisibilityDist(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_NtlDoodadsPropParam: "sNTL_DOODADS_PROP_PARAM" = None

    self.m_strGUID: "CString" = None
    self.m_strAABB: "CString" = None
    self.m_strVisibilityDist: "CString" = None
    self.m_EnableTrigger: "CButton" = None
    self.m_strMax: "CString" = None

    self.m_cbObjectType: "CComboBox" = None
    self.m_cbMinimapLayer: "CCheckComboBox" = None
    self.m_cbBitProp: "CCheckComboBox" = None
    self.m_cbLtMapFlagsObject: "CCheckComboBox" = None
    self.m_cbLtMapFlagsMaterial: "CCheckComboBox" = None

    self.m_CurName: "CString" = None
    self.m_NameIndexInput: "CString" = None
    self.m_DoodadName: "CString" = None
    self.m_DoodadID: "CString" = None
    self.m_MilePostGUID: "CString" = None
    self.m_MilePostMemo: "CString" = None
    self.m_MilePostEditCtrl: "CEdit" = None
