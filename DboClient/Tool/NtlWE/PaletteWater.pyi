# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteWater.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteWater.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from afxwin import *  # noqa: F403 (it is fine)
from colourpicker import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)


class CPaletteWater(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor
    def __del__(self): ...

    # Dialog Data
    class AnonymousEnum7199(IntEnum):
        IDD = IDD_WATER

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def SetColor(self, r, g, b) -> None: ...
    def InitializeWorldData(self) -> None: ...
    def SetWorldDataDefault(self) -> None: ...
    def GetWaterAttr(self, SectorWaterAttr) -> None: ...
    def SetWaterAttr(self, SectorWaterAttr) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_strHeight: "CString" = None
    self.m_strAlpha: "CString" = None
    self.m_strTransformRotation: "CString" = None
    self.m_strTransformScale: "CString" = None
    self.m_strWaterDiffuseR: "CString" = None
    self.m_strWaterDiffuseG: "CString" = None
    self.m_strWaterDiffuseB: "CString" = None

    self.m_DepthMapSize: "CComboBox" = None
    self.m_RenderstateSrc: "CComboBox" = None
    self.m_RenderstateDst: "CComboBox" = None

    self.m_clrDiffuser: "COLORREF" = None
    self.m_SequenceType: "CListBox" = None
    self.m_WaterDiffusePicker: "CColourPicker" = None

    self.m_SectorWaterAttr: "sSECTOR_WATER_ATTR" = None

    # depth map
    self.m_OpaBrushSlider: "CSliderCtrl" = None
    self.m_OpaBrushString: "CString" = None
    self.m_IsDepthMapEdit: "CButton" = None
    self.m_RadiusBrushSlider: "CSliderCtrl" = None
    self.m_RadiusBrushString: "CString" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedModifyHeight(self) -> "afx_msg void": ...
    def OnBnClickedCreateDepthmap(self) -> "afx_msg void": ...
    def OnBnClickedDeleteDepthmap(self) -> "afx_msg void": ...
    def OnBnClickedCreateWater(self) -> "afx_msg void": ...
    def OnBnClickedModifyWater(self) -> "afx_msg void": ...
    def OnBnClickedDeleteWater(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnCbnSelchangeDepthmapSize(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_MapActivating: "CButton" = None
    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    # public:  (we are all consenting adults here)
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def GetCurMode(self) -> "RwInt32": ...
    def GetCurOpa(self) -> "RwInt32": ...
    def GetCurRadius(self) -> "RwReal": ...
    def Refresh(self, _Radius) -> "VOID": ...
