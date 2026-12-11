# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDecal.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDecal.cpp` (1150 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)

# presentation
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlDecalManager import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)
from NtlDNController import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)


DECAL_VB_SMALL_SIZE = 1024
DECAL_VB_BIG_SIZE = 5120

g_InterZone: "RpIntersection" = None

const RwReal CNtlPLDecal.m_cfFadeTime = 0.2

def new(size) -> "void* CNtlPLDecal.operator":
    NTL_FUNCTION("CNtlPLDecal::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_DECAL))

def delete(pObj) -> "void CNtlPLDecal.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_DECAL, pObj)

def __init__(self):
    m_vPos = ZeroAxis
    m_vOriginPos = ZeroAxis
    m_vSize = ZeroAxis
    m_fIntersectionRadius = 3.0
    m_fScale = 1.0
    m_fVisibleSquaredDist = 1600.  #Camera占쏙옙占쏙옙 占쏙옙占싱댐옙 占신몌옙(40m)
    m_pTexture = None
    m_pCurrentTexture = None
    m_ppMultiTextures = None
    m_f2DRoateAngle = 0.0
    m_bVertexUpdate = True
    m_fRadiusWorldVertex = 0.0
    m_fYOffset = 0.01
    m_fDegree = 0.0
    m_uiFadeAlpha = 0
    m_fFadeGap = 0.0

    m_color.red = m_color.green = m_color.blue = m_color.alpha = 255
    m_colStart.red = m_colStart.green = m_colStart.blue = m_colStart.alpha = 255
    m_colEnd.red = m_colEnd.green = m_colEnd.blue = m_colEnd.alpha = 255
    m_fColorActionTime = 0.0

    m_fLifeTime = 10.0
    m_fTotalElapsedTime = 0.0
    m_fElapsedTime = 0.0
    m_fStartScale = 0.0
    m_fEndScale = 0.0
    m_fScaleActionTimeGap = 0.0
    m_fMultiTextureDeltaTime = 0.0
    m_fMultiColorDeltaTime = 0.0
    m_nCurrentTexture = 0
    m_nNextColorIndex = 0
    m_nNextSizeIndex = 0
    m_fMultiSizeDeltaTime = 0.0
    m_fPrevSize = 0.0
    m_fOrgRotateAngle = 0.0
    m_fRotateTimeGap = 0.0
    m_nMaxVertexCnt = 0
    m_uiMemoryUseSize = len(CNtlPLDecal)

    m_pIm3DBuffer = None
    m_eDecalType = DECAL_EFFECT

    m_bBlend = True
    m_blendSrc = rwBLENDSRCALPHA
    m_blendDest = rwBLENDONE
    m_nRenderVertexCnt = 0
    RwMatrixSetIdentity(m_matTexture)
    m_bFirstRotate = True
    m_eFadeStatus = FADE_STATUS_OUT

    ZeroMemory(m_EmitterPrtMultiCol, len(RpPrtAdvPrtMultiColorEmitter))
    ZeroMemory(m_EmitterMultiTextures, len(RpPrtAdvEmtPrtMultiTextures))
    ZeroMemory(m_EmitterPrtMultiSize, len(SNtlAdvMultiSizeEmitter))

    RwMatrixSetIdentity(m_matWorld)

    SetLayer(PLENTITY_LAYER_DECAL)
    SetClassType(PLENTITY_DECAL)
    SetMinimapLayer(NTL_PLEFLAG_MINIMAP_LAYER_ONE)
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_ATTACH)

def __del__(self):
    Destroy()

def Create(self, pParam=None*/) -> "RwBool":
    if pParam:
        pDecalParam = SPLDecalCreateParam(pParam)
        m_iNameLen = pDecalParam.nTexNameLen
        m_fScale = pDecalParam.fScale
        m_fStartScale = m_fScale
        m_vSize = pDecalParam.vSize
        m_fVisibleSquaredDist = pDecalParam.fVisibleSquaredDist
        m_rwWrapType = pDecalParam.rwWrapType
        m_fYOffset = pDecalParam.fYOffset
        m_eDecalType = pDecalParam.eDecalType

        if pDecalParam.pPos:
            m_vPos = *pDecalParam.pPos
        m_nFlagEffect = pDecalParam.nFlagEffect

        if strlen(pDecalParam.pTexName) > 0:
            m_pTexture = GetNtlResourceManager().LoadTexture(pDecalParam.pTexName, pDecalParam.pTexPath)
            if not m_pTexture:
                DBO_WARNING_MESSAGE("Texture load failed (non-fatal): " << pDecalParam.pTexName)

            if m_pTexture:
                RwTextureSetFilterMode(m_pTexture, rwFILTERLINEAR)
                RwTextureSetAddressing(m_pTexture, m_rwWrapType)

            m_pCurrentTexture = m_pTexture

    # 占쏙옙占쌔쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙
    m_pIm3DBuffer = CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_VERTEX_1024)
    m_nMaxVertexCnt = DECAL_VB_SMALL_SIZE
    m_uiMemoryUseSize += len(RwIm3DVertex) * 1024

    # 占쏙옙占쌜쏙옙 Fade 占쏙옙占승몌옙 체크占싼댐옙.
    if m_eDecalType == DECAL_EFFECT:
        m_eFadeStatus = FADE_STATUS_IN  # 占쏙옙占쏙옙트 占쏙옙칼占쏙옙 占쏙옙占쏙옙占쏙옙 Fade In占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
    else:
        if not IsVisble():
            m_eFadeStatus = FADE_STATUS_OUT
            m_uiFadeAlpha = 0
            color: "RwRGBA" = None
            color.red = color.green = color.blue = 255
            color.alpha = 0
            SetVertexColor(color)
        else:
            m_eFadeStatus = FADE_STATUS_IN

    return True

