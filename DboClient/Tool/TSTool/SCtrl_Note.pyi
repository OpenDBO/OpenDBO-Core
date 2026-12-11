# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl_Note.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl_Note.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SCtrl import *  # noqa: F403 (it is fine)


CTSView = object  # forward declaration (python: "what is a forward declaration")
CShape_Note = object  # forward declaration (python: "what is a forward declaration")


#
# CSCtrl_Note


class CSCtrl_Note(CSCtrl):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pShapeNote: "CShape_Note" = None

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

    def New(self, point) -> "CShape_Note": ...
