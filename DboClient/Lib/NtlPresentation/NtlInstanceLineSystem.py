# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceLineSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceLineSystem.cpp` (564 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlInstanceLineSystem import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)

def __init__(self):
    Init()

def __del__(self):
    Delete()

def new(size) -> "void* CNtlInstanceLineSystem.operator":
    NTL_FUNCTION(__FUNCTION__)

    NTL_RETURN(CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_LINE))

def delete(pObj) -> "void CNtlInstanceLineSystem.operator":
    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_LINE, pObj)

def Init(self) -> None:
    CNtlInstanceImVertexSystem.Init()

    m_pResourceLineSystem = None
    m_poolLineSystemVertex = None
    m_nPoolIndex = 0
    m_fCreateGapTime = 0.0
    m_nRoateSeed = 0

    m_uiMemoryUseSize += len(CNtlInstanceLineSystem)

def Delete(self) -> None:
    NTL_ARRAY_DELETE(m_poolLineSystemVertex)
    CNtlInstanceImVertexSystem.Delete()

def Reset(self) -> None:
    Delete()

def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not pResourceEffect or not pResourceComponentSystem:
        NTL_RETURN(False)

    CNtlInstanceImVertexSystem.Create(pResourceEffect, pResourceComponentSystem, matWorld)
    m_pResourceLineSystem = pResourceComponentSystem

    # Vertex Buffer 생성 (최대 라인의 개수 * 6)
    m_nVertexCount = m_pResourceLineSystem.m_EmitterStandard.m_nMaxCount * 6
    m_pVertices = NTL_NEW RwIm3DVertex[m_nVertexCount]
    NTL_ASSERTE(m_pVertices)
    if not m_pVertices:
        NTL_RETURN(False)
    ZeroMemory(m_pVertices, len(RwIm3DVertex) * m_nVertexCount)
    m_uiMemoryUseSize += len(RwIm3DVertex) * m_nVertexCount

    # Line Pool 생성
    m_poolLineSystemVertex = NTL_NEW SLineSystemVertex[m_pResourceLineSystem.m_EmitterStandard.m_nMaxCount]
    NTL_ASSERTE(m_poolLineSystemVertex)
    if not m_poolLineSystemVertex:
        NTL_RETURN(False)
    ZeroMemory(m_poolLineSystemVertex, len(SLineSystemVertex) * m_pResourceLineSystem.m_EmitterStandard.m_nMaxCount)
    m_uiMemoryUseSize += len(SLineSystemVertex) * m_pResourceLineSystem.m_EmitterStandard.m_nMaxCount


    # 텍스쳐 설정
    m_pCurrentTexture = m_pStandardTexture = CreateTexture(m_pResourceLineSystem.m_strTextureName)

    # 기본 Emitter 설정
    BuildEmitterStandard()

    m_nRoateSeed = rand()

    NTL_RETURN(True)

def BuildEmitterStandard(self) -> None:
    # Color 설정
    if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
        color: "RwRGBA" = None

        RwRGBAFromRwRGBAReal(color, m_pResourceLineSystem.m_EmitterPrtCol.prtStartCol)

        SetVertexColor(color)

def Update(self, fElapsedTime) -> "RwBool":
    CNtlInstanceImVertexSystem.Update(fElapsedTime)

    if not m_pResourceLineSystem:
        return False

    m_fLifeTime += fElapsedTime
    if m_bStart:
        if m_pResourceLineSystem.m_fStartTime < m_fLifeTime:
            m_bStart = False
            m_bReady = True
            m_bUpdate = True

            m_fLifeTime = fElapsedTime
        else:
            return True

    if m_bUpdate and m_pResourceLineSystem.m_bEternity == False and m_fLifeTime >= m_pResourceLineSystem.m_fLifeTime:
        Stop()

    if m_bReady:
        UpdateVertices(fElapsedTime)

        fDeltaTime = m_fLifeTime / m_pResourceLineSystem.m_fLifeTime

        # Color Action
        if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTCOLOR):
            UpdateColor(fDeltaTime)

        # Size Action
        if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
            UpdateSize(fDeltaTime)

        # Multi Texture Action
        if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
            UpdateMultiTexture(fElapsedTime)

        # Rotate Action
        if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
            UpdateRotate(fDeltaTime)

    if (m_bFinish or not m_bUpdate) and m_listLineSystemVertex.size() == 0:
        m_bReady = False

    return m_bReady

