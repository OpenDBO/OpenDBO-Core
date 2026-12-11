# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceUpgradeEffectSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceUpgradeEffectSystem.cpp` (270 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlInstanceUpgradeEffectSystem import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)
from NtlResourceComponentSystem import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)

EFFECT_ANIM_SIZE = 0.7
EFFECT_ANIM_SPEED = 1.5

def new(size) -> "void* CNtlInstanceUpgradeEffectSystem.operator":
    NTL_RETURN(CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_UPGRADE))

def delete(pObj) -> "void CNtlInstanceUpgradeEffectSystem.operator":
    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_UPGRADE, pObj)

def __init__(self):
    Init()

def __del__(self):
    Delete()

def Init(self) -> None:
    CNtlInstanceImVertexSystem.Init()

    m_pItem = None
    m_fEffetWidthRatio = 1.0 - EFFECT_ANIM_SIZE
    m_bWidthSizeUp = False

def Reset(self) -> None:
    Delete()

def Delete(self) -> None:
    m_pItem = None

    CNtlInstanceImVertexSystem.Delete()

#
# Grade Effect를 생성한다.
# \param pItem Grade Effect가 붙을 Item
# \param eBoneIndex Grade Effect가 붙을 Bone쌍
# return
def Create(self, pItem, eBoneIndex=GRADE_EFFECT_BONE1 */) -> "RwBool":
    if not pItem:
        return False

    m_pItem = pItem
    m_eGradeBone = eBoneIndex

    # Vertex Buffer 생성
    m_pVertices = RwMalloc(6 * len(RwIm3DVertex), rwID_NAOBJECT)
    if not m_pVertices:
        return False

    for i in range(0, 6):
        RwIm3DVertexSetRGBA(m_pVertices[i], 255, 255, 255, 255)

    RwIm3DVertexSetRGBA(m_pVertices[2], 255, 255, 255, 255)
    RwIm3DVertexSetRGBA(m_pVertices[3], 255, 255, 255, 255)

    m_pVertices[0].u = 0.0
    m_pVertices[0].v = 0.0
    m_pVertices[1].u = 0.0
    m_pVertices[1].v = 1.0
    m_pVertices[2].u = 0.5
    m_pVertices[2].v = 0.0
    m_pVertices[3].u = 0.5
    m_pVertices[3].v = 1.0
    m_pVertices[4].u = 1.0
    m_pVertices[4].v = 0.0
    m_pVertices[5].u = 1.0
    m_pVertices[5].v = 1.0

    return True


def Update(self, fElapsedTime) -> "RwBool":
    if not m_pItem:
        return False

    if not UpdateVertices(fElapsedTime):
        return False


    return True

def Render(self) -> "RwBool":
    if not m_bVisible:
        return True

    if not m_pItem:
        return False

    RwD3D9SetTexture(m_pCurrentTexture, 0)

    BeginEffectImVertexSystemState(True, rwBLENDSRCALPHA, rwBLENDONE)

    if RwIm3DTransform(m_pVertices , 6, m_matRender, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA|rwIM3D_VERTEXUV):
        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
        RwIm3DEnd()

    EndEffectImVertexSystemState(True)

    return True

def SetTexture(self, szTextureName) -> None:
    strTextureName = szTextureName
    m_pCurrentTexture = m_pStandardTexture = CreateTexture(strTextureName)

