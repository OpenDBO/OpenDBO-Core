# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSkyFloatingEntityDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSkyFloatingEntityDlg.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CPaletteSkyFloatingEntityDlg 대화 상자입니다.

class CPaletteSkyFloatingEntityDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2266(IntEnum):
        IDD = IDD_SKY_FLOATING_ENTITY

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    self.m_Entity00Create: "CButton" = None
    self.m_Entity01Create: "CButton" = None
    self.m_Entity02Create: "CButton" = None
    self.m_Entity00TexName: "CString" = None
    self.m_Entity01TexName: "CString" = None
    self.m_Entity02TexName: "CString" = None
    self.m_Entity00PosX: "CString" = None
    self.m_Entity01PosX: "CString" = None
    self.m_Entity02PosX: "CString" = None
    self.m_Entity00PosY: "CString" = None
    self.m_Entity01PosY: "CString" = None
    self.m_Entity02PosY: "CString" = None
    self.m_Entity00PosZ: "CString" = None
    self.m_Entity01PosZ: "CString" = None
    self.m_Entity02PosZ: "CString" = None
    self.m_Entity00Scale: "CString" = None
    self.m_Entity01Scale: "CString" = None
    self.m_Entity02Scale: "CString" = None
    self.m_Entity00LensFlare: "CButton" = None
    self.m_Entity01LensFlare: "CButton" = None
    self.m_Entity02LensFlare: "CButton" = None

    self.m_SpecularCreate: "CButton" = None
    self.m_SpecularReflash: "CButton" = None
    self.m_SpecularScaleX: "CString" = None
    self.m_SpecularScaleY: "CString" = None
    self.m_SpecularPower: "CString" = None
    self.m_SpecularPosY: "CString" = None

    # protected:  (we are all consenting adults here)
    def OnBnClickedEntity00TextureLoad(self) -> "afx_msg void": ...
    def OnBnClickedEntity01TextureLoad(self) -> "afx_msg void": ...
    def OnBnClickedEntity02TextureLoad(self) -> "afx_msg void": ...
    def OnBnClickedEntity00Create(self) -> "afx_msg void": ...
    def OnBnClickedEntity01Create(self) -> "afx_msg void": ...
    def OnBnClickedEntity02Create(self) -> "afx_msg void": ...
    def OnBnClickedEntity00Lensflare(self) -> "afx_msg void": ...
    def OnBnClickedEntity01Lensflare(self) -> "afx_msg void": ...
    def OnBnClickedEntity02Lensflare(self) -> "afx_msg void": ...
    def OnBnClickedSetprop(self) -> "afx_msg void": ...
    def OnBnClickedGetprop(self) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...

    def OnBnClickedSpecularCreate(self) -> "afx_msg void": ...
    def OnBnClickedSpecularReflash(self) -> "afx_msg void": ...

    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def Reset(self) -> "VOID": ...
    def Refresh(self, iIndex=-1) -> "VOID": ...
    def FillData(self, _pNtlFieldProp) -> "VOID": ...
    def ApplyData(self, _pNtlFieldProp) -> "VOID": ...
