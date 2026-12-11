# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionProp3DBallon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionProp3DBallon.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DirectionProp3DBallon.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 8. 12
# Abstract		:
#
# Desc			: 3D 말풍선

# pragma once: Python only imports a module once, so this is now a feature

CNtlSLCENode = object  # forward declaration (python: "what is a forward declaration")
CNtlSLCENodeEffect = object  # forward declaration (python: "what is a forward declaration")

from CustomItems import *  # noqa: F403 (it is fine)

class CDirectionProp3DBallon(CWnd):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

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
    self.m_pGrid: "CPropertyGrid" = None
    self.m_pGridCategory: "CPropertyGridItem" = None

    # Direction type
    self.m_pGridItemDirectionType: "CPropertyGridItem" = None

    # Ballon Effect name
    self.m_pGridItemEffectName: "CPropertyGridItem" = None

    # Off
    self.m_pGridItemOffsetButton: "CCustomItemButton" = None
    self.m_pGridItemPositionX: "CPropertyGridItemDouble" = None
    self.m_pGridItemPositionY: "CPropertyGridItemDouble" = None
    self.m_pGridItemPositionZ: "CPropertyGridItemDouble" = None

    self.m_bWaitOffsetClick: "bool" = None

    self.m_pCurBallonEffectData: "CNtlSLCENodeEffect" = None
