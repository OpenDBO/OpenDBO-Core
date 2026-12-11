# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlanet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlanet.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ntlplsun import *  # noqa: F403 (it is fine)


dNTLPL_PLANET_MAX_CNT = (3)
dNTLPL_PLANET_DEF_SCL = (100.0)
dNTLPL_PLANET_INT_SEC = (3.0)


sNTL_PLANET = object  # forward declaration (python: "what is a forward declaration")


class CNtlPLPlanet(CNtlPLSun):
    # public:  (we are all consenting adults here)
    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def AddPosition(self, _Pos) -> "VOID": ...
    def GetWorldPos(self, _MidPos, _Radius) -> "VOID": ...
    def GetRelativePos(self, _CurPos) -> "VOID": ...
    def SetRelativePos(self, _NewWorldPos) -> "VOID": ...
    def Pick(self) -> "RwBool": ...
    def Save(self, _pFile) -> "VOID": ...
    def Load(self, _pFile) -> "VOID": ...
    def Compare(self, _NtlPlanet) -> "RwBool": ...
    def GetTexName(self) -> "RwChar":
        ifreturn m_pTexture.name
        else return None
    def WasFadeOutDone(self) -> "RwBool": ...
