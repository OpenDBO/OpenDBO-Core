# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCollision.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCollision.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


import vector  # surely this is on PyPI
using list


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")


# #pragma pack(1)


@dataclass  # was a struct
class sCOLLISION_PARAM:
    # public:  (we are all consenting adults here)

    def __init__(self):
        .ZeroMemory(_Intersection, len(RpIntersection))
        _pNtlPLEntity = None
        _pAtomic = None
        _Dist = RwRealMAXVAL

    # public:  (we are all consenting adults here)

    self._Intersection: "RwV3d" = None
    self._Normal: "RwV3d" = None
    self._Dist: "RwReal" = None
    self._pAtomic: "RpAtomic" = None
    self._pNtlPLEntity: "CNtlPLEntity" = None

# Ntl PL Entity Collision Param
@dataclass  # was a struct
class sNPE_COLLISION_PARAM:
    # public:  (we are all consenting adults here)

    def __init__(self):
        _pAtomicCur = None
        _pNtlPLEntity = None

        _vecNPECollisionParam.reserve(2)

    def __del__(self):
        _vecNPECollisionParam.clear()

    # private:  (we are all consenting adults here)

    self._pAtomicCur: "RpAtomic" = None
    self._pAtomicCmp: "RpAtomic" = None

    # public:  (we are all consenting adults here)

    self._pNtlPLEntity: "CNtlPLEntity" = None
    self._vecNPECollisionParam: "vector<sCOLLISION_PARAM>" = None

    # public:  (we are all consenting adults here)
    def SetCurAtomic(self, pAtomic) -> None:
        _pAtomicCur = pAtomic
    def SetCmpAtomic(self, pAtomic) -> None:
        _pAtomicCmp = pAtomic
    def SetCollisionParam_CTChar2Poly(self, pIntersection, pRpCollisionTriangle, fDistance) -> None: ...


# #pragma pack()


class CNtlPLCollision:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def WorldIntersection4AtomicCB_CTChar2Poly(self, pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic": ...
    def WorldIntersection4AtomicCB_CTLine2Sphere(self, pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic": ...
    def WorldIntersection4AtomicTriCB_CTChar2Poly(self, pIntersection, pRpCollisionTriangle, fDistance, pData) -> "RpCollisionTriangle": ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Renderware intersection & Callback
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def NtlTestLineSphere(pvLineStart, pvLineEnd, pSphere) -> "RwBool": ...
def NtlTestSphereShpere(pSphereA, pSphereB) -> "RwBool": ...
