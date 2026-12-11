# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPlFog.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPlFog.cpp` (156 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLFog import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)
from NtlPLOptionManager import *  # noqa: F403 (it is fine)
from NtlDepthAtmosphere import *  # noqa: F403 (it is fine)

def Initialize(self) -> None:
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED)
    SetLayer(PLENTITY_LAYER_FOG)
    SetClassType(PLENTITY_FOG)

    m_eType = rwFOGTYPELINEAR

    m_RGBA.red = 200  # Reduced from 255 for softer red
    m_RGBA.green = 200  # Reduced from 255 for softer green
    m_RGBA.blue = 200  # Reduced from 255 for softer blue
    m_RGBA.alpha = 200  # Slightly reduced from 255 for a more translucent fog


    # Increased near plane to start fog further away
    m_Plane[0] = 150.0  # Changed from 10.0f to push fog further
    m_Plane[1] = 700.0  # Slightly increased from 456.0f for consistency

    m_bSwitch = True
    m_RestTime4Change = -999.0

def HandleEvents(self, pMsg) -> None:
    if CheckEventsWorldEffectChanged(pMsg):
        pNtlFieldProp = sNTL_FIELD_PROP(pMsg.pData)

        if m_RGBA.red == pNtlFieldProp._FogColor.red and m_RGBA.green == pNtlFieldProp._FogColor.green and m_RGBA.blue == pNtlFieldProp._FogColor.blue and int(m_Plane[0]) == int(pNtlFieldProp._FogCamPlane[0]) and int(m_Plane[1]) == int(pNtlFieldProp._FogCamPlane[1]):
            # Same fog properties, just ignore messages
            return
        else:
            # Increased transition time for smoother change (assuming dFOG_EFFECT_SWITCHING_TIME is 3.0f)
            m_RestTime4Change = dFOG_EFFECT_SWITCHING_TIME  # Suggest defining as 3.0f for smoother transitions

            m_FogRGBA4Change = pNtlFieldProp._FogColor
            m_FogPlanes[0] = pNtlFieldProp._FogCamPlane[0]
            m_FogPlanes[1] = pNtlFieldProp._FogCamPlane[1]

            m_FogRGBA4ChangeOld = m_RGBA
            m_FogPlanesOld[0] = m_Plane[0]
            m_FogPlanesOld[1] = m_Plane[1]

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLFog::Create")

    LinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED, 0)

    NTL_RETURN(True)

def Destroy(self) -> None:
    RwRenderStateSet(rwRENDERSTATEFOGENABLE, False)

    UnLinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED)

    return

def Update(self, fElapsed) -> "RwBool":
    if m_RestTime4Change >= 0.0:
        m_RestTime4Change -= g_GetElapsedTime()
        if m_RestTime4Change < 0:
            m_RestTime4Change = -999.0

            m_RGBA = m_FogRGBA4Change
            m_Plane[0] = m_FogPlanes[0]
            m_Plane[1] = m_FogPlanes[1]
        else:
            # Linear interpolation for smooth color and plane transitions
            m_RGBA.red = RpNtlWorldUInt8PropLerp(m_FogRGBA4ChangeOld.red, m_FogRGBA4Change.red, m_RestTime4Change, dFOG_EFFECT_SWITCHING_TIME)
            m_RGBA.green = RpNtlWorldUInt8PropLerp(m_FogRGBA4ChangeOld.green, m_FogRGBA4Change.green, m_RestTime4Change, dFOG_EFFECT_SWITCHING_TIME)
            m_RGBA.blue = RpNtlWorldUInt8PropLerp(m_FogRGBA4ChangeOld.blue, m_FogRGBA4Change.blue, m_RestTime4Change, dFOG_EFFECT_SWITCHING_TIME)
            m_Plane[0] = RpNtlWorldRealPropLerp(m_FogPlanesOld[0], m_FogPlanes[0], m_RestTime4Change, dFOG_EFFECT_SWITCHING_TIME)
            m_Plane[1] = RpNtlWorldRealPropLerp(m_FogPlanesOld[1], m_FogPlanes[1], m_RestTime4Change, dFOG_EFFECT_SWITCHING_TIME)

    # DN effect
    TFactor = -RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight & 0x000000ff)
    .CopyMemory(m_RGBA4DN, m_RGBA, len(RwRGBA))
    .API_PL_8BColorClamp(m_RGBA4DN.red, TFactor)
    .API_PL_8BColorClamp(m_RGBA4DN.green, TFactor)
    .API_PL_8BColorClamp(m_RGBA4DN.blue, TFactor)

    return True

def IsWorking(self) -> "RwBool":
    return m_bSwitch

def Switch(self) -> None:
    m_bSwitch = not m_bSwitch

def Render(self) -> "RwBool":
    # Adjusted near plane calculation to ensure fog starts further away
    fPlaneNear = m_Plane[0] - GetNtlPLOptionManager().GetTerrainFar() + dFOG_EFFECT_FAR
    fPlaneFar = dFOG_EFFECT_FAR

    # Ensure near plane is at least a reasonable distance from the camera
    fPlaneNear = CNtlPLGlobal.m_RwCamera.nearPlane + (fPlaneNear > dFOG_EFFECT_NEAR ? fPlaneNear : dFOG_EFFECT_NEAR)
    fPlaneFar = CNtlPLGlobal.m_RwCamera.nearPlane + (fPlaneFar < m_Plane[1] ? fPlaneFar : m_Plane[1])

    # Clamp to prevent fog from starting too close or extending too far
    CLAMP(fPlaneNear, dFOG_EFFECT_NEAR, m_Plane[0])
    CLAMP(fPlaneFar, dFOG_EFFECT_FAR, m_Plane[1])

    BegLinearFogRenderState(RWRGBALONG(m_RGBA4DN.red, m_RGBA4DN.green, m_RGBA4DN.blue, 155), fPlaneNear, fPlaneFar)

    if not m_bSwitch:
        EndLinearFogRenderState()
    # The depth atmosphere complements exactly the fog set here.
    NtlDepthAtmosphere.NoteFog(m_RGBA4DN.red, m_RGBA4DN.green, m_RGBA4DN.blue, fPlaneNear, fPlaneFar, m_bSwitch != False)
    return True
