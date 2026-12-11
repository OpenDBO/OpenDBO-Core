# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldLight_Box.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldLight_Box.cpp` (222 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlPLWorldLight_Box import *  # noqa: F403 (it is fine)

def __init__(self):
    for i in range(0, 6):
        m_Plane[i].Normalize()

    m_vScale.x = 1.0
    m_vScale.y = 1.0
    m_vScale.z = 1.0

    m_vRotate.x = 0.0
    m_vRotate.y = 0.0
    m_vRotate.z = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLWorldLight_Box::Create")

    pCreateParam = pParam

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

    if dGET_CUR_PALETTE() == ePM_WORLDLIGHT:
        m_pNtlPLObj = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "WORLD_LIGHT_BOX", pParam))
        DBO_ASSERT(m_pNtlPLObj, "Entity create failed.")

        m_pNtlPLObj.SetFadeEnable(False)

        RpNtlClumpSetData(m_pNtlPLObj.GetClump(), self)

    # #endif

    SetRotate(pCreateParam.vRotate)
    SetScaleVector(pCreateParam.vScale)

    SetPosition(pCreateParam.pPos)
    SetColor(pCreateParam.uiRed, pCreateParam.uiGreen, pCreateParam.uiBlue)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLWorldLight_Box::Destroy")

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

    *pclrfOut = m_clrfLight

    return True

def SetPosition(self, pvPos) -> None:
    CNtlPLWorldLight_Base.SetPosition(pvPos)
    CalcWorldLightBoxData()

def SetRotate(self, pvRot) -> None:
    m_vRotate = *pvRot

    CalcWorldLightBoxData()

def GetRotate(self) -> "RwV3d":
    return &m_vRotate

def SetScaleVector(self, pvScale) -> None:
    m_vScale = *pvScale

    CalcWorldLightBoxData()

    vHalfScale: "RwV3d" = None
    RwV3dScale(vHalfScale, m_vScale, 0.5)

    CNtlPLWorldLight_Base.SetRadius(RwV3dLength(vHalfScale))

def GetScaleVector(self) -> "RwV3d":
    return &m_vScale

def CalcWorldLightBoxData(self) -> None:
    matTemp: "RwMatrix" = None
    RwV3d vFront, vLeft, vUp

    RwMatrixRotate(matTemp, CNtlPLGlobal.m_vYAxisV3, m_vRotate.y, rwCOMBINEREPLACE)

    RwV3dTransformVector(vFront, CNtlPLGlobal.m_vZAxisV3, matTemp)
    RwV3dTransformVector(vLeft, CNtlPLGlobal.m_vXAxisV3, matTemp)

    RwMatrixRotate(matTemp, vLeft, m_vRotate.x, rwCOMBINEREPLACE)

    RwV3dTransformVector(vFront, vFront, matTemp)
    RwV3dTransformVector(vUp, CNtlPLGlobal.m_vYAxisV3, matTemp)

    RwMatrixScale(matTemp, m_vScale, rwCOMBINEREPLACE)
    RwMatrixRotate(matTemp, CNtlPLGlobal.m_vYAxisV3, m_vRotate.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matTemp, vLeft, m_vRotate.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matTemp, vFront, m_vRotate.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(matTemp, m_Sphere.center, rwCOMBINEPOSTCONCAT)

    vDir = [  # initializer list, now a list  # 0:Front 1:Back 2:Left 3:Right 4:Up 5:Down
        ,
        ,
        ,
        ,
        ,
        ,
        ]

    for i in range(0, 6):
        vTempPos: "RwV3d" = None
        vTempDir: "RwV3d" = None
        RwV3dTransformPoint(vTempPos, vDir[i], matTemp)

        RwV3dSubMacro(vTempDir, m_Sphere.center, vTempPos)
        RwV3dNormalize(vTempDir, vTempDir)
        m_Plane[i].PlaneFromPointNormal(vTempPos, vTempDir)

    # #ifdef dNTL_WORLD_TOOL_MODE
    if m_pNtlPLObj:
        m_pNtlPLObj.SetScale(m_vScale)
        m_pNtlPLObj.SetRotate(m_vRotate.x, m_vRotate.y, m_vRotate.z)
    # #endif

def IsIn(self, pvPos, pfOutDistance) -> "RwBool":
    if not CNtlPLWorldLight_Base.IsIn(pvPos, pfOutDistance):
        return False

    for i in range(0, 6):
        if RwV3dDotProduct(pvPos, m_Plane[i].GetNormal()) + m_Plane[i].GetConstant() < 0:
            return False
    return True

def SetVision(self, _Flag) -> None:
    # #ifdef dNTL_WORLD_TOOL_MODE

    if _Flag:
        if not m_pNtlPLObj:
            Param: "SPLEntityCreateParam" = None
            Param.pPos = m_Sphere.center

            m_pNtlPLObj = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "WORLD_LIGHT_BOX", Param))
            DBO_ASSERT(m_pNtlPLObj, "Entity create failed.")

            m_pNtlPLObj.SetFadeEnable(False)

            RpNtlClumpSetData(m_pNtlPLObj.GetClump(), self)

            m_pNtlPLObj.SetPosition(m_Sphere.center)
            m_pNtlPLObj.SetScale(m_vScale)
            m_pNtlPLObj.SetRotate(m_vRotate.x, m_vRotate.y, m_vRotate.z)
    else:
        if m_pNtlPLObj:
            GetSceneManager().DeleteEntity(m_pNtlPLObj)
            m_pNtlPLObj = None

    # #endif
