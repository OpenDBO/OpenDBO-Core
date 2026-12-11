# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteDecalDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteDecalDlg.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from afxwin import *  # noqa: F403 (it is fine)
from NtlPLWorldDecal import *  # noqa: F403 (it is fine)
from colourpicker import *  # noqa: F403 (it is fine)


# CPaletteDecalDlg 대화 상자입니다.
CNtlPLWorldDecal = object  # forward declaration (python: "what is a forward declaration")


class CPaletteDecalDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum5235(IntEnum):
        IDD = IDD_ORNAMENT_DECAL

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_DecalPropParam: "sDECAL_PROP_PARAM" = None
    self.m_StrAlphaValue: "CString" = None
    self.m_StrTexAng: "CString" = None
    self.m_StrTexScl: "CString" = None
    self.m_StrDecalSizeX: "CString" = None
    self.m_StrDecalSizeZ: "CString" = None
    self.m_StrVisibilityDist: "CString" = None
    self.m_UVAniSpeed: "CString" = None
    self.m_UVAniOffset: "CString" = None
    self.m_DecalTexList: "CListBox" = None
    self.m_UVAniPattern: "CComboBox" = None
    self.m_UVAniCheck: "CButton" = None
    self.m_DecalMode: "CComboBox" = None
    self.m_DecalColor: "CColourPicker" = None
    self.m_clrDiffuser: "COLORREF" = None
    self.m_DecalColorR: "CString" = None
    self.m_DecalColorG: "CString" = None
    self.m_DecalColorB: "CString" = None

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnLbnSelchangeDecalListbox(self) -> "afx_msg void": ...
    def OnBnClickedApply(self) -> "afx_msg void": ...
    def Refresh(self) -> "VOID": ...
    def Refresh(self, _pEntity) -> "VOID": ...
    def SetColor(self, r, g, b) -> None: ...
    def GetDecalParam(self) -> "sDECAL_PROP_PARAM": ...
    def InitializeWorldData(self) -> "VOID": ...
