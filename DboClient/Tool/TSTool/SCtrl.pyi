# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CTSView = object  # forward declaration (python: "what is a forward declaration")
CTSDoc = object  # forward declaration (python: "what is a forward declaration")

#
# CSCtrl


class CSCtrl(CObject):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pView: "CTSView" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pView): ...
    def __del__(self):
        return

    # Methods
    # public:  (we are all consenting adults here)
    def GetDoc(self) -> "CTSDoc": ...

    def OnLButtonDown(self, point, nFlags) -> None:
        return
    def OnLButtonUp(self, point, nFlags) -> None:
        return
    def OnMouseMove(self, point, nFlags) -> None:
        return
    def OnDoubleClick(self, point, nFlags) -> None:
        return
    def OnContextMenu(self, point) -> None:
        return
    def OnDeactivate(self) -> None:
        return
