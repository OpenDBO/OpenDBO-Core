# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/CameraAttrDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/CameraAttrDlg.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CCameraAttrDlg 대화 상자입니다.

class CCameraAttrDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum9739(IntEnum):
        IDD = IDD_CAMERA_ATTR

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    self.m_strPortalX: "CString" = None
    self.m_strPortalY: "CString" = None
    self.m_strPortalZ: "CString" = None
    self.m_editPortalX: "CEdit" = None
    self.m_editPortalY: "CEdit" = None
    self.m_editPortalZ: "CEdit" = None

    self.m_FOV: "CString" = None
    self.m_DistFromAvatar: "CString" = None
    self.m_strPortalSector: "CString" = None
    self.m_strPortalField: "CString" = None

    self.m_CamVelocity: "CString" = None
    self.m_CamTypeCombo: "CComboBox" = None

    # public:  (we are all consenting adults here)
    def SetInfo(self) -> None: ...
    def SetCurCamMode(self, IdxCamMode) -> "VOID": ...
    def GetCurCamMode(self) -> "RwInt32":
        return m_CamTypeCombo.GetCurSel()

    def InitializeWorldData(self) -> "VOID": ...

    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeCameratypeCombo(self) -> "afx_msg void": ...

    def OnBnClickedCamTranslationGo(self) -> "afx_msg void": ...
    def OnBnClickedSectorTranslationGo(self) -> "afx_msg void": ...
    def OnBnClickedFieldTranslationGo(self) -> "afx_msg void": ...