def Destroy(self) -> None:
    if m_pTexture:
        GetNtlResourceManager().UnLoadTexture(m_pTexture)
        m_pTexture = None

    if m_ppMultiTextures != None:
        for i in range(0, m_EmitterMultiTextures.numTextures):
            if m_ppMultiTextures[i] != None:
                CNtlPLResourceManager.GetInstance().UnLoadTexture(m_ppMultiTextures[i])
                m_ppMultiTextures[i] = None
        NTL_ARRAY_DELETE(m_ppMultiTextures)

    if m_EmitterMultiTextures.list != None:
        NTL_ARRAY_DELETE(m_EmitterMultiTextures.list)
        m_EmitterMultiTextures.list = None

    NTL_ARRAY_DELETE(m_EmitterPrtMultiCol.list)
    NTL_ARRAY_DELETE(m_EmitterPrtMultiSize.list)

    if m_pIm3DBuffer:
        if m_nMaxVertexCnt == DECAL_VB_SMALL_SIZE:
            CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_VERTEX_1024, m_pIm3DBuffer)
        elif m_nMaxVertexCnt == DECAL_VB_BIG_SIZE:
            CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_VERTEX_5120, m_pIm3DBuffer)


        m_pIm3DBuffer = None

def Update(self, fElapsed) -> "RwBool":
    m_fTotalElapsedTime += fElapsed
    if m_fTotalElapsedTime < 0.0:
        m_fTotalElapsedTime = 0.0

    m_fElapsedTime = fElapsed

    if not CNtlPLGlobal.m_bDecalRender:
        return True

    if not GetSceneManager().IsWorldReady():
        return True

    if not IsVisble():
        return True

    # 스케일 Action은 Vertex를 만들기 전에 적용해야 한다.
    if m_nFlagEffect & rpPRTADVEMITTERDATAFLAGMULTISIZE:
        UpdateMultiSize(m_fElapsedTime)
        m_bVertexUpdate = True
    elif m_nFlagEffect & rpPRTSTDEMITTERDATAFLAGPRTSIZE:
        UpdateScale(m_fElapsedTime)
        m_bVertexUpdate = True

    if m_bVertexUpdate:
        UpdateVertices()
        m_bVertexUpdate = False

    if (m_nFlagEffect & rpPRTSTDEMITTERDATAFLAGUVANIM) or (m_nFlagEffect & rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        UpdateUV()

    if m_nFlagEffect & rpPRTADVEMITTERDATAFLAGMULTICOLOR:
        UpdateMultiColor(m_fElapsedTime)
    elif m_nFlagEffect & rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
        UpdateColor(m_fElapsedTime)
    elif (m_nFlagEffect & E_FLAG_DECAL_DAYNIGHT) and CNtlDNController.GetInstance().IsDNEffectApplied():
        SetVertexColor(m_color)
    elif GetWeightAlpha() != 1.0:  # Weight Alpha가 적용되었을때
        SetVertexColor(m_color)

    # Fade In/Out
    if m_eFadeStatus == FADE_STATUS_IN_ING or m_eFadeStatus == FADE_STATUS_OUT_ING:
        UpdateFade(m_fElapsedTime)

    if m_nFlagEffect & rpPRTADVEMITTERDATAFLAGMULTITEXTURES:
        UpdateMultiTexture(m_fElapsedTime)

    return True

def Render(self) -> "RwBool":
    if not CNtlPLGlobal.m_bDecalRender:
        return False

    if not GetSceneManager().IsWorldReady():
        return False

    if not IsVisble():
        return False

    if m_nRenderVertexCnt <= 0:
        return False

    BeginEffectDecalSystemState(m_bBlend, m_blendSrc, m_blendDest)

    if m_pCurrentTexture:
        RwTextureSetAddressing(m_pCurrentTexture, rwTEXTUREADDRESSCLAMP)
        RwD3D9SetTexture(m_pCurrentTexture, 0)

    if RwIm3DTransform(m_pIm3DBuffer, m_nRenderVertexCnt, None, rwIM3D_VERTEXUV | rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
        RwIm3DEnd()

    #RwTextureSetAddressing(m_pCurrentTexture, rwTEXTUREADDRESSWRAP);

    EndEffectDecalSystemState(m_bBlend)

    return True

def SetProperty(self, pData) -> "RwBool":
    return True

def SetPosition(self, pPos) -> None:
    m_vPos = *pPos

    if m_eDecalType == DECAL_TERRAIN:
        vPos = m_vPos
        vPos.y = 0.0

        fSizeMax = (m_vSize.x > m_vSize.z) ? m_vSize.x : m_vSize.z
        fSizeMax *= m_fScale
        vDist = vPos - m_vOriginPos
        fDistance = RwV3dLength(vDist) + fSizeMax

        if fDistance >= m_fRadiusWorldVertex:
            m_bVertexUpdate = True
            return

    # Effect Decal�̰ų�, ���� Decal�̸鼭 ������ Vertex�� ������ ����� ������ UV�� ������Ʈ���ش�.
    UpdateUV()

# NOTE : �ܺο��� ȣ���Ҷ��� ����ϰ� Fade �ÿ��� ����ϸ� �ȵȴ�. (Fade�� ������� ���� Alpha��)
def SetAlpha(self, byAlpha) -> None:
    m_color.alpha = byAlpha

    SetVertexColor(m_color)

# NOTE : �ܺο��� ȣ���Ҷ��� ����ϰ� Fade �ÿ��� ����ϸ� �ȵȴ�. (Fade�� ������� ���� Alpha��)
def SetColor(self, byRed, byGreen, byBlue) -> None:
    m_color.red = byRed
    m_color.green = byGreen
    m_color.blue = byBlue

    SetVertexColor(m_color)

def SetScale(self, fScale) -> None:
    m_bVertexUpdate = True
    m_fScale = fScale

def SetScaleSize(self, fScale) -> None:
    m_vSize.x *= fScale
    m_vSize.z *= fScale

def SetSize(self, fXSize, fZSize) -> None:
    m_vSize.x = fXSize
    m_vSize.z = fZSize

def SetAlphaBlend(self, bBlend, srcBlend, destBlend) -> None:
    m_bBlend = bBlend
    m_blendSrc = srcBlend
    m_blendDest = destBlend

def UpdateVertices(self) -> "RwBool":
    m_nRenderVertexCnt = 0

    if m_nFlagEffect & E_FLAG_DECAL_WATER:
        GetWaterDecalVertex()  # 물 위에 그려지는 Decal을 계산한다.
    elif m_nFlagEffect & E_FLAG_DECAL_RENDER_WORLD:
        # World의 Decal 계산
        pWorldEntity = CNtlPLVisualManager( GetSceneManager() ).GetWorld()
        if not pWorldEntity:
            return False

        # Decal 占쏙옙占쌤븝옙 占쏙옙占쏙옙.
        if not GetNtlWorldSpace(m_vPos, None, None):
            vResutSize = m_vSize * m_fScale

            bResult = pWorldEntity.GetWorldDecal(m_vPos, vResutSize, m_nMaxVertexCnt, m_nRenderVertexCnt, m_fRadiusWorldVertex, m_pIm3DBuffer, m_fYOffset)
            if not bResult:
                # ���۰� �۾Ƽ� �� ������ ��쿡�� ū ���۷� �����Ѵ�.
                if m_nRenderVertexCnt >= m_nMaxVertexCnt and m_nMaxVertexCnt == DECAL_VB_SMALL_SIZE:
                    ChangeBigVB()
                    bResult = pWorldEntity.GetWorldDecal(m_vPos, vResutSize, m_nMaxVertexCnt, m_nRenderVertexCnt, m_fRadiusWorldVertex, m_pIm3DBuffer, m_fYOffset)
                    if not bResult:
                        return False
                else:
                    return False

            # 생성된 Vertex의 중점과 반지름 계산
            m_vOriginPos = m_vPos
            m_vOriginPos.y = 0.0

            m_fRadiusWorldVertex *= 0.6

    if m_nFlagEffect & E_FLAG_DECAL_RENDER_OBJECT:
        # 오브젝트들의 Decal 계산
        GetObjectDecalVertex()

    SetVertexColor(m_color)
    UpdateUV()

    return True

def GetWaterDecalVertex(self) -> "RwBool":
    fWaterHeight = GetSceneManager().GetWorldWaterHeight(m_vPos)
    if fWaterHeight < -998.0:  # 占쏙옙占쏙옙 占싣니몌옙 -999.0f 占쏙옙 占쏙옙占쏙옙占싼댐옙.
        return False


    fXHalfSize = m_vSize.x * m_fScale * 0.5
    fZHalfSize = m_vSize.z * m_fScale * 0.5
    vPos = [None] * 4  # was RwV3d[4]
    vPos[0].x = m_vPos.x + fXHalfSize
    vPos[0].z = m_vPos.z + fZHalfSize
    vPos[1].x = m_vPos.x - fXHalfSize
    vPos[1].z = m_vPos.z + fZHalfSize
    vPos[2].x = m_vPos.x + fXHalfSize
    vPos[2].z = m_vPos.z - fZHalfSize
    vPos[3].x = m_vPos.x - fXHalfSize
    vPos[3].z = m_vPos.z - fZHalfSize
    for i in range(0, 4):
        vPos[i].y = fWaterHeight + m_fYOffset

    m_pIm3DBuffer[m_nRenderVertexCnt += 1].objVertex = vPos[0]
    m_pIm3DBuffer[m_nRenderVertexCnt += 1].objVertex = vPos[2]
    m_pIm3DBuffer[m_nRenderVertexCnt += 1].objVertex = vPos[3]

    m_pIm3DBuffer[m_nRenderVertexCnt += 1].objVertex = vPos[0]
    m_pIm3DBuffer[m_nRenderVertexCnt += 1].objVertex = vPos[3]
    m_pIm3DBuffer[m_nRenderVertexCnt += 1].objVertex = vPos[1]

    return True

def SetVertexColor(self, color) -> None:
    for i in range(0, m_nRenderVertexCnt):
        # Day and Night占쏙옙 占쏙옙占쏙옙占쏙옙 占쌨댐옙 占시뤄옙占쌓곤옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌨는댐옙.
        if m_nFlagEffect & E_FLAG_DECAL_DAYNIGHT:
            colDayNight = color
            colDayNight.red -= GetRValue(dGET_WORLD_PARAM().ClrDayAndNight)
            colDayNight.green -= GetGValue(dGET_WORLD_PARAM().ClrDayAndNight)
            colDayNight.blue -= GetBValue(dGET_WORLD_PARAM().ClrDayAndNight)
            colDayNight.alpha = (colDayNight.alpha * GetWeightAlpha())

            RwIm3DVertexSetRGBA(m_pIm3DBuffer[i], colDayNight.red, colDayNight.green, colDayNight.blue, color.alpha)
        else:
            RwIm3DVertexSetRGBA(m_pIm3DBuffer[i], color.red, color.green, color.blue, (color.alpha * GetWeightAlpha()))

def UpdateUV(self) -> None:
    if m_nRenderVertexCnt <= 0:
        return

    # 중심점과의 거리를 계산해서 UV를 계산한다.
    RwReal fU, fV
    v3dPos = m_vPos
    v3dPos.y = 0.0
    v2dRealSize: "RwV2d" = None

    v2dRealSize.x = m_vSize.x * m_fScale
    v2dRealSize.y = m_vSize.z * m_fScale

    for i in range(0, m_nRenderVertexCnt):
        pVertex = m_pIm3DBuffer[i]
        pVertex.objVertex.y = 0.0
        vDist = pVertex.objVertex - v3dPos

        fU = 0.5 - (vDist.x / v2dRealSize.x)
        fV = 0.5 - (vDist.z / v2dRealSize.y)

        m_pIm3DBuffer[i].u = fU
        m_pIm3DBuffer[i].v = fV

    RwMatrixSetIdentity(m_matTexture)

    # Rotate 占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙. (Rotate Action占쏙옙占쏙옙 Matrix占쏙옙占쏙옙 Rotate)
    RwMatrixRotate(m_matTexture, ZAxis, m_fDegree, rwCOMBINEPOSTCONCAT)

    # 占쏙옙占쏙옙 占쏙옙占시듸옙 UV 占쏙옙치占쏙옙占쏙옙 Rotate Action占쏙옙 占쏙옙占쏙옙占싼댐옙.
    if m_nFlagEffect & rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
        UpdateRoate(m_fTotalElapsedTime)

    if m_nFlagEffect & rpPRTSTDEMITTERDATAFLAGUVANIM:
        UpdateUVAnim(m_fElapsedTime)

    SetTextureMatrix(m_pIm3DBuffer, m_nRenderVertexCnt, m_matTexture)

def CalcIntersectionZone(pPos, fIntersectionRadius, fHeightRatio=1.) -> None:
    v3Box: "RwV3d" = None

    v3Box.x = v3Box.y = v3Box.z = fIntersectionRadius
    v3Box.y = v3Box.y * fHeightRatio

    g_InterZone.type = rpINTERSECTBOX

    g_InterZone.t.box.sup = *pPos + v3Box
    g_InterZone.t.box.sup.y = pPos.y + 1.0
    g_InterZone.t.box.inf = *pPos - v3Box

static RpCollisionTriangle *
def ShadowRenderAtomicObjectTriangleCB(__RWUNUSED__, collTriangle, __RWUNUSED__, data):
    pDecalParam = data

    nBuffCnt = *(pDecalParam.pBufferCnt)

    # 占쌍댐옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Vertex占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십곤옙 캔占쏙옙占싼댐옙.
    if nBuffCnt + 2 >= pDecalParam.nMaxVertextCnt:
        return collTriangle

    pImv = pDecalParam.pVertices + nBuffCnt

    RwV3d v0, v1
    RwV3dSubMacro(v0, collTriangle.vertices[1], collTriangle.vertices[0])
    RwV3dSubMacro(v1, collTriangle.vertices[2], collTriangle.vertices[0])
    RwV3dCrossProduct(pImv.objNormal, v0, v1)
    RwV3dNormalize(pImv.objNormal, pImv.objNormal)

    if 0.0 < RwV3dDotProduct(pImv.objNormal, CNtlPLGlobal.m_vYAxisV3):
        for i in range(0, 3):
            RwIm3DVertexSetPos(pImv[i], collTriangle.vertices[i].x, collTriangle.vertices[i].y, collTriangle.vertices[i].z)
            RwV3dTransformPoint(pImv[i].objVertex, pImv[i].objVertex, pDecalParam.matAtomicTrans)

        *(pDecalParam.pBufferCnt) += 3

    # 	DecalCallbackParam *pDecalParam = (DecalCallbackParam*) data;
    #
    # 	RwInt32 nBuffCnt = *(pDecalParam->pBufferCnt);
    #
    # 	// 占쌍댐옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Vertex占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십곤옙 캔占쏙옙占싼댐옙.
    # 	if(nBuffCnt + 2 >= pDecalParam->nMaxVertextCnt)
    # 		return collTriangle;
    #
    # 	RwIm3DVertex *pImv = pDecalParam->pVertices + nBuffCnt;
    #
    # 	RwV3d vIn[3];
    #
    # 	vIn[0] = *(collTriangle->vertices[0]);
    # 	vIn[1] = *(collTriangle->vertices[1]);
    # 	vIn[2] = *(collTriangle->vertices[2]);
    #
    # 	RwV3dTransformPoints(&vIn[0], &vIn[0], 3, pDecalParam->matAtomicTrans);
    #
    # 	RwIm3DVertexSetPos(pImv, vIn[0].x, vIn[0].y, vIn[0].z);
    # 	RwIm3DVertexSetPos(pImv+1, vIn[1].x, vIn[1].y, vIn[1].z);
    # 	RwIm3DVertexSetPos(pImv+2, vIn[2].x, vIn[2].y, vIn[2].z);
    #
    # 	*(pDecalParam->pBufferCnt) += 3;

    return collTriangle

def ShadowRenderAtomicCB(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pPLEntity = CNtlPLEntity( RpNtlAtomicGetData(pAtomic) )
    if pPLEntity and pPLEntity.GetClassType() == PLENTITY_OBJECT:
        if (RpNtlAtomicGetFlag(pAtomic) & NTL_DECAL_VISIBLE) and not (RpNtlAtomicGetFlag(pAtomic) & NTL_NOT_VISIBLE) and pPLEntity.IsVisible():
            pFrame = RpAtomicGetFrame(pAtomic)
            pMatrix = RwFrameGetLTM(pFrame)

            pMatInvLtm = RwMatrixCreate()

            RwMatrixInvert(pMatInvLtm, pMatrix)

            param = pData

            vModelPos: "RwV3d" = None
            RwV3dTransformPoint(vModelPos, param.vPos, pMatInvLtm)

            CalcIntersectionZone(vModelPos, param.fIntersectionRadius, 1.0)


            #CNtlMath::MathRwV3dAssign(&param->vPos, -vModelPos.x+param->fScale/2.0f, -vModelPos.y, -vModelPos.z+param->fScale/2.0f);

            pMatAtomicLtm = RwMatrixCreate()
            RwMatrixTransform(pMatAtomicLtm, pMatrix, rwCOMBINEREPLACE)
            pMatAtomicLtm.pos.y += param.fYOffset
            param.matAtomicTrans = pMatAtomicLtm

            RpCollisionGeometryForAllIntersections(RpAtomicGetGeometry(pAtomic), g_InterZone, ShadowRenderAtomicObjectTriangleCB, param)

            RwMatrixDestroy(pMatInvLtm)
            RwMatrixDestroy(pMatAtomicLtm)

    return pAtomic

def GetObjectDecalVertex(self) -> None:
    if not CNtlPLGlobal.m_pRpWorld:
        return

    # decal 占쏙옙占싹깍옙

    param: "DecalCallbackParam" = None
    param.vPos = m_vPos
    param.pBufferCnt = (RwInt32*)&m_nRenderVertexCnt  #/< 현재까지 생성된 Vertex 버퍼의 다음부터 담는다.
    param.pVertices = m_pIm3DBuffer
    param.fIntersectionRadius = max(m_vSize.x, m_vSize.z) * m_fScale * 0.5
    param.fScale = m_fScale
    param.nMaxVertextCnt = m_nMaxVertexCnt
    param.fYOffset = m_fYOffset

    g_InterZone.t.point = m_vPos

    InterZone: "RpIntersection" = None
    InterZone.type = rpINTERSECTSPHERE
    InterZone.t.sphere.center = m_vPos
    InterZone.t.sphere.radius = param.fIntersectionRadius

    RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, InterZone, ShadowRenderAtomicCB, (void *) param)

    # ���۰� �۾Ƽ� �� ���� ���ϴ� ��쿡�� ū ���۷� �����Ѵ�.
    if m_nMaxVertexCnt == DECAL_VB_SMALL_SIZE and m_nRenderVertexCnt > 1020:
        ChangeBigVB()

def ChangeBigVB(self) -> None:
    pNewVB = CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_VERTEX_5120)
    ZeroMemory(pNewVB, len(RwIm3DVertex*) * DECAL_VB_BIG_SIZE)
    m_uiMemoryUseSize += len(RwIm3DVertex) * 5120

    memcpy_s(pNewVB, len(RwIm3DVertex*) * DECAL_VB_BIG_SIZE, m_pIm3DBuffer, len(RwIm3DVertex*) * DECAL_VB_SMALL_SIZE)

    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_VERTEX_1024, m_pIm3DBuffer)
    m_uiMemoryUseSize -= len(RwIm3DVertex) * 1024
    m_pIm3DBuffer = pNewVB
    m_nMaxVertexCnt = DECAL_VB_BIG_SIZE

