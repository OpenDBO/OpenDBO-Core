# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/EnvMapPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/EnvMapPane.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)

# CEnvMapPane form view

class CEnvMapPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum215(IntEnum):
        IDD = IDD_ENVMAPPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        self.m_ckNormalMap: "CButton" = None
    self.m_ckEnvMap: "CButton" = None
    self.m_edEnvBrowse: "CMFCEditBrowseCtrl" = None
    self.m_slShininess: "CSliderCtrl" = None
    self.m_pEnvMapTexture: "RwTexture" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedCkEnvMap(self) -> "afx_msg void": ...
    def OnInitialUpdate(self) -> None: ...
    def OnBnClickedCkNormMap(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnEnChangeEdEnvMap(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnNMCustomdrawSlShine(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnNMReleasedcaptureSlShine(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
