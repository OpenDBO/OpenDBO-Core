# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SM_GetRuleOutDoodad.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SM_GetRuleOutDoodad.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from isectormethod import *  # noqa: F403 (it is fine)

CNtlPLObjectProperty = object  # forward declaration (python: "what is a forward declaration")

class CSM_GetRuleOutDoodad_RetContainer:
    # public:  (we are all consenting adults here)
    class eRULEOUT_TYPE(IntEnum):
        eRULEOUT_TYPE_NONE = 0x0
        eRULEOUT_TYPE_UPPER = 0x1
        eRULEOUT_TYPE_LOWER = 0x2

    @dataclass  # was a struct
    class SSM_GetRuleOutDoodad:
        self.eRuleOutType: "RwUInt32" = None
        self.acName = [None] * 128  # was RwChar[128]
        self.vTranslation: "RwV3d" = None

    tRET_VEC = list
    tRET_VEC_ITER = tRET_VEC.iterator

    # protected:  (we are all consenting adults here)
    self.m_vecRet: "tRET_VEC" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Clear(self) -> None: ...
    def Copy(self, pRuleOutDoodad_RetContainer) -> None: ...
    def Push_Back(self, pRuleOutDoodad) -> None: ...
    def Push_Back(self, eRuleOutType, pName, pvTranslation) -> None: ...
    def Begin(self) -> "tRET_VEC_ITER":
        return m_vecRet.begin()
    def End(self) -> "tRET_VEC_ITER":
        return m_vecRet.end()

class CSM_GetRuleOutDoodad(ISectorMethod):
    # protected:  (we are all consenting adults here)
    self.m_RetContainer: "CSM_GetRuleOutDoodad_RetContainer" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def CheckSector(self, _pFileMemPos) -> "RwBool": ...
    def DestroySelfRetMap(self) -> "RwBool": ...
    def Analyze(self, _SectorIdx) -> "RwBool": ...
    def GetAnalysis(self) -> "VOID": ...
    def Execute(self, _SMETI) -> "RwBool": ...
    def Report(self) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    def GetSRTBBoxFromObjectProperty(self, pOutBox, pProperty, pScaling, pRotation, pTranslation) -> "RwBool": ...
    def CheckRuleOut(self, peRuleOutType, vPos, fUpper, fLower, pvHeightfield) -> "RwBool": ...
