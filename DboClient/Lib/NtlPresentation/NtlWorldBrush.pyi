# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrush.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrush.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


#//////////////////////////////////////////////////////////////////////////////////////////////////


CNtlWorldBrushController = object  # forward declaration (python: "what is a forward declaration")


#//////////////////////////////////////////////////////////////////////////////////////////////////


class CNtlWorldBrush:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_pController: "CNtlWorldBrushController" = None
    self.m_pUP: "VOID" = None

    # public:  (we are all consenting adults here)
    def GetController(self) -> "CNtlWorldBrushController":
        return m_pController
    def SetController(self, pController) -> None: ...
    def GetUP(self) -> "VOID":
        return m_pUP
    def SetUP(self, _pUP) -> "VOID":
        m_pUP = _pUP

    # public:  (we are all consenting adults here)
    def Render(self) -> None: ...