def UpdateVertices(self, fElapsedTime) -> "RwBool":

    # 사각형을 생성하고 무기의 축에 따라 빌보드를 생성한다.

    RwV3d vStartPos, vEndPos
    RwMatrix *pMatStart, *pMatEnd

    if m_eGradeBone == GRADE_EFFECT_BONE1:
        pMatStart = m_pItem.GetBoneMatrix(m_pItem.GetProperty().GetUpgradeEffectProperty().m_strStartBoneName.c_str())
        if pMatStart:
            vStartPos = *RwMatrixGetPos(pMatStart)

        pMatEnd = m_pItem.GetBoneMatrix(m_pItem.GetProperty().GetUpgradeEffectProperty().m_strEndBoneName.c_str())
        if pMatEnd:
            vEndPos = *RwMatrixGetPos(pMatEnd)
    else:
        pMatStart = m_pItem.GetBoneMatrix(m_pItem.GetProperty().GetUpgradeEffectProperty().m_strStartBoneName2.c_str())
        if pMatStart:
            vStartPos = *RwMatrixGetPos(pMatStart)

        pMatEnd = m_pItem.GetBoneMatrix(m_pItem.GetProperty().GetUpgradeEffectProperty().m_strEndBoneName2.c_str())
        if pMatEnd:
            vEndPos = *RwMatrixGetPos(pMatEnd)

    # Bone Offset
    if pMatStart and pMatEnd and (RwV3dLength(&(m_pItem.GetProperty().GetUpgradeEffectProperty().m_vStartBoneOffset)) > 0 or RwV3dLength(&(m_pItem.GetProperty().GetUpgradeEffectProperty().m_vEndBoneOffset)) > 0):
        matStartTemp = *pMatStart
        matEndTemp = *pMatEnd

        # Matrix에서 회전값만 가져와서 Offset에 적용한후 Point에 더한다.
        matStartTemp.pos.x = matStartTemp.pos.y = matStartTemp.pos.z = 0.0
        matEndTemp.pos.x = matEndTemp.pos.y = matEndTemp.pos.z = 0.0

        RwV3d v3dStartOffset, v3dEndOffset
        RwV3dTransformPoint(v3dStartOffset, &(m_pItem.GetProperty().GetUpgradeEffectProperty().m_vStartBoneOffset), matStartTemp)
        RwV3dTransformPoint(v3dEndOffset, &(m_pItem.GetProperty().GetUpgradeEffectProperty().m_vEndBoneOffset), matEndTemp)

        # 두번째 본은 첫번째것하고 Offset에서 x가 반대 값이다. (양쪽 글러브)
        if m_eGradeBone == GRADE_EFFECT_BONE1:
            vStartPos += v3dStartOffset
            vEndPos += v3dEndOffset
        else:
            vStartPos.x -= v3dStartOffset.x
            vStartPos.y += v3dStartOffset.y
            vStartPos.z += v3dStartOffset.z

            vEndPos.x -= v3dEndOffset.x
            vEndPos.y += v3dEndOffset.y
            vEndPos.z += v3dEndOffset.z

    vDir = vEndPos - vStartPos
    RwV3dNormalize(vDir, vDir)

    # Length Offset
    if m_pItem.GetProperty().GetUpgradeEffectProperty().m_fLengthOffset != 0.0:
        vStartPos -= vDir * m_pItem.GetProperty().GetUpgradeEffectProperty().m_fLengthOffset * 0.5
        vEndPos += vDir * m_pItem.GetProperty().GetUpgradeEffectProperty().m_fLengthOffset * 0.5

    vLookAtStart = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))) - vStartPos
    vLookAtEnd = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))) - vEndPos

    RwV3dNormalize(vLookAtStart, vLookAtStart)
    RwV3dNormalize(vLookAtEnd, vLookAtEnd)

    RwV3d vStartRight, vEndRight
    RwV3dCrossProduct(vStartRight, vLookAtStart, vDir)
    RwV3dCrossProduct(vEndRight, vLookAtEnd, vDir)
    RwV3dNormalize(vStartRight, vStartRight)
    RwV3dNormalize(vEndRight, vEndRight)

    fSizeGap = 1.0 - EFFECT_ANIM_SIZE
    if m_bWidthSizeUp:
        m_fEffetWidthRatio += fSizeGap * fElapsedTime / EFFECT_ANIM_SPEED

        if m_fEffetWidthRatio > fSizeGap:
            m_fEffetWidthRatio = fSizeGap
            m_bWidthSizeUp = not m_bWidthSizeUp
    else:
        m_fEffetWidthRatio -= fSizeGap * fElapsedTime / EFFECT_ANIM_SPEED

        if m_fEffetWidthRatio < 0.0:
            m_fEffetWidthRatio = 0.0
            m_bWidthSizeUp = not m_bWidthSizeUp

    vStartRight = vStartRight * m_pItem.GetProperty().GetUpgradeEffectProperty().m_fStartWidth * 0.5 * (EFFECT_ANIM_SIZE + m_fEffetWidthRatio)
    vEndRight = vEndRight * m_pItem.GetProperty().GetUpgradeEffectProperty().m_fEndWidth * 0.5 * (EFFECT_ANIM_SIZE + m_fEffetWidthRatio)

    m_pVertices[0].objVertex = vStartPos + vStartRight
    m_pVertices[1].objVertex = vStartPos - vStartRight
    m_pVertices[4].objVertex = vEndPos + vEndRight
    m_pVertices[5].objVertex = vEndPos - vEndRight
    m_pVertices[2].objVertex = m_pVertices[0].objVertex + (m_pVertices[4].objVertex - m_pVertices[0].objVertex) * 0.5
    m_pVertices[3].objVertex = m_pVertices[1].objVertex + (m_pVertices[5].objVertex - m_pVertices[1].objVertex) * 0.5

    #for(int i = 0; i < 6; ++i)
    #{
    #    m_pVertices[i].u += fElapsedTime * 5.0f;
    #}
    return True
