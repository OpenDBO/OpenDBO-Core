# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropBallon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropBallon.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DirectionPropBallon.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 8. 6
# Abstract		:
#
# Desc			: 말풍선 연출의 속성창

# pragma once: Python only imports a module once, so this is now a feature

CNtlSLCENode = object  # forward declaration (python: "what is a forward declaration")
CNtlSLCENodeBalloon = object  # forward declaration (python: "what is a forward declaration")
_SWorldPickInfo = object  # forward declaration (python: "what is a forward declaration")

from CustomItems import *  # noqa: F403 (it is fine)

class CDirectionPropBallon(CWnd):
    def DECLARE_DYNAMIC(self, arg1):

        class ePositionModifyMode(IntEnum):
            PM_START = auto()
            PM_END = auto()

            PM_INVALID = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnShowWindow(self, bShow, nStatus) -> "afx_msg void": ...

    def OnGridNotify(self, wParam, lParam) -> "LRESULT": ...

    def SetProperty(self, pNode) -> None: ...
    def SetPickInfo(self, pPickInfo) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_PropGrid: "CPropertyGrid" = None
    self.m_pCategoryItem: "CPropertyGridItem" = None

    # Direction type
    self.m_pDirectionTypeItemEnum: "CPropertyGridItemEnum" = None

    # Ballon text table
    self.m_pGridItemTableIndex: "CPropertyGridItemNumber" = None

    # Time
    self.m_pGridItemInstanceTime: "CPropertyGridItemNumber" = None
    self.m_pGridItemLifeTime: "CPropertyGridItemNumber" = None

    # Absoluteness Position
    self.m_pGridItemStartButton: "CCustomItemButton" = None
    self.m_pGridItemPositionStartX: "CPropertyGridItemNumber" = None
    self.m_pGridItemPositionStartY: "CPropertyGridItemNumber" = None
    self.m_pGridItemPositionStartZ: "CPropertyGridItemNumber" = None
    self.m_pGridItemEndButton: "CCustomItemButton" = None
    self.m_pGridItemPositionEndX: "CPropertyGridItemNumber" = None
    self.m_pGridItemPositionEndY: "CPropertyGridItemNumber" = None
    self.m_pGridItemPositionEndZ: "CPropertyGridItemNumber" = None

    self.m_pCurBallonData: "CNtlSLCENodeBalloon" = None

    self.m_ePositionModifyMode: "ePositionModifyMode" = None
