# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEventLightObjectPalette.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEventLightObjectPalette.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

@dataclass  # was a struct
class SAttachBone:
    self.pNtlPLObject: "CNtlPLObject" = None
    self.strName: "str" = None
    self.fDistanceDelta: "RwReal" = None

class CUpdateEventLightObjectPalette:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def UpdateLightObjectPalette(self) -> None: ...
    def RenderLightObjectPalette(self) -> None: ...

    def DeleteLightObjectPaletteDummies(self) -> None: ...

    # private:  (we are all consenting adults here)
    list m_vecSelected
    self.m_vecAttachBoneList: "list" = None

    self.m_iTabAttachBone: "RwInt32" = None
