# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlanet.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlanet.cpp` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from rwplcore import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)

def new(size) -> "void* CNtlPLPlanet.operator":
    NTL_FUNCTION(__FUNCTION__)

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_SUN_PLANET))

def delete(pObj) -> "void CNtlPLPlanet.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_SUN_PLANET, pObj)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Save(self, _pFile) -> "VOID":
    pass  # TODO(snake): port the rest of this


def Load(self, _pFile) -> "VOID":
    pass  # TODO(snake): port the rest of this


def GetWorldPos(self, _MidPos, _Radius) -> "VOID":
    matRender = *RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))
    vPosCamera = *RwMatrixGetPos(matRender)

    _MidPos = vPosCamera + m_vPos
    _Radius = m_fScale

def AddPosition(self, _AddPos) -> "VOID":
    m_vPos += _AddPos
    SetPosition(m_vPos)

def GetRelativePos(self, _CurPos) -> "VOID":
    _CurPos = m_vPos

def SetRelativePos(self, _NewWorldPos) -> "VOID":
    matRender = *RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))
    vPosCamera = *RwMatrixGetPos(matRender)

    # get the direction vector for the extent between them
    SetPosition(&(_NewWorldPos - vPosCamera))

def Pick(self) -> "RwBool":
    MidPos: "RwV3d" = None
    Radius = 0
    LineFront: "RwLine" = None
    Sphere: "RwSphere" = None
    CenterDist: "RwReal" = None

    GetWorldPos(MidPos, Radius)
    Sphere.center = MidPos
    Sphere.radius = Radius

    ScreenPos: "RwV2d" = None
    ScreenPos.x = dGET_MOUSE().GetPosClicked().x
    ScreenPos.y = dGET_MOUSE().GetPosClicked().y

    cameraRay: "RwLine" = None
    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, cameraRay, ScreenPos)

    RwRayDir: "RwV3d" = None
    RwV3dSubMacro(RwRayDir, cameraRay.end, cameraRay.start)
    RwV3dNormalize(RwRayDir, RwRayDir)

    LineFront.start = cameraRay.start

    LineEndPos = LineFront.start
    RwV3dIncrementScaled(LineEndPos, RwRayDir, 10000.0)
    LineFront.end = LineEndPos

    if RtLineSphereIntersectionTest(LineFront, Sphere, CenterDist):
        return True

    return False

def Compare(self, _NtlPlanet) -> "RwBool":
    NtlPlanetProp: "sNTL_PLANET" = None
    NtlPlanetProp._RelativePos = m_vPos
    NtlPlanetProp._LensFlareExistence = m_pLensFlare ? 1 : 0
    NtlPlanetProp._Scale = m_fScale
    strcpy_s(NtlPlanetProp._TexName, 10, GetTexName())

    return NtlPlanetProp.Compare(_NtlPlanet)

def WasFadeOutDone(self) -> "RwBool":
    if m_bFading and not m_FadeColor.alpha:
        return True

    return False
