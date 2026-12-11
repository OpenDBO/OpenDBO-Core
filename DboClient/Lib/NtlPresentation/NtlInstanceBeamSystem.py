# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceBeamSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceBeamSystem.cpp` (416 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceBeamSystem.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlinstancebeamsystem import *  # noqa: F403 (it is fine)

from ..ntleffectsystemfreelist import *  # noqa: F403 (it is fine)

from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)


RwImVertexIndex CNtlInstanceBeamSystem.indices[INDEX_COUNT] = [ 0, 1, 2, 0, 2, 3, 4, 5, 6, 4, 6, 7, 8, 9, 10, 8, 10, 11 ]

def new(size) -> "void* CNtlInstanceBeamSystem.operator":
    NTL_FUNCTION("CNtlInstanceBeamSystem::operator new")

    NTL_RETURN(CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_BEAM))

def delete(pObj) -> "void CNtlInstanceBeamSystem.operator":
    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_BEAM, pObj)

def __init__(self):
    Init()

def __del__(self):
    Delete()


#------------------------------------------------------------------
#	FuncName	: Init
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Init(self) -> None:
    CNtlInstanceComponentSystem.Init()

    m_pResourceBeamSystem = None

    m_pHeadSystem = None

    m_fStopTime = 0.
    m_vStartPoint.x = m_vStartPoint.y = m_vStartPoint.z = 0.
    m_vEndPoint.x = m_vEndPoint.y = m_vEndPoint.z = 0.

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Reset(self) -> None:
    Delete()

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Delete(self) -> None:
    CNtlInstanceImVertexSystem.Delete()

#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool":
    CNtlInstanceImVertexSystem.Create(pResourceEffect, pResourceComponentSystem, matWorld)

    m_pResourceBeamSystem = pResourceComponentSystem

    m_nVertexCount = VERTEX_COUNT
    m_pVertices = NTL_NEW RwIm3DVertex[m_nVertexCount]
    m_uiMemoryUseSize += len(RwIm3DVertex) * m_nVertexCount
    NTL_ASSERTE(m_pVertices)
    if not m_pVertices:
        return False
    ZeroMemory(m_pVertices, len(RwIm3DVertex) * m_nVertexCount)

    m_pCurrentTexture = m_pStandardTexture = CreateTexture(m_pResourceBeamSystem.m_strTextureName)

    BuildEmitterStandard(m_pResourceBeamSystem.m_EmitterStandard)

    return True


#------------------------------------------------------------------
#	FuncName	: Stop
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Stop(self) -> None:
    m_fStopTime = m_fLifeTime
    m_fFadeOutTime = 0.
    m_bUpdate = False

#------------------------------------------------------------------
#	FuncName	: BuildEmitterStandard
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def BuildEmitterStandard(self, pEmitterStandard) -> None:
    SetVertexUv()

    if m_pResourceBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        m_vImVertexSize = m_pResourceBeamSystem.m_EmitterPrtSize.prtStartSize
    else:
        m_vImVertexSize = pEmitterStandard.prtSize

    m_v3dFinishSize = m_vImVertexSize

    if m_pResourceBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        color = [ m_pResourceBeamSystem.m_EmitterPrtCol.prtStartCol.red,
        m_pResourceBeamSystem.m_EmitterPrtCol.prtStartCol.green,
        m_pResourceBeamSystem.m_EmitterPrtCol.prtStartCol.blue,
        m_pResourceBeamSystem.m_EmitterPrtCol.prtStartCol.alpha }
        SetVertexColor(color)
    else:
        SetVertexColor(pEmitterStandard.prtColor)


