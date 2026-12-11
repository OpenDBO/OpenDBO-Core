# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldLight_Base.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldLight_Base.cpp` (145 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlMath import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlPLWorldLight_Base import *  # noqa: F403 (it is fine)

def __init__(self):
    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED)
    # #else
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_NOTUPDATE | NTL_PLEFLAG_NOT_VISIBLE)
    # #endif

    SetLayer(PLENTITY_LAYER_NONE)
    SetClassType(PLENTITY_WORLD_LIGHT)

    m_Sphere.center.x = 0.0
    m_Sphere.center.y = 0.0
    m_Sphere.center.z = 0.0
    m_Sphere.radius = 0.0

    m_clrfLight.alpha = 1.0
    m_clrfLight.red = 1.0
    m_clrfLight.green = 1.0
    m_clrfLight.blue = 1.0

    # #ifdef dNTL_WORLD_TOOL_MODE
    m_pNtlPLObj = None
    # #endif

def __del__(self):
    # #ifdef dNTL_WORLD_TOOL_MODE
    if m_pNtlPLObj:
        GetSceneManager().DeleteEntity(m_pNtlPLObj)
        m_pNtlPLObj = None
    # #endif

def SetPosition(self, pvPos) -> None:
    m_Sphere.center = *pvPos

    # #ifdef dNTL_WORLD_TOOL_MODE
    if m_pNtlPLObj:
        m_pNtlPLObj.SetPosition(pvPos)
    # #endif

def GetPosition(self) -> "RwV3d":
    return m_Sphere.center

def SetRadius(self, fRadius) -> None:
    m_Sphere.radius = fRadius

def GetRadius(self) -> "RwReal":
    return m_Sphere.radius

def SetColor(self, uiRed, uiGreen, uiBlue) -> None:
    rgba: "RwRGBA" = None
    rgba.alpha = 255
    rgba.red = uiRed
    rgba.green = uiGreen
    rgba.blue = uiBlue

    RwRGBARealFromRwRGBA(m_clrfLight, rgba)

def GetColor(self) -> "RwRGBA":
    rgba: "RwRGBA" = None

    RwRGBAFromRwRGBAReal(rgba, m_clrfLight)

    return rgba

def SetColorf(self, fRed, fGreen, fBlue) -> None:
    m_clrfLight.red = fRed
    m_clrfLight.green = fGreen
    m_clrfLight.blue = fBlue

def GetColorf(self) -> "RwRGBAReal":
    return m_clrfLight

def IsIn(self, pvPos, pfOutDistance) -> "RwBool":
    return IsInSphere(pvPos, pfOutDistance)

def IsInSphere(self, pvPos, pfOutDistance) -> "RwBool":
    fDist = RwV3dLength(&(m_Sphere.center - *pvPos))
    if fDist > m_Sphere.radius:
        return False

    if pfOutDistance:
        *pfOutDistance = fDist

    return True

def SetProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldLight_Base::SetProperty")

    NTL_RETURN(True)

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldLight_Base::Render")

    NTL_RETURN(True)

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldLight_Base::Update")
    NTL_RETURN(True)