def IsVisble(self) -> "RwBool":
    fMaxSize = (m_vSize.x > m_vSize.y) ? m_vSize.x * m_fScale : m_vSize.y * m_fScale
    sphere: "RwSphere" = None
    sphere.center = m_vPos
    sphere.radius = fMaxSize

    ret = RwCameraFrustumTestSphere(CNtlPLGlobal.m_RwCamera, sphere)
    if ret == rwSPHEREOUTSIDE:
        return False
    else:
        fCameraDist: "RwReal" = None
        vDist = sphere.center - RwCameraGetFrame(CNtlPLGlobal.m_RwCamera).modelling.pos
        fCameraDist = CNtlMath.MathRwV3dSquaredLength(vDist)
        if fCameraDist > m_fVisibleSquaredDist:
            if m_eFadeStatus == FADE_STATUS_IN or m_eFadeStatus == FADE_STATUS_IN_ING:
                m_eFadeStatus = FADE_STATUS_OUT_ING
                m_uiFadeAlpha = m_color.alpha
                m_fFadeGap = m_uiFadeAlpha / m_cfFadeTime
                return True
            elif m_eFadeStatus == FADE_STATUS_OUT_ING:
                return True
            else:
                return False
        else:
            if m_eFadeStatus == FADE_STATUS_OUT or m_eFadeStatus == FADE_STATUS_OUT_ING:
                m_uiFadeAlpha = 0
                m_fFadeGap = 255.0 / m_cfFadeTime
                m_eFadeStatus = FADE_STATUS_IN_ING

    return True