#------------------------------------------------------------------
#	FuncName	: SetVertexUv
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetVertexUv(self) -> None:
    RwIm3DVertexSetU(m_pVertices[0], 0.)
    RwIm3DVertexSetV(m_pVertices[0], 0.5)

    RwIm3DVertexSetU(m_pVertices[1], 0.)
    RwIm3DVertexSetV(m_pVertices[1], 0.)

    RwIm3DVertexSetU(m_pVertices[2], 0.5)
    RwIm3DVertexSetV(m_pVertices[2], 0.)

    RwIm3DVertexSetU(m_pVertices[3], 0.5)
    RwIm3DVertexSetV(m_pVertices[3], 0.5)

    RwIm3DVertexSetU(m_pVertices[4], 0.5)
    RwIm3DVertexSetV(m_pVertices[4], 1.0)

    RwIm3DVertexSetU(m_pVertices[5], 0.5)
    RwIm3DVertexSetV(m_pVertices[5], 0.)

    RwIm3DVertexSetU(m_pVertices[6], 1.)
    RwIm3DVertexSetV(m_pVertices[6], 0.)

    RwIm3DVertexSetU(m_pVertices[7], 1.)
    RwIm3DVertexSetV(m_pVertices[7], 1.)

    RwIm3DVertexSetU(m_pVertices[8], 0.)
    RwIm3DVertexSetV(m_pVertices[8], 1.)

    RwIm3DVertexSetU(m_pVertices[9], 0.)
    RwIm3DVertexSetV(m_pVertices[9], 0.5)

    RwIm3DVertexSetU(m_pVertices[10], 0.5)
    RwIm3DVertexSetV(m_pVertices[10], 0.5)

    RwIm3DVertexSetU(m_pVertices[11], 0.5)
    RwIm3DVertexSetV(m_pVertices[11], 1.)

#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsedTime) -> "RwBool":
    CNtlInstanceImVertexSystem.Update(fElapsedTime)

    m_fLifeTime += fElapsedTime
    if m_bStart:
        if m_pResourceBeamSystem.m_fStartTime < m_fLifeTime:
            m_bStart = False
            m_bReady = True
            m_bUpdate = True

            # 스타트가 되면 라이프 타임을 초기화 한다.
            m_fLifeTime = fElapsedTime
        else:
            return True

    if m_bUpdate and m_pResourceBeamSystem.m_bEternity == False and m_fLifeTime >= m_pResourceBeamSystem.m_fLifeTime:
        Stop()

    #if (m_bReady && m_bUpdate)
    if m_bReady:
        if m_pResourceBeamSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
            UpdateMultiTexture(fElapsedTime)

        if m_bUpdate:
            m_vEndPoint.z = m_fLifeTime * m_pResourceBeamSystem.m_EmitterStandard.fSpeed

        if m_pHeadSystem != None:
            matWorld: "RwMatrix" = None
            RwMatrixTranslate(matWorld, m_vEndPoint, rwCOMBINEREPLACE)

            m_pHeadSystem.SetAttachMatrix(matWorld)

        UpdateVertices()

    if not m_bUpdate:
        m_fFadeOutTime += fElapsedTime
        if m_pResourceBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFADEOUT):
            if m_fFadeOutTime < m_pResourceBeamSystem.m_EmitterPrtFadeOut.time:
                fDeltaTime = m_fFadeOutTime / m_pResourceBeamSystem.m_EmitterPrtFadeOut.time
                if m_pResourceBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
                    UpdateSize(fDeltaTime)
                if m_pResourceBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
                    UpdateColor(fDeltaTime)

                if m_pResourceBeamSystem.m_EmitterPrtFadeOut.follow:
                    m_vStartPoint.z = m_fStopTime * (m_fFadeOutTime * m_pResourceBeamSystem.m_EmitterStandard.fSpeed)
                    if m_pFadeOutSystem != None:
                        matWorld: "RwMatrix" = None
                        RwMatrixTranslate(matWorld, m_vStartPoint, rwCOMBINEREPLACE)

                        m_pFadeOutSystem.SetAttachMatrix(matWorld)
                UpdateVertices()
            else:
                if m_pFadeOutSystem != None:
                    m_pFadeOutSystem.Stop()

                m_bReady = False

        if m_pResourceBeamSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFINISH):
            m_bReady = UpdateFinish(fElapsedTime)

        else:
            m_bReady = False

    return m_bReady

#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    if not m_bReady or not m_bVisible:
        return True

    if RwIm3DTransform(m_pVertices, VERTEX_COUNT, None, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA|rwIM3D_VERTEXUV):
        BeginRenderState(m_pResourceBeamSystem)

        RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, indices, INDEX_COUNT)
        RwIm3DEnd()

        EndRenderState(m_pResourceBeamSystem)

    return True