def Render(self) -> "RwBool":
    if not m_bReady or not m_bVisible or not m_pResourceLineSystem:
        return True

    if m_listLineSystemVertex.empty():
        return True

    # Vertex 들을 렌더링 한다.
    if m_pResourceLineSystem.m_EmitterStandard.m_bZBufferEnable == False:
        RwRenderStateSet( rwRENDERSTATEZTESTENABLE, False)

    BeginRenderState(m_pResourceLineSystem)

    if RwIm3DTransform(m_pVertices, m_listLineSystemVertex.size() * 6, m_matRender, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA|rwIM3D_VERTEXUV):
        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
        RwIm3DEnd()

    EndRenderState(m_pResourceLineSystem)

    if m_pResourceLineSystem.m_EmitterStandard.m_bZBufferEnable == False:
        RwRenderStateSet( rwRENDERSTATEZTESTENABLE, True)


    NTL_RETURN(True)

def UpdateVertices(self, fElapsedTime) -> None:
    NTL_FUNCTION(__FUNCTION__)

    if not m_pResourceLineSystem:
        NTL_RETURNVOID()

    m_fCreateGapTime += fElapsedTime

    # Gap Time이 지났으면 새로운 라인을 생성한다.
    fEmitterGap = m_pResourceLineSystem.m_EmitterStandard.m_fEmitterGap
    if CNtlInstanceEffect.GetLowSpecEnable():
        fEmitterGap *= 1.0 / CNtlInstanceEffect.GetLowSpecRatio()

    if m_fCreateGapTime >= fEmitterGap and m_bUpdate and not m_bFinish:
        for i in range(0, m_pResourceLineSystem.m_EmitterStandard.m_nEmitterCount):
            CreateLine()

        m_fCreateGapTime = 0.0

    nCount = 0
    it = m_listLineSystemVertex.begin()
    while it != m_listLineSystemVertex.end():
        pLineSystemVertex = (*it)
        if pLineSystemVertex:
            pLineSystemVertex.fLifeTime += fElapsedTime

            if pLineSystemVertex.fLifeTime < m_pResourceLineSystem.m_EmitterStandard.m_fLineLifeTime:
                # 끝점을 설정된 방향으로 이동 시킨다.
                pLineSystemVertex.vUpdatePoint += pLineSystemVertex.vDir * m_pResourceLineSystem.m_EmitterStandard.m_fVelocity * fElapsedTime

                # 라인이 길이가 정해진 길이보다 길어지면 StartPoint도 이동한다.
                if m_pResourceLineSystem.m_EmitterStandard.m_bMoveLine:
                    vLenth = pLineSystemVertex.vUpdatePoint - pLineSystemVertex.vStrartPoint

                    if RwV3dLength(vLenth) >= pLineSystemVertex.vLineSize.y:
                        pLineSystemVertex.vStrartPoint += pLineSystemVertex.vDir * m_pResourceLineSystem.m_EmitterStandard.m_fVelocity * fElapsedTime

                # Shake 옵션이 켜져있으면 랜덤으로 흔든다
                if m_pResourceLineSystem.m_EmitterStandard.m_bShake:
                    UpdateShake(pLineSystemVertex)

                # 정해진 두점을 가지고 Z축 빌보드 면을 생성한다.
                if m_pResourceLineSystem.m_EmitterStandard.m_bZBiilBoard:
                    UpdateZBillBoard(pLineSystemVertex)
                else:
                    UpdateNoneZBillBoard(pLineSystemVertex)


                # List에 있는 Vertex들을 Vertex Buffer에 넣는다.
                for i in range(0, 6):
                    m_pVertices[nCount += 1] = pLineSystemVertex.imVertices[i]

                it += 1
            else:  # Life Time이 지나면 리스트에서 제거한다.
                it = m_listLineSystemVertex.erase(it)