def UpdateRoate(self, fElapsedTime) -> None:
    fElapsedAngle = m_f2DRoateAngle * fElapsedTime
    SetRotate(fElapsedAngle)

def SetTextureMatrix(self, pVertices, nVertCnt, pMatrix) -> None:
    if not pVertices or not pMatrix or nVertCnt <= 0:
        return

    #
    # | rx ry - | (right)
    # | ux uy - | (up)
    # | -  -  - | (at)
    # | px py - | (pos)
    #
    # u' = rx * u + ux * v + px
    # v' = ry * u + uy * v + py

    pvRight = RwMatrixGetRight(pMatrix)
    pvUp = RwMatrixGetUp(pMatrix)
    pvPos = RwMatrixGetPos(pMatrix)

    for i in range(0, nVertCnt):

        # Texture占쏙옙 占쏙옙占쏙옙(0,0)占쏙옙 占쏙옙占싹댐옙 占쏙옙占쏙옙(0.5, 0.5)占쏙옙 占쏙옙占쏙옙 占쌕몌옙占쏙옙 占쏙옙占쏙옙占쏙옙, uv占쏙옙표占쏙옙 0.5占쏙옙占쏙옙 占쏙옙占쏙옙占쌔댐옙.
        # 하지만 계산은 원래 원점(0,0)을 기준으로 해야 하기 때문에, 계산전에는 다시 0.5씩을 빼준다.
        # 占쏙옙占쏙옙) 占싱뤄옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌔쏙옙占식곤옙 占쏙옙占쏙옙占쏙옙占쏙옙(0, 0)占쏙옙占쏙옙 회占쏙옙占싼댐옙.
        # Note: 원래 값을 따로 보관하고 결과값을 사용해도 되지만, 메모리를 아끼기 위해 그냥 계산한다.
        pVertices[i].u -= 0.5
        pVertices[i].v -= 0.5

        fU = pvRight.x * pVertices[i].u + pvUp.x * pVertices[i].v + pvPos.x
        fV = pvRight.y * pVertices[i].u + pvUp.y * pVertices[i].v + pvPos.y

        pVertices[i].u = fU + 0.5
        pVertices[i].v = fV + 0.5


