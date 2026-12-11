# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropSound.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropSound.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DirectionPropSound.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 8. 6
# Abstract		:
#
# Desc			: 사운드 연출의 속성창

# pragma once: Python only imports a module once, so this is now a feature

_SWorldPickInfo = object  # forward declaration (python: "what is a forward declaration")

CNtlSLCENode = object  # forward declaration (python: "what is a forward declaration")
CNtlSLCENodeSound = object  # forward declaration (python: "what is a forward declaration")

from CustomItems import *  # noqa: F403 (it is fine)

class CDirectionPropSound(CWnd):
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
    self.m_PropGrid: "CPropertyGrid" = None
    self.m_pCategoryItem: "CPropertyGridItem" = None

    # Direction type
    self.m_pDirectionTypeItemEnum: "CPropertyGridItemEnum" = None

    # Sound play
    self.m_pChannelGroup: "CPropertyGridItemEnum" = None
    self.m_pSoundName: "CPropertyGridItem" = None
    self.m_pGridItemLoop: "CPropertyGridItemBool" = None

    # Offset
    self.m_pGridItemOffsetButton: "CCustomItemButton" = None
    self.m_pGridItemOffsetX: "CPropertyGridItemDouble" = None
    self.m_pGridItemOffsetY: "CPropertyGridItemDouble" = None
    self.m_pGridItemOffsetZ: "CPropertyGridItemDouble" = None

    self.m_bWaitOffsetClick: "bool" = None

    self.m_pCurSoundData: "CNtlSLCENodeSound" = None
