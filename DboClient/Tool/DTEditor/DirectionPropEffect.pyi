# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropEffect.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropEffect.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DirectionPropEffecct.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 8. 6
# Abstract		:
#
# Desc			: 이펙트 연출의 속성창

# pragma once: Python only imports a module once, so this is now a feature


CNtlSLCENode = object  # forward declaration (python: "what is a forward declaration")
CNtlSLCENodeEffect = object  # forward declaration (python: "what is a forward declaration")

class CDirectionPropEffect(CWnd):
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

    def SetProperty(self, pNode) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_PropGrid: "CPropertyGrid" = None
    self.m_pCategoryItem: "CPropertyGridItem" = None

    # Direction type
    self.m_pDirectionTypeItemEnum: "CPropertyGridItemEnum" = None

    # Effect name
    self.m_pEffectName: "CPropertyGridItem" = None


    self.m_pCurEffectData: "CNtlSLCENodeEffect" = None