def Set2DRoateAction(self, fAngle, fTimeGap=1.0 */) -> None:
    if fTimeGap == 0.0:
        return

    m_nFlagEffect |= rpPRTSTDEMITTERDATAFLAGPRT2DROTATE

    m_f2DRoateAngle = fAngle / fTimeGap

    m_fOrgRotateAngle = fAngle
    m_fRotateTimeGap = fTimeGap

def SetColorAction(self, colStart, colEnd, fTimeGap) -> None:
    if fTimeGap == 0.0:
        return

    m_nFlagEffect |= rpPRTSTDEMITTERDATAFLAGPRTCOLOR

    m_colStart = colStart
    m_colEnd = colEnd
    m_fColorActionTime = fTimeGap

def UpdateColor(self, fElapsedTime) -> None:
    fDeltaTime = fmod(m_fTotalElapsedTime, m_fColorActionTime) / m_fColorActionTime
    odd = (m_fTotalElapsedTime / m_fColorActionTime) % 2

    color: "RwRGBA" = None
    if odd == 0:  # 占쏙옙占쏙옙占쏙옙占쏙옙 짝占쏙옙占싱몌옙 end占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
        color = CNtlMath.Interpolation(m_colStart, m_colEnd, fDeltaTime)
    else:  # 占쏙옙占쏙옙占쏙옙占쏙옙 홀占쏙옙占싱몌옙 start 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
        color = CNtlMath.Interpolation(m_colEnd, m_colStart, fDeltaTime)

    SetVertexColor(color)

