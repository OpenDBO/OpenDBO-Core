# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/ShoreLineCP.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/ShoreLineCP.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


dHEIGHT_GAP = (0.2)


CNtlPLObject = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldBrush = object  # forward declaration (python: "what is a forward declaration")


class CShoreLineCP:
    # public:  (we are all consenting adults here)
    def __init__(self, Pos): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_pCPUIObj: "CNtlPLObject" = None
    self.m_NmlFixed: "RwBool" = None
    self.m_Nml: "RwV3d" = None

    # public:  (we are all consenting adults here)
    def SetPosition(self, Pos) -> "VOID": ...
    def GetPosition(self) -> "RwV3d": ...
