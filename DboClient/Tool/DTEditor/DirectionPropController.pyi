# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropController.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DirectionPropController.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 8. 7
# Abstract		:
#
# Desc			: 컨트롤러 속성창

# pragma once: Python only imports a module once, so this is now a feature

CNtlSLTBCrowdController = object  # forward declaration (python: "what is a forward declaration")


class CDirectionPropController(CWnd):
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

    def OnGridNotify(self, wParam, lParam) -> "LRESULT": ...

    def SetProperty(self, pController) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_PropGrid: "CPropertyGrid" = None
    self.m_pCategoryItem: "CPropertyGridItem" = None

    # ControllerType
    self.m_pLifeTime: "CPropertyGridItemDouble" = None
    self.m_pLoop: "CPropertyGridItemBool" = None

    # Entry position
    self.m_pEntryPositionX: "CPropertyGridItemDouble" = None
    self.m_pEntryPositionY: "CPropertyGridItemDouble" = None
    self.m_pEntryPositionZ: "CPropertyGridItemDouble" = None

    self.m_pCurController: "CNtlSLTBCrowdController" = None