def UpdateScale(self, fElapsedTime) -> None:
    fDeltaTime = fmod(m_fTotalElapsedTime, m_fScaleActionTimeGap) / m_fScaleActionTimeGap
    odd = (m_fTotalElapsedTime / m_fScaleActionTimeGap) % 2

    fScale = 1.0
    if odd == 0:
        fScale = m_fStartScale + (m_fEndScale - m_fStartScale) * fDeltaTime
    else:
        fScale = m_fEndScale + (m_fStartScale - m_fEndScale) * fDeltaTime

    SetScale(fScale)

def SetSizeAction(self, fStartScale, fEndScale, fTimeGap) -> None:
    if fTimeGap == 0.0:
        return

    m_nFlagEffect |= rpPRTSTDEMITTERDATAFLAGPRTSIZE

    m_fStartScale = fStartScale
    m_fEndScale = fEndScale
    m_fScaleActionTimeGap = fTimeGap

def SetUVAnimAction(self, emitterUVAnim) -> None:
    m_nFlagEffect |= rpPRTSTDEMITTERDATAFLAGUVANIM

    m_EmitterPrtUVAnim = emitterUVAnim
    m_EmitterPrtUVAnim.vDir.y = emitterUVAnim.vDir.z
    m_EmitterPrtUVAnim.vDir.z = 0.0
    RwV3dNormalize(m_EmitterPrtUVAnim.vDir, m_EmitterPrtUVAnim.vDir)

