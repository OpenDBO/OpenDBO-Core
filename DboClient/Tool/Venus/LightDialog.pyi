# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/LightDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/LightDialog.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CLightDialog 대화 상자입니다.

from MacSliderCtrl import *  # noqa: F403 (it is fine)
from MacButtons import *  # noqa: F403 (it is fine)
from ColorButton import *  # noqa: F403 (it is fine)

class CLightDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_nAmbientColorAll: "int" = None
    self.m_nLightColorAll: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def GetInstance(self) -> "CLightDialog": ...

    def InitSliderButton(self, pSlider, nStart, nEnd, nTic, color) -> None: ...

    def BuildData(self) -> None: ...
    def BuildAmbientColor(self) -> None: ...

    def BuildLightType(self) -> None: ...
    def BuildLightColor(self) -> None: ...
    def BuildLightRadius(self) -> None: ...
    def BuildLightAngle(self) -> None: ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum1366(IntEnum):
        IDD = IDD_LIGHT

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_AmbientColor: "CColorButton" = None
    self.m_AmbientColorR: "CMacSliderCtrl" = None
    self.m_AmbientColorG: "CMacSliderCtrl" = None
    self.m_AmbientColorB: "CMacSliderCtrl" = None
    self.m_strAmbientColorR: "CString" = None
    self.m_strAmbientColorG: "CString" = None
    self.m_strAmbientColorB: "CString" = None
    self.m_LightType: "CComboBox" = None
    self.m_LightColor: "CColorButton" = None
    self.m_LightColorR: "CMacSliderCtrl" = None
    self.m_LightColorG: "CMacSliderCtrl" = None
    self.m_LightColorB: "CMacSliderCtrl" = None
    self.m_strLightColorR: "CString" = None
    self.m_strLightColorG: "CString" = None
    self.m_strLightColorB: "CString" = None
    self.m_LightRadius: "CMacSliderCtrl" = None
    self.m_strLightRadius: "CString" = None
    self.m_LightAngle: "CMacSliderCtrl" = None
    self.m_strLightAngle: "CString" = None
    def OnInitDialog(self) -> "BOOL": ...
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
    def OnCbnSelchangeLightType(self) -> "afx_msg void": ...
    def OnBnClickedLightColor(self) -> "afx_msg void": ...
    def OnBnClickedAbmientColor(self) -> "afx_msg void": ...
    self.m_strLightColorAll: "CString" = None
    self.m_LightColorAll: "CMacSliderCtrl" = None
    self.m_AmbientColorAll: "CMacSliderCtrl" = None
    self.m_strAmbientColorAll: "CString" = None
