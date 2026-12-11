# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldLight_Sphere.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldLight_Sphere.cpp` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlFieldColorManager import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Sphere import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldLight_Sphere::Create")

    pCreateParam = pParam

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

    if dGET_CUR_PALETTE() == ePM_WORLDLIGHT:
        m_pNtlPLObj = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "WORLD_LIGHT_SPHERE", pParam))
        DBO_ASSERT(m_pNtlPLObj, "Entity create failed.")

        m_pNtlPLObj.SetFadeEnable(False)

        RpNtlClumpSetData(m_pNtlPLObj.GetClump(), self)

    # #endif

    SetPosition(pCreateParam.pPos)
    SetRadius(pCreateParam.fRadius)
    SetColor(pCreateParam.uiRed, pCreateParam.uiGreen, pCreateParam.uiBlue)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLWorldLight_Sphere::Destroy")

    # #ifdef dNTL_WORLD_TOOL_MODE

    if m_pNtlPLObj:
        GetSceneManager().DeleteEntity(m_pNtlPLObj)
        m_pNtlPLObj = None

    # #endif

    NTL_RETURNVOID()

def GetWorldLightColorf(self, pvPos, pclrfOut, pUserData) -> "RwBool":
    fDist: "RwReal" = None
    if not IsIn(pvPos, fDist):
        return False
    pClrf = pUserData

    fDelta = fDist / m_Sphere.radius
    pclrfOut.red = m_clrfLight.red + (fDelta * (pClrf.red - m_clrfLight.red))
    pclrfOut.green = m_clrfLight.green + (fDelta * (pClrf.green - m_clrfLight.green))
    pclrfOut.blue = m_clrfLight.blue + (fDelta * (pClrf.blue - m_clrfLight.blue))

    CLAMP(pclrfOut.red, 0.0, 1.0)
    CLAMP(pclrfOut.green, 0.0, 1.0)
    CLAMP(pclrfOut.blue, 0.0, 1.0)

    return True

def SetRadius(self, fRadius) -> None:
    CNtlPLWorldLight_Base.SetRadius(fRadius)

    # #ifdef dNTL_WORLD_TOOL_MODE

    if m_pNtlPLObj:
        # Sphere Model이 지름이 1이기 때문에 연산해 주자.
        vScale: "RwV3d" = None
        vScale.x = vScale.y = vScale.z = fRadius * 2.0
        m_pNtlPLObj.SetScale(vScale)

    # #endif

def SetVision(self, _Flag) -> None:
    # #ifdef dNTL_WORLD_TOOL_MODE

    if _Flag:
        if not m_pNtlPLObj:
            Param: "SPLEntityCreateParam" = None
            Param.pPos = m_Sphere.center

            m_pNtlPLObj = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "WORLD_LIGHT_SPHERE", Param))
            DBO_ASSERT(m_pNtlPLObj, "Entity create failed.")

            m_pNtlPLObj.SetFadeEnable(False)

            RpNtlClumpSetData(m_pNtlPLObj.GetClump(), self)

            m_pNtlPLObj.SetPosition(m_Sphere.center)

            vScale: "RwV3d" = None
            vScale.x = vScale.y = vScale.z = GetRadius() * 2.0
            m_pNtlPLObj.SetScale(vScale)
    else:
        if m_pNtlPLObj:
            GetSceneManager().DeleteEntity(m_pNtlPLObj)
            m_pNtlPLObj = None

    # #endif
