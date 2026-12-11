# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteGameProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteGameProperty.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLGameProperty import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

# CPaletteGameProperty 대화 상자입니다.

class CPaletteGameProperty(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum5235(IntEnum):
        IDD = IDD_GAME_PROPERTY
    class EDIRLOG_ENABLE_FLAG(IntEnum):
        EDIRLOG_ENABLE_FLAG_POS = 0x00000001
        EDIRLOG_ENABLE_FLAG_RADIUS = 0x00000002
        EDIRLOG_ENABLE_FLAG_SIZE = 0x00000004
        EDIRLOG_ENABLE_FLAG_PROPERTY = 0x00000008

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def UpdatePropertyData(self, pPLEntity) -> None: ...
    def EnableDialog(self, uiFlag) -> None: ...

    def CreateGamePropertyCircle(self) -> "CNtlPLEntity": ...
    def CreateGamePropertyPlane(self) -> "CNtlPLEntity": ...

    def GetCreateParam(self) -> "SPLEntityCreateParam": ...

    def SetShapeType(self, uiShapeType) -> None: ...
    def SetPositionData(self, x, y, z) -> None: ...
    def SetRadiusData(self, radius) -> None: ...
    def SetSizeData(self, x, y, z) -> None: ...
    def SetPropertyData(self, uiProperty) -> None: ...

    def ApplyPosition(self) -> None: ...
    def ApplyRadius(self) -> None: ...
    def ApplySize(self) -> None: ...
    def ApplyProperty(self) -> None: ...


    # public:  (we are all consenting adults here)
    self.m_listShapeType: "CListBox" = None
    self.m_RadiusSlider: "CSliderCtrl" = None
    self.m_strPosX: "CString" = None
    self.m_strPosY: "CString" = None
    self.m_strPosZ: "CString" = None
    self.m_strRadius: "CString" = None
    self.m_strSizeX: "CString" = None
    self.m_strSizeY: "CString" = None
    self.m_strSizeZ: "CString" = None

    self.m_btnCheckProp1: "CButton" = None
    self.m_btnCheckProp2: "CButton" = None
    self.m_btnCheckProp3: "CButton" = None
    self.m_btnCheckProp4: "CButton" = None
    self.m_btnCheckProp5: "CButton" = None
    self.m_btnCheckProp6: "CButton" = None
    self.m_btnCheckProp7: "CButton" = None
    self.m_btnCheckProp8: "CButton" = None
    self.m_btnCheckProp9: "CButton" = None
    self.m_btnCheckProp10: "CButton" = None
    self.m_btnCheckProp11: "CButton" = None
    self.m_btnCheckProp12: "CButton" = None
    self.m_btnCheckProp13: "CButton" = None
    self.m_btnCheckProp14: "CButton" = None
    self.m_btnCheckProp15: "CButton" = None
    self.m_btnCheckProp16: "CButton" = None

    # protected:  (we are all consenting adults here)
    self.m_pPLGamePropertyCur: "CNtlPLGameProperty" = None
    self.m_sCreateParam: "SPLGamePropertyCreateParam" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
    def OnLbnSelchangeListShape(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp1(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp2(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp3(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp4(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp5(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp6(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp7(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp8(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp9(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp10(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp11(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp12(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp13(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp14(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp15(self) -> "afx_msg void": ...
    def OnBnClickedCheckProp16(self) -> "afx_msg void": ...