#------------------------------------------------------------------
#	FuncName	: UpdateVertices
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateVertices(self) -> None:
    RwV3d vWorldStartPoint, vWorldEndPoint

    RwV3dTransformPoint(vWorldStartPoint, m_vStartPoint, m_matRender)
    RwV3dTransformPoint(vWorldEndPoint, m_vEndPoint, m_matRender)

    pFrame = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
    pMatrix = RwFrameGetMatrix(pFrame)

    vPos = *RwMatrixGetPos(pMatrix)
    vFront = *RwMatrixGetAt(pMatrix)

    RwV3d vBeamDir, vCameraDir, vUp, vRight, vBeamUp
    RwV3dSubMacro(vBeamDir, vWorldEndPoint, vWorldStartPoint)
    RwV3dSubMacro(vCameraDir, vPos, vWorldStartPoint)

    RwV3dCrossProduct(vBeamUp, vCameraDir, vBeamDir)
    RwV3dNormalize(vBeamUp, vBeamUp)
    RwV3dCrossProduct(vUp, vBeamUp, vFront)
    RwV3dCrossProduct(vRight, vUp, vFront)

    vRenderSize: "RwV3d" = None
    vRenderSize.x = RwV3dLength(RwMatrixGetRight(m_matRender)) * m_vImVertexSize.x
    vRenderSize.y = RwV3dLength(RwMatrixGetUp(m_matRender)) * m_vImVertexSize.y
    vRenderSize.z = RwV3dLength(RwMatrixGetAt(m_matRender)) * m_vImVertexSize.z


    m_pVertices[0].objVertex = vWorldStartPoint + vRight * vRenderSize.x + vUp * vRenderSize.x
    m_pVertices[1].objVertex = vWorldStartPoint + vRight * vRenderSize.x - vUp * vRenderSize.x
    m_pVertices[2].objVertex = vWorldStartPoint - vRight * vRenderSize.x - vUp * vRenderSize.x
    m_pVertices[3].objVertex = vWorldStartPoint - vRight * vRenderSize.x + vUp * vRenderSize.x
    m_pVertices[4].objVertex = vWorldStartPoint + vRight * vRenderSize.y

    m_pVertices[5].objVertex = vWorldEndPoint + vRight * vRenderSize.y
    m_pVertices[6].objVertex = vWorldEndPoint - vRight * vRenderSize.y
    m_pVertices[7].objVertex = vWorldStartPoint - vRight * vRenderSize.y
    m_pVertices[8].objVertex = vWorldEndPoint + vRight * vRenderSize.z + vUp * vRenderSize.z
    m_pVertices[9].objVertex = vWorldEndPoint + vRight * vRenderSize.z - vUp * vRenderSize.z
    m_pVertices[10].objVertex = vWorldEndPoint - vRight * vRenderSize.z - vUp * vRenderSize.z
    m_pVertices[11].objVertex = vWorldEndPoint - vRight * vRenderSize.z + vUp * vRenderSize.z

def UpdateFinish(self, fElapsedTime) -> "RwBool":
    if m_pResourceBeamSystem.m_EmitterPrtFinish.m_nFinishTypeFlag & FINISH_TYPE_ALPHA:
        UpdateFinishAlpha(m_pResourceBeamSystem.m_EmitterStandard.prtColor.alpha, fElapsedTime, m_pResourceBeamSystem.m_EmitterPrtFinish.m_fFinishTime)
    if m_pResourceBeamSystem.m_EmitterPrtFinish.m_nFinishTypeFlag & FINISH_TYPE_SIZE:
        m_vImVertexSize -= m_v3dFinishSize * (fElapsedTime / m_pResourceBeamSystem.m_EmitterPrtFinish.m_fFinishTime)
    if m_pResourceBeamSystem.m_EmitterPrtFinish.m_nFinishTypeFlag & FINISH_TYPE_FOLLOW:
        pass  # TODO(snake): port the rest of this
        # Beam의 Follow는 FadeOut Action을 사용한다. (기존과의 호환성을 위해)

    m_fFinishTime += fElapsedTime

    if m_fFinishTime >= m_pResourceBeamSystem.m_EmitterPrtFinish.m_fFinishTime:
        return False

    return True