#
# 새로운 라인을 추가하여 List에 추가한다.
def CreateLine(self) -> None:
    if m_listLineSystemVertex.size() >= m_pResourceLineSystem.m_EmitterStandard.m_nMaxCount:
        return

    if m_nPoolIndex >= m_pResourceLineSystem.m_EmitterStandard.m_nMaxCount:
        m_nPoolIndex = 0

    # Emitter내의 위치를 결정한다.
    fRadian = NtlRandomNumber(0.0, (2.0 * rwPI))

    vStartPoint: "RwV3d" = None
    vDir: "RwV3d" = None

    if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGSPHERE):
        vStartPoint.x = RwCos(fRadian)
        vStartPoint.y = RwSin(fRadian)
        vStartPoint.z = 0.0

        matRot: "RwMatrix" = None
        RwMatrixSetIdentity(matRot)
        RwMatrixRotate(matRot, VEC_Y, NtlRandomNumber(0.0, 360.0), rwCOMBINEPOSTCONCAT)
        RwV3dTransformVector(vStartPoint, vStartPoint, matRot)

        RwV3dNormalize(vStartPoint, vStartPoint)
        vDir = vStartPoint

        vStartPoint.x = vStartPoint.x * m_pResourceLineSystem.m_EmitterSphere.m_vEmitterSize.x
        vStartPoint.y = vStartPoint.y * m_pResourceLineSystem.m_EmitterSphere.m_vEmitterSize.y
        vStartPoint.z = vStartPoint.z * m_pResourceLineSystem.m_EmitterSphere.m_vEmitterSize.z

    else:
        vStartPoint.x = RwCos(fRadian)
        vStartPoint.y = RwSin(fRadian)
        vStartPoint.z = 0.0

        # Line의 진행 방향을 결정한다.
        vDir = vStartPoint * m_pResourceLineSystem.m_EmitterStandard.m_fTargetRadius
        vDir.z = -1.0
        RwV3dNormalize(vDir, vDir)

    m_poolLineSystemVertex[m_nPoolIndex].vStrartPoint = vStartPoint * m_pResourceLineSystem.m_EmitterStandard.m_fEmitterRaduis
    m_poolLineSystemVertex[m_nPoolIndex].vUpdatePoint = m_poolLineSystemVertex[m_nPoolIndex].vStrartPoint

    m_poolLineSystemVertex[m_nPoolIndex].vDir = vDir

    # Emitter Bias를 설정한다.
    if m_pResourceLineSystem.m_EmitterStandard.m_fEmitterBias != 0.0:
        fEmitterBias = NtlRandomNumber(-(m_pResourceLineSystem.m_EmitterStandard.m_fEmitterBias), m_pResourceLineSystem.m_EmitterStandard.m_fEmitterBias)
        vDir = vDir * fEmitterBias
        m_poolLineSystemVertex[m_nPoolIndex].vStrartPoint += vDir

    # UV 설정
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[0].u = 0.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[0].v = 0.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[1].u = 1.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[1].v = 0.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[2].u = 1.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[2].v = 1.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[3].u = 0.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[3].v = 0.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[4].u = 1.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[4].v = 1.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[5].u = 0.0
    m_poolLineSystemVertex[m_nPoolIndex].imVertices[5].v = 1.0

    # Color 설정
    for i in range(0, 6):
        RwIm3DVertexSetRGBA(m_poolLineSystemVertex[m_nPoolIndex].imVertices[i], m_sColor.red, m_sColor.green, m_sColor.blue, m_sColor.alpha)

    # Size 설정
    if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        # Size Action이 설정되면 기본 Size는 무시된다. (Size Action의 z값은 사용하지 않는다.)
        m_poolLineSystemVertex[m_nPoolIndex].vLineSize.x = m_pResourceLineSystem.m_EmitterPrtSize.prtStartSize.x
        m_poolLineSystemVertex[m_nPoolIndex].vLineSize.y = m_pResourceLineSystem.m_EmitterPrtSize.prtStartSize.y
    else:
        m_poolLineSystemVertex[m_nPoolIndex].vLineSize = m_pResourceLineSystem.m_EmitterStandard.m_sizeLine

    m_poolLineSystemVertex[m_nPoolIndex].fLifeTime = 0.0

    m_listLineSystemVertex.push_back(m_poolLineSystemVertex[m_nPoolIndex])

    m_nPoolIndex += 1