def SetMultiTextureAction(self, emitterMultiTexture) -> None:
    if emitterMultiTexture.numTextures <= 0:
        return

    m_nFlagEffect |= rpPRTADVEMITTERDATAFLAGMULTITEXTURES

    memcpy(m_EmitterMultiTextures, emitterMultiTexture, len(RpPrtAdvEmtPrtMultiTextures))
    if m_EmitterMultiTextures.numTextures > 0:
        m_EmitterMultiTextures.list = NTL_NEW RpPrtAdvEmtPrtTextureItem[m_EmitterMultiTextures.numTextures]
        m_uiMemoryUseSize += len(RpPrtAdvEmtPrtTextureItem) * m_EmitterMultiTextures.numTextures
        for i in range(0, m_EmitterMultiTextures.numTextures):
            m_EmitterMultiTextures.list[i].time = emitterMultiTexture.list[i].time
            m_EmitterMultiTextures.list[i].timeBias = emitterMultiTexture.list[i].timeBias
            m_EmitterMultiTextures.list[i].strTexture = m_EmitterMultiTextures.list[i].strTexture.c_str()

    m_ppMultiTextures = NTL_NEW RwTexture*[emitterMultiTexture.numTextures]
    m_uiMemoryUseSize += len(RwTexture*) * emitterMultiTexture.numTextures

    for i in range(0, emitterMultiTexture.numTextures):
        m_ppMultiTextures[i] = None
        if not emitterMultiTexture.list[i].strTexture.empty():
            m_ppMultiTextures[i] = CNtlEffectSystemFreeList .FindTexture(emitterMultiTexture.list[i].strTexture.c_str())
            if m_ppMultiTextures[i]:
                RwTextureSetFilterMode(m_ppMultiTextures[i], rwFILTERLINEAR)
                RwTextureSetAddressing(m_ppMultiTextures[i], m_rwWrapType)

def SetMultiColorAction(self, emitterPrtMulticol) -> None:
    if emitterPrtMulticol.numCol <= 0:
        return

    m_nFlagEffect |= rpPRTADVEMITTERDATAFLAGMULTICOLOR
    memcpy(m_EmitterPrtMultiCol, emitterPrtMulticol, len(RpPrtAdvPrtMultiColorEmitter))
    m_EmitterPrtMultiCol.list = NTL_NEW RpPrtAdvEmtPrtColorItem[m_EmitterPrtMultiCol.numCol]
    m_uiMemoryUseSize += len(RpPrtAdvEmtPrtColorItem) * m_EmitterPrtMultiCol.numCol
    memcpy(m_EmitterPrtMultiCol.list, emitterPrtMulticol.list, len(RpPrtAdvEmtPrtColorItem) * m_EmitterPrtMultiCol.numCol)

def SetMultiSizeAction(self, emitterPrtMultiSize) -> None:
    if emitterPrtMultiSize.numSize <= 0:
        return

    m_nFlagEffect |= rpPRTADVEMITTERDATAFLAGMULTISIZE
    memcpy(m_EmitterPrtMultiSize, emitterPrtMultiSize, len(SNtlAdvMultiSizeEmitter))
    m_EmitterPrtMultiSize.list = NTL_NEW SNtlAdvEmtPrtSizeItem[m_EmitterPrtMultiSize.numSize]
    m_uiMemoryUseSize += len(SNtlAdvEmtPrtSizeItem) * m_EmitterPrtMultiSize.numSize
    memcpy(m_EmitterPrtMultiSize.list, emitterPrtMultiSize.list, len(SNtlAdvEmtPrtSizeItem) * m_EmitterPrtMultiSize.numSize)

    m_fPrevSize = m_fStartScale

def UpdateMultiTexture(self, fElapsedTime) -> None:
    m_fMultiTextureDeltaTime += fElapsedTime

    fTextureTime = m_EmitterMultiTextures.list[m_nCurrentTexture].time
    if m_fMultiTextureDeltaTime > fTextureTime:
        m_nCurrentTexture += 1
        m_fMultiTextureDeltaTime -= fTextureTime

        if m_nCurrentTexture >= m_EmitterMultiTextures.numTextures:
            if m_EmitterMultiTextures.bLoop:
                m_nCurrentTexture = 0
            else:  # 루프가 아니면 마지막 텍스쳐를 계속 보여준다.
                m_nCurrentTexture -= 1

        m_pCurrentTexture = m_ppMultiTextures[m_nCurrentTexture]

def UpdateMultiColor(self, fElapsedTime) -> None:
    if m_EmitterPrtMultiCol.numCol <= 0:
        return

    m_fMultiColorDeltaTime += fElapsedTime

    fNextTime = m_EmitterPrtMultiCol.list[m_nNextColorIndex].time
    if m_fMultiColorDeltaTime >= fNextTime:
        m_fMultiColorDeltaTime -= fNextTime
        m_colPrev.red = m_EmitterPrtMultiCol.list[m_nNextColorIndex].midCol.red
        m_colPrev.green = m_EmitterPrtMultiCol.list[m_nNextColorIndex].midCol.green
        m_colPrev.blue = m_EmitterPrtMultiCol.list[m_nNextColorIndex].midCol.blue
        m_colPrev.alpha = m_EmitterPrtMultiCol.list[m_nNextColorIndex].midCol.alpha

        m_nNextColorIndex += 1
        if m_nNextColorIndex >= m_EmitterPrtMultiCol.numCol:
            m_nNextColorIndex = 0

    colNext: "RwRGBA" = None
    colNext.red = m_EmitterPrtMultiCol.list[m_nNextColorIndex].midCol.red
    colNext.green = m_EmitterPrtMultiCol.list[m_nNextColorIndex].midCol.green
    colNext.blue = m_EmitterPrtMultiCol.list[m_nNextColorIndex].midCol.blue
    colNext.alpha = m_EmitterPrtMultiCol.list[m_nNextColorIndex].midCol.alpha

    fDeltaTime = m_fMultiColorDeltaTime / m_EmitterPrtMultiCol.list[m_nNextColorIndex].time
    color = CNtlMath.Interpolation(m_colPrev, colNext, fDeltaTime)
    SetVertexColor(color)


