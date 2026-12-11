# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Select.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Select.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SCtrl import *  # noqa: F403 (it is fine)


CTSView = object  # forward declaration (python: "what is a forward declaration")
CShape = object  # forward declaration (python: "what is a forward declaration")


#
# CSCtrl_Select


class CSCtrl_Select(CSCtrl):
    # Declarations
    # public:  (we are all consenting adults here)
    class eSTATE(IntEnum):
        eSTATE_NONE = auto()
        eSTATE_DRAG = auto()
        eSTATE_DRAGHANDLE = auto()
        eSTATE_NETSELECT = auto()

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eState: "eSTATE" = None
    self.m_pShape: "CShape" = None
    self.m_ptDown: "CPoint" = None
    self.m_ptLastDown: "CPoint" = None
    self.m_bLock: "bool" = None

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

    def Lock(self) -> None:
        m_bLock = True
    def Unlock(self) -> None:
        m_bLock = False
    def IsLocked(self) -> "bool": ...

    # Implementation
    # protected:  (we are all consenting adults here)
    def CalMouseMoveClipper(self, point) -> "CPoint": ...


def IsLocked(self) -> "bool":
    return m_bLock