def UpdateZBillBoard(self, pLineSystemVertex) -> None:
    if not pLineSystemVertex:
        return

    pViewPos = RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

    vAxisZ = pLineSystemVertex.vUpdatePoint - pLineSystemVertex.vStrartPoint
    if RwV3dLength(vAxisZ) == 0.0:
        return

    RwV3dNormalize(vAxisZ, vAxisZ)

    vAxisStartX = *pViewPos - pLineSystemVertex.vStrartPoint
    RwV3dNormalize(vAxisStartX, vAxisStartX)

    vAxisEndX = *pViewPos - pLineSystemVertex.vUpdatePoint
    RwV3dNormalize(vAxisEndX, vAxisEndX)

    vAxisStartY: "RwV3d" = None
    RwV3dCrossProduct(vAxisStartY, vAxisStartX, vAxisZ)
    RwV3dNormalize(vAxisStartY, vAxisStartY)

    vAxisEndY: "RwV3d" = None
    RwV3dCrossProduct(vAxisEndY, vAxisEndX, vAxisZ)
    RwV3dNormalize(vAxisEndY, vAxisEndY)

    CreatePlane(pLineSystemVertex, vAxisStartY, vAxisEndY)

def UpdateNoneZBillBoard(self, pLineSystemVertex) -> None:
    # ZBillBoard가 적용되지 않은 면을 생성한다.
    # 라인의 Dir 벡터와 라인위치와 원점과의 벡터를 외적한 벡터 방향으로 면을 늘린다.

    if not pLineSystemVertex:
        return

    # 진행 벡터
    vDir = pLineSystemVertex.vUpdatePoint - pLineSystemVertex.vStrartPoint
    if RwV3dLength(vDir) == 0.0:
        return

    RwV3dNormalize(vDir, vDir)

    # 원점과의 벡터
    vLinePos = pLineSystemVertex.vUpdatePoint
    vLinePos.z = m_pResourceLineSystem.m_vPosition.z

    vOrigin = vLinePos - m_pResourceLineSystem.m_vPosition
    RwV3dNormalize(vOrigin, vOrigin)

    # 두 벡터를 외적하여 면의 방향을 결정한다.
    vAxisWidth: "RwV3d" = None
    RwV3dCrossProduct(vAxisWidth, vDir, vOrigin)
    RwV3dNormalize(vAxisWidth, vAxisWidth)

    CreatePlane(pLineSystemVertex, vAxisWidth, vAxisWidth)


#
# 라인의 정보로 평면을 생성한다.
# \param pLineSystemVertex 정보를 가지고 있는 구조체의 포인터
# \param vStartAxis 시작점에서 구성될 평면의 벡터 (단위벡터)
# \param vEndAxis 끝점에서 구성될 편면의 벡터 (단위 벡터)
def CreatePlane(self, pLineSystemVertex, vStartAxis, vEndAxis) -> None:
    if not pLineSystemVertex:
        return

    vStartWidth = vStartAxis * pLineSystemVertex.vLineSize.x * 0.5
    vEndWidth = vEndAxis * pLineSystemVertex.vLineSize.x * 0.5

    pLineSystemVertex.imVertices[0].objVertex = pLineSystemVertex.vStrartPoint + vStartWidth
    pLineSystemVertex.imVertices[1].objVertex = pLineSystemVertex.vUpdatePoint + vEndWidth
    pLineSystemVertex.imVertices[2].objVertex = pLineSystemVertex.vUpdatePoint - vEndWidth

    pLineSystemVertex.imVertices[3].objVertex = pLineSystemVertex.imVertices[0].objVertex
    pLineSystemVertex.imVertices[4].objVertex = pLineSystemVertex.imVertices[2].objVertex
    pLineSystemVertex.imVertices[5].objVertex = pLineSystemVertex.vStrartPoint - vStartWidth

