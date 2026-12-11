# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PointAttrDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/PointAttrDlg.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from POintCustomEditDlg import *  # noqa: F403 (it is fine)

CPointEditDlg = object  # forward declaration (python: "what is a forward declaration")

class AnonymousEnum5160(IntEnum):
    POINT_ATTR_CAMERA = auto()
    POINT_ATTR_AVATAR = auto()


# CPointAttrDlg 대화 상자입니다.

class CPointAttrDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    self.m_nEditType: "INT" = None
    self.m_pEditDlg: "CPointEditDlg" = None
    self.m_CustomDlg: "CPointCustomEditDlg" = None

    # 대화 상자 데이터입니다.
    class AnonymousEnum280(IntEnum):
        IDD = IDD_POINTATTRIBUTE

    # public:  (we are all consenting adults here)

    def OnPropUpdate(self) -> None: ...
    def OnPropSelectUpdate(self, nSx, nEx) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnBnClickedPointattrPointPos(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_editOffsetY: "CEdit" = None
    # public:  (we are all consenting adults here)
    self.m_btnCheckPos: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_btnCheckDir: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_btnCameraMovePointClick: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_btnCameraColli: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_btnAvatarColli: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_comboType: "CComboBox" = None
    # public:  (we are all consenting adults here)
    self.m_fOffsetY: "float" = None

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointattrAddPointPos(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointattrPointSelectedInterpolation(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def OnCbnSelchangePointattrComboType(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnEnChangePointattrCameraSpeed(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointattrCheckPos(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointattrCheckDir(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def OnEnChangePointattrPointBox(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointattrCheckCameraMove(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointattrCheckCameraCollision(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointattrCheckAvatarCollision(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointattrResetAvatarDir(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedPointCustomDialog(self) -> "afx_msg void": ...
