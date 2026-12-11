# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SkyPropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/SkyPropDlg.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from colourpicker import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

# CSkyPropDlg dialog

class CSkyPropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor
    def __del__(self): ...

    # Dialog Data
    class AnonymousEnum6054(IntEnum):
        IDD = IDD_ATTR_SKY

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    # public:  (we are all consenting adults here)
    self.m_clrDiffuser = [None] * 3  # was COLORREF[3]

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    self.m_SkyRGBPicker0: "CColourPicker" = None
    self.m_SkyRGBPicker1: "CColourPicker" = None
    self.m_SkyRGBPicker2: "CColourPicker" = None
    self.m_SkyRGB0RStr: "CString" = None
    self.m_SkyRGB0GStr: "CString" = None
    self.m_SkyRGB0BStr: "CString" = None
    self.m_SkyRGB1RStr: "CString" = None
    self.m_SkyRGB1GStr: "CString" = None
    self.m_SkyRGB1BStr: "CString" = None
    self.m_SkyRGB2RStr: "CString" = None
    self.m_SkyRGB2GStr: "CString" = None
    self.m_SkyRGB2BStr: "CString" = None
    self.m_SkyBaseTextureNameStr: "CString" = None
    self.m_SkyBaseSpeedStr: "CString" = None
    self.m_SkyBlendedTexture0SpeedStr: "CString" = None
    self.m_SkyBlendedTexture1SpeedStr: "CString" = None
    self.m_SkyBlendedTexture0StrName: "CString" = None
    self.m_SkyBlendedTexture1StrName: "CString" = None
    self.m_SkyBlendedTexture0Activate: "CButton" = None
    self.m_SkyBlendedTexture1Activate: "CButton" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedSkyBaseTextureLoad(self) -> "afx_msg void": ...
    def OnBnClickedSkyBlendedTexture0Load(self) -> "afx_msg void": ...
    def OnBnClickedSkyBlendedTexture1Load(self) -> "afx_msg void": ...
    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedBaseskyColor(self) -> "afx_msg void": ...
    def OnBnClickedBaseskyTexture(self) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
    def OnBnClickedSkyBlendedTexture1Del(self) -> "afx_msg void": ...
    def OnBnClickedSkyBlendedTexture0Del(self) -> "afx_msg void": ...
    def OnBnClickedSkyBaseTextureDel(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def SetColor0(self, r, g, b) -> None: ...
    def SetColor1(self, r, g, b) -> None: ...
    def SetColor2(self, r, g, b) -> None: ...
    def ApplyData(self, NtlFieldProp, IsMultipleSelected=False) -> None: ...