def UpdateShake(self, pLineSystemVertex) -> None:
    if not pLineSystemVertex:
        return

    fShakeRatio = NtlRandomNumber(0.0, m_pResourceLineSystem.m_EmitterStandard.m_fShakeBias)

    fShakeDir: "RwV3d" = None
    fShakeDir.x = NtlRandomNumber(-1.0, 1.0)
    fShakeDir.y = NtlRandomNumber(-1.0, 1.0)
    fShakeDir.z = NtlRandomNumber(-1.0, 1.0)
    RwV3dNormalize(fShakeDir, fShakeDir)

    fShakeDir = fShakeDir * fShakeRatio

    # 끝라인만 Shake를 적용한다.
    pLineSystemVertex.vUpdatePoint = pLineSystemVertex.vUpdatePoint + fShakeDir

def UpdateRotate(self, fDeltaTime) -> None:
    vRotate: "RwV3d" = None
    if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTIROTATE):
        RebuildMultiRotate(vRotate, m_nRoateSeed, fDeltaTime, m_pResourceLineSystem.m_EmitterPrtRotate, m_pResourceLineSystem.m_EmitterPrtMultiRotate)
    else:
        RebuildRotate(vRotate, m_nRoateSeed, fDeltaTime, m_pResourceLineSystem.m_EmitterPrtRotate)

    RwMatrixSetIdentity(m_matRotate)
    RwMatrixRotate(m_matRotate, VEC_X, vRotate.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(m_matRotate, VEC_Y, vRotate.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(m_matRotate, VEC_Z, vRotate.z, rwCOMBINEPOSTCONCAT)

    SetWorldMatrix(m_matWorld)

def UpdateColor(self, fDeltaTime) -> None:
    # 각각의 라인마다 Color를 Update한다.
    color: "RwRGBA" = None

    for each(SLineSystemVertex* pLineSystemVertex in m_listLineSystemVertex)
        fLineDeltaTime = pLineSystemVertex.fLifeTime / m_pResourceLineSystem.m_EmitterStandard.m_fLineLifeTime

        if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTICOLOR):
            RebuildMultiColor(color, m_nRandomSeed, fLineDeltaTime, m_pResourceLineSystem.m_EmitterPrtCol, m_pResourceLineSystem.m_EmitterPrtMultiCol)
        else:
            RebuildColor(color, m_nRandomSeed, fLineDeltaTime, m_pResourceLineSystem.m_EmitterPrtCol)

        for i in range(0, 6):
            RwIm3DVertexSetRGBA(pLineSystemVertex.imVertices[i], color.red, color.green, color.blue, color.alpha)
def UpdateSize(self, fDeltaTime) -> None:
    # 각각의 라인마다 Size를 Update한다.
    size: "RwV3d" = None

    for each(SLineSystemVertex* pLineSystemVertex in m_listLineSystemVertex)
        fLineDeltaTime = pLineSystemVertex.fLifeTime / m_pResourceLineSystem.m_EmitterStandard.m_fLineLifeTime

        if m_pResourceLineSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
            RebuildMultiSize(size, m_nRandomSeed, fLineDeltaTime, m_pResourceLineSystem.m_EmitterPrtSize, m_pResourceLineSystem.m_EmitterPrtMultiSize)
        else:
            RebuildSize(size, m_nRandomSeed, fLineDeltaTime, m_pResourceLineSystem.m_EmitterPrtSize)

        pLineSystemVertex.vLineSize.x = size.x
        pLineSystemVertex.vLineSize.y = size.y
