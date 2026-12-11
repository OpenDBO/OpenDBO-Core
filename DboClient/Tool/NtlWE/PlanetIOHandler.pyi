# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PlanetIOHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PlanetIOHandler.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlPLPlanet import *  # noqa: F403 (it is fine)


dNTLPL_PLANET_DIST2SKY_DEFAULT = (30.0)


class CPlanetIOHandler:
    # protected:  (we are all consenting adults here)
    self.m_pPlanetGroup = [None] * dNTLPL_PLANET_MAX_CNT  # was CNtlPLPlanet[dNTLPL_PLANET_MAX_CNT]
    self.m_pCurPlanet: "CNtlPLPlanet" = None
    self.m_CurPlanetIdx: "RwInt32" = None
    self.m_DistFromPos2Sky = [None] * dNTLPL_PLANET_MAX_CNT  # was RwReal[dNTLPL_PLANET_MAX_CNT]

    # protected:  (we are all consenting adults here)
    def GetDistPlanet2Sky(self, _pPlanet) -> "RwReal": ...
    def ForcePlanetPosFromCam2Sky(self, _pPlanet, _Dist) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Line2SkyAtomicTriCB(self, pIntersection, pCollTriangle, Distance, pData) -> "RpCollisionTriangle": ...

    def CreatePlanet(self, _IdxPlanet, _Param) -> "RwBool": ...
    def DestroyPlanet(self, _IdxPlanet) -> "RwBool": ...
    def DestroyAll(self) -> "VOID": ...

    def SetProp(self) -> "RwBool": ...
    def GetProp(self, _CurFieldIdx) -> "RwBool": ...
    def GetCurPlanetIdx(self) -> "RwInt32":
        return m_CurPlanetIdx
    def GetCurPlanet(self) -> "CNtlPLPlanet":
        return m_pCurPlanet
    def GetPlanet(self, iIndex) -> "CNtlPLPlanet":
        return m_pPlanetGroup[iIndex]

    def Update(self, _ElapsedTime) -> "VOID": ...
    def Render(self) -> "VOID": ...
    def RenderText(self, _pCharset, LenWindowWidth, LenWindowHeight) -> "VOID": ...
