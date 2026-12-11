# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteHeatHazeDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteHeatHazeDlg.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CPaletteHeatHazeDlg 대화 상자입니다.

class CPaletteHeatHazeDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7279(IntEnum):
        IDD = IDD_ORNAMENT_HEATHAZE

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_StringPosX: "CString" = None
    self.m_StringPosY: "CString" = None
    self.m_StringPosZ: "CString" = None
    self.m_StringRotY: "CString" = None
    self.m_StringSclX: "CString" = None
    self.m_StringSclY: "CString" = None
    self.m_StringTapS: "CString" = None
    self.m_StringTapR: "CString" = None
    self.m_StringTapT: "CString" = None

    self.m_SliderMps: "CSliderCtrl" = None
    self.m_SliderExtent: "CSliderCtrl" = None
    self.m_SliderScale: "CSliderCtrl" = None
    self.m_SliderExtentRand: "CSliderCtrl" = None

    self.m_StringMps: "CString" = None
    self.m_StringExtent: "CString" = None
    self.m_StringScale: "CString" = None
    self.m_StringExtentRand: "CString" = None

    self.m_StringDist: "CString" = None

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def InitializeWorldData(self) -> None: ...

    def UpdatePropertyData(self, pEntity, bScrollUpdate=True, bEditUpdate=True) -> None: ...

    # public:  (we are all consenting adults here)
    def OnBnClickedCreate(self) -> "afx_msg void": ...
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
