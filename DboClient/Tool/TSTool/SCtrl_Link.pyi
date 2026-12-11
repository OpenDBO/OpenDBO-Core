# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Link.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Link.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SCtrl import *  # noqa: F403 (it is fine)


CTSView = object  # forward declaration (python: "what is a forward declaration")
CShape = object  # forward declaration (python: "what is a forward declaration")
CShape_Link = object  # forward declaration (python: "what is a forward declaration")


#
# CSCtrl_Link


class CSCtrl_Link(CSCtrl):
    # Declarations
    # public:  (we are all consenting adults here)
    class eTYPE(IntEnum):
        eTYPE_DIAGONAL = auto()
        eTYPE_RECTANGULAR = auto()

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eType: "eTYPE" = None
    self.m_pShapeLink: "CShape_Link" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pView): ...
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def OnLButtonDown(self, point, nFlags) -> None: ...
    def OnLButtonUp(self, point, nFlags) -> None: ...
    def OnMouseMove(self, point, nFlags) -> None: ...
    def OnDoubleClick(self, point, nFlags) -> None: ...
    def OnContextMenu(self, point) -> None: ...
    def OnDeactivate(self) -> None: ...

    def New(self, point, pShape) -> "CShape_Link": ...
