# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropNMapController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropNMapController.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ntlworldpropbasetemplate import *  # noqa: F403 (it is fine)


class CNtlWorldPropNMapController(CNtlWorldPropBaseTemplate):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def LoadPropImage(self, pTexName, IdxProp) -> "VOID": ...
    def AppendPropDat(self, PosTile, _PropDat) -> "VOID": ...
    def DeletePropDat(self, PosTile, _PropDat) -> "VOID": ...
    def SavePropImage(self, Width, Height, Depth, IdxProp, pIdxName) -> "VOID": ...