def UpdateMultiSize(self, fElapsedTime) -> None:
    if m_EmitterPrtMultiSize.numSize <= 0:
        return

    # Multi Size占쏙옙 Time占쏙옙 占쏙옙 占쏙옙占쏙옙占쌜삼옙占싱곤옙占쏙옙 Gap Time占쏙옙 占실뱄옙占싼댐옙.
    # 지형 Decal은 EndTime이 없어 파티클처럼 시간의 %로 의미할 수가 없어서 Gap으로 사용했다.
    # 占쏙옙, [1] 0.5占쏙옙 [2] 0.3占쏙옙  占싱뤄옙占쏙옙占쏙옙占쏙옙 0.5占십울옙 占쏙옙占쏙옙 1占쏙옙째 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싹곤옙, 占쏙옙 0.3占쏙옙 占쏙옙占쏙옙
    # 占싸뱄옙째 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싹댐옙 占쏙옙占싱댐옙. (by agebreak 2007.03.26)

    m_fMultiSizeDeltaTime += fElapsedTime

    fNextSize = 1.0
    fNextTime = m_EmitterPrtMultiSize.list[m_nNextSizeIndex].time
    if m_fMultiSizeDeltaTime >= fNextTime:
        m_fMultiSizeDeltaTime -= fNextTime

        m_fPrevSize = m_EmitterPrtMultiSize.list[m_nNextSizeIndex].midSize.x

        m_nNextSizeIndex += 1
        if m_nNextSizeIndex >= m_EmitterPrtMultiSize.numSize:
            m_nNextSizeIndex = 0

    fNextSize = m_EmitterPrtMultiSize.list[m_nNextSizeIndex].midSize.x

    fDeltaTime = m_fMultiSizeDeltaTime / m_EmitterPrtMultiSize.list[m_nNextSizeIndex].time
    fDeltaTime = CNtlMath.Range(fDeltaTime, 0.0, 1.0)
    fSize = CNtlMath.Interpolation(m_fPrevSize, fNextSize, fDeltaTime)
    SetScale(fSize)

def SetRotate(self, fDegree) -> None:
    m_bVertexUpdate = True

    m_fDegree = fDegree

def SetMatrix(self, matWorld) -> None:
    m_matWorld = matWorld

    # NOTE: Rotate 값은 이후 UpdateUV()할때 적용된다.

    pPos = RwMatrixGetPos(m_matWorld)
    SetPosition(pPos)

    m_fDegree = CNtlMath.LineToAngleY(RwMatrixGetAt(m_matWorld))

def UpdateUVAnim(self, fElapsedTime) -> None:
    vPos: "RwV3d" = None
    fVelocity = 0.0
    if m_EmitterPrtUVAnim.fMaxOffset > 0.0:
        fOffsetTime = m_EmitterPrtUVAnim.fMaxOffset / m_EmitterPrtUVAnim.fVelocity
        nOdd = (m_fTotalElapsedTime / fOffsetTime)
        fTime = fmod(m_fTotalElapsedTime, fOffsetTime)

        if nOdd % 2 == 0:  # 占쏙옙占쏙옙
            fVelocity = m_EmitterPrtUVAnim.fVelocity * fTime
        else:  # 占쏙옙占쏙옙
            fVelocity = m_EmitterPrtUVAnim.fVelocity * (fOffsetTime - fTime)
    else:
        fVelocity = m_EmitterPrtUVAnim.fVelocity * m_fTotalElapsedTime

    vPos = m_EmitterPrtUVAnim.vDir * fVelocity

    RwMatrixTranslate(m_matTexture, vPos, rwCOMBINEPOSTCONCAT)

def UpdateFade(self, fElapsedTime) -> None:
    if m_eFadeStatus == FADE_STATUS_IN_ING:
        m_uiFadeAlpha += (m_fFadeGap * fElapsedTime)
        if m_uiFadeAlpha > m_color.alpha:
            m_uiFadeAlpha = m_color.alpha
            m_eFadeStatus = FADE_STATUS_IN
    elif m_eFadeStatus == FADE_STATUS_OUT_ING:
        m_uiFadeAlpha -= (m_fFadeGap * fElapsedTime)
        if m_uiFadeAlpha < 0:
            m_uiFadeAlpha = 0
            m_eFadeStatus = FADE_STATUS_OUT


    color = m_color
    color.alpha = m_uiFadeAlpha
    SetVertexColor(color)

def GetRotateActionValue(self, fAngle, fTimeGap) -> None:
    fAngle = m_fOrgRotateAngle
    fTimeGap = m_fRotateTimeGap

def GetScaleActionValue(self, _StartScale, _EndScale, _TimeGap) -> None:
    _StartScale = m_fStartScale
    _EndScale = m_fEndScale
    _TimeGap = m_fScaleActionTimeGap
