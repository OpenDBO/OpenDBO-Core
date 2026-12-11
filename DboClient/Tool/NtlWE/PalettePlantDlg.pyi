# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePlantDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePlantDlg.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)


# CPalettePlantDlg 대화 상자입니다.

class CPalettePlantDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7102(IntEnum):
        IDD = IDD_ORNAMENT_PLANT

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def InitializeWorldData(self) -> None: ...
    def SelectPlantSet(self, iIdx) -> None: ...
    def SetBrushSize(self, fSize) -> None: ...
    def SetClipDistance(self, fClipDistance) -> None: ...

    def OnWork(self, vCenter, fRadius, bIsCreate) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_PlantSetList: "CListBox" = None
    self.m_strNumMin: "CString" = None
    self.m_strNumMax: "CString" = None
    self.m_strScaleMin: "CString" = None
    self.m_strScaleMax: "CString" = None
    self.m_strRotationTerrain: "CString" = None
    self.m_PlantSetResList: "CListBox" = None
    self.m_strBrushSize: "CString" = None
    self.m_BrushSizeSlider: "CSliderCtrl" = None
    self.m_strClipDistance: "CString" = None
    self.m_ClipDistanceSlider: "CSliderCtrl" = None

    # public:  (we are all consenting adults here)
    def OnLbnSelchangePlantSetListbox(self) -> "afx_msg void": ...
    def OnBnClickedRefresh(self) -> "afx_msg void": ...
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
