# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/C2DAABB.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/C2DAABB.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


class C2DAABB:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_Min: "RwV2d" = None
    self.m_Max: "RwV2d" = None

    # public:  (we are all consenting adults here)
    def CollisionTest(self, _CompareAABB) -> "RwBool": ...
    def CollisionTest(self, _Pos) -> "RwBool": ...
    def SetNewMinMax(self, _Min, _Max) -> "VOID": ...
    def SetNewMinMax(self, _Pos) -> "VOID": ...
