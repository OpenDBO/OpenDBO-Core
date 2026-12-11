# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PropertyPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/PropertyPane.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CNtlDTProp = object  # forward declaration (python: "what is a forward declaration")
SSplineProp = object  # forward declaration (python: "what is a forward declaration")

# CPropertyPane

class CPropertyPane(CWnd):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    def SetPropToGdi(self) -> None: ...
    def SetGdiToProp(self) -> None: ...

    def OnItemValueChangedGridNotify(self, wParam, lParam) -> None: ...
    def OnEditChangedGridNotify(self, wParam, lParam) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    self.m_PropGrid: "CPropertyGrid" = None
    self.m_pSplineControlItem: "CPropertyGridItem" = None
    self.m_pSplineCurveItem: "CPropertyGridItem" = None
    self.m_pSplineUtilItem: "CPropertyGridItem" = None

    # spline property gdi
    self.m_pSplineShape: "CPropertyGridItemEnum" = None
    self.m_pSplineTime: "CPropertyGridItemDouble" = None
    self.m_pSplineCtrlCnt: "CPropertyGridItemNumber" = None
    self.m_pSplineCurveDiv: "CPropertyGridItemNumber" = None
    self.m_pSplineCurveCircleRadius: "CPropertyGridItemDouble" = None
    self.m_pSplineCurveCircleCnt: "CPropertyGridItemNumber" = None
    self.m_pSplineCurveCircleHeight: "CPropertyGridItemDouble" = None

    # spline porperty util
    self.m_pSplineUtilUseWorldPos: "CPropertyGridItemBool" = None
    self.m_pSplineUtilUseUniformLerp: "CPropertyGridItemBool" = None
    self.m_pSplineUtilUniformSpeed: "CPropertyGridItemDouble" = None

    self.m_pDTProp: "CNtlDTProp" = None
    self.m_pSplineProp: "SSplineProp" = None

    def ActiveSplineProp(self, pDTProp, pPropData) -> None: ...
    def DeActiveSplineProp(self) -> None: ...
    def DeleteSplineProp(self, pDTProp) -> None: ...
    def RefreshSplineProp(self) -> None: ...
    def RebuildProp(self) -> None: ...

    def GetActivePropData(self) -> None: ...

    def SetStandardPosition(self, vPos) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnGridNotify(self, wParam, lParam) -> "afx_msg LRESULT": ...
