# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceComponentSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceComponentSystem.cpp` (594 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceParticleSystem.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlinstancecomponentsystem import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

from NtlEffectDefine import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)

from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)

def __init__(self):
    m_bReady = True

def __del__(self):
    Delete()


#------------------------------------------------------------------
#	FuncName	: Init
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Init(self) -> None:
    m_bStart = True
    m_bReady = False
    m_bUpdate = False
    m_bFinish = False
    m_bIsApplyFlagGround = False
    m_fLifeTime = 0.

    m_bAttach = False

    m_nRandomSeed = 0

    m_pResourceComponentSystem = None
    m_pSplinePath = None
    m_pAttachParent = None

    m_pStandardTexture = None
    m_ppMultiTexture = None

    m_fMultiTextureDeltaTime = 0.

    m_nMultiTextureCount = 0
    m_pCurrentTexture = None
    m_nCurrentTexture = -1

    m_fFadeOutTime = 0.
    m_pFadeOutSystem = None

    m_fFinishTime = 0.0
    m_v3dFinishSize.x = m_v3dFinishSize.y = m_v3dFinishSize.z = 1.0
    m_bVisible = True
    ZeroMemory(m_BoundingSphere, len(m_BoundingSphere))
    m_fScale = 1.0
    m_uiMemoryUseSize = 0


    RwMatrixSetIdentity(m_matAttach)
    RwMatrixSetIdentity(m_matScale)
    RwMatrixSetIdentity(m_matRotate)
    RwMatrixSetIdentity(m_matPathRender)
    RwMatrixSetIdentity(m_matRender)
    RwMatrixSetIdentity(m_matWorld)

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Delete(self) -> None:
    if m_pCurrentTexture != None:
        m_pCurrentTexture = None

    if m_pStandardTexture != None:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pStandardTexture)
        m_pStandardTexture = None

    if m_ppMultiTexture != None:
        for i in range(0, m_nMultiTextureCount):
            if m_ppMultiTexture[i] != None:
                CNtlPLResourceManager.GetInstance().UnLoadTexture(m_ppMultiTexture[i])
                m_ppMultiTexture[i] = None
        NTL_ARRAY_DELETE(m_ppMultiTexture)

#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool":
    m_pResourceComponentSystem = pResourceComponentSystem

    # Hurricane Action 이 없을때만 Spline Path 을 생성한다.
    if not pResourceComponentSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTHURRICANE) and pResourceComponentSystem.m_nPathEmitterDataFlag == rpPRTADVEMITTERDATAFLAGSPLINEPATH:
        m_pSplinePath = CNtlPLPropertyContainer.GetInstance().GetProperty( PLENTITY_SPLINE, pResourceComponentSystem.m_EmitterPrtSplinePath.strName)

    if pResourceComponentSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
        CreateMultiTextures(pResourceComponentSystem.m_EmitterMultiTextures)

    m_nRandomSeed = rand()

    SetWorldMatrix(matWorld)
    return True

#------------------------------------------------------------------
#	FuncName	: CreateTexture
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateTexture(self, strTexture) -> "RwTexture":
    if strTexture.empty():
        return None

    return CNtlEffectSystemFreeList.FindTexture(strTexture.c_str())

#------------------------------------------------------------------
#	FuncName	: CreateMultiTextures
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateMultiTextures(self, pEmitterMultiTextures) -> "RwBool":
    NTL_ASSERTE(pEmitterMultiTextures.numTextures)

    m_nMultiTextureCount = pEmitterMultiTextures.numTextures

    m_ppMultiTexture = NTL_NEW RwTexture*[m_nMultiTextureCount]
    NTL_ASSERTE(m_ppMultiTexture)

    for i in range(0, m_nMultiTextureCount):
        m_ppMultiTexture[i] = None
        if pEmitterMultiTextures.list[i].strTexture.empty():
            continue
        m_ppMultiTexture[i] = CNtlEffectSystemFreeList.FindTexture(pEmitterMultiTextures.list[i].strTexture.c_str())

    return True

#------------------------------------------------------------------
#	FuncName	: UpdateMultiTexture
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateMultiTexture(self, fElapsedTime) -> "RwBool":
    pTexture = RebuildMultiTexture(m_nCurrentTexture, m_nRandomSeed, fElapsedTime, m_pResourceComponentSystem.m_EmitterMultiTextures)
    if pTexture != m_pCurrentTexture:
        m_pCurrentTexture = pTexture
        return True
    return False


#------------------------------------------------------------------
#	FuncName	: RebuildColor
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildColor(self, destCol, seed, fDeltaTime, pEmitterPrtCol) -> None:
    rr: "RwReal" = None
    prtCol: "RpPrtStdParticleColor" = None

    #* Start color.
    NTLPRTSTD_SRAND(seed)
    rr = NTLPRTSTD_RSRAND(seed)
    prtCol.startCol.red = pEmitterPrtCol.prtStartCol.red + (rr * pEmitterPrtCol.prtStartColBias.red)
    prtCol.startCol.green = pEmitterPrtCol.prtStartCol.green + (rr * pEmitterPrtCol.prtStartColBias.green)
    prtCol.startCol.blue = pEmitterPrtCol.prtStartCol.blue + (rr * pEmitterPrtCol.prtStartColBias.blue)
    prtCol.startCol.alpha = pEmitterPrtCol.prtStartCol.alpha + (rr * pEmitterPrtCol.prtStartColBias.alpha)

    # Delta color
    prtCol.deltaCol.red = pEmitterPrtCol.prtEndCol.red + (rr * pEmitterPrtCol.prtEndColBias.red) - prtCol.startCol.red
    prtCol.deltaCol.green = pEmitterPrtCol.prtEndCol.green + (rr * pEmitterPrtCol.prtEndColBias.green) - prtCol.startCol.green
    prtCol.deltaCol.blue = pEmitterPrtCol.prtEndCol.blue + (rr * pEmitterPrtCol.prtEndColBias.blue) - prtCol.startCol.blue
    prtCol.deltaCol.alpha = pEmitterPrtCol.prtEndCol.alpha + (rr * pEmitterPrtCol.prtEndColBias.alpha) - prtCol.startCol.alpha

    destCol.red = RwInt32FromRealMacro(prtCol.startCol.red + (fDeltaTime * prtCol.deltaCol.red))
    destCol.green = RwInt32FromRealMacro(prtCol.startCol.green + (fDeltaTime * prtCol.deltaCol.green))
    destCol.blue = RwInt32FromRealMacro(prtCol.startCol.blue + (fDeltaTime * prtCol.deltaCol.blue))
    destCol.alpha = RwInt32FromRealMacro(prtCol.startCol.alpha + (fDeltaTime * prtCol.deltaCol.alpha))

#------------------------------------------------------------------
#	FuncName	: RebuildSize
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildSize(self, destSize, seed, fDeltaTime, pEmitterPtrSize) -> None:
    rr: "RwReal" = None
    RwV3d startSize, deltaSize

    # Start size.
    NTLPRTSTD_SRAND(seed)
    rr = NTLPRTSTD_RSRAND(seed)
    startSize.x = pEmitterPtrSize.prtStartSize.x + (rr * pEmitterPtrSize.prtStartSizeBias.x)
    startSize.y = pEmitterPtrSize.prtStartSize.y + (rr * pEmitterPtrSize.prtStartSizeBias.y)
    startSize.z = pEmitterPtrSize.prtStartSize.z + (rr * pEmitterPtrSize.prtStartSizeBias.z)

    # Delta size.
    deltaSize.x = (pEmitterPtrSize.prtEndSize.x + (rr * pEmitterPtrSize.prtEndSizeBias.x)) - startSize.x
    deltaSize.y = (pEmitterPtrSize.prtEndSize.y + (rr * pEmitterPtrSize.prtEndSizeBias.y)) - startSize.y
    deltaSize.z = (pEmitterPtrSize.prtEndSize.z + (rr * pEmitterPtrSize.prtEndSizeBias.z)) - startSize.z

    destSize.x = startSize.x + (fDeltaTime * deltaSize.x)
    destSize.y = startSize.y + (fDeltaTime * deltaSize.y)
    destSize.z = startSize.z + (fDeltaTime * deltaSize.z)


#------------------------------------------------------------------
#	FuncName	: RebuildRotate
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildRotate(self, destRotate, seed, fDeltaTime, pEmitterPtrRotate) -> None:
    rr: "RwReal" = None
    RwV3d startRotate, deltaRotate

    # Start size.
    NTLPRTSTD_SRAND(seed)
    rr = NTLPRTSTD_RSRAND(seed)
    startRotate.x = pEmitterPtrRotate.prtStartRotate.x + (rr * pEmitterPtrRotate.prtStartRotateBias.x)
    startRotate.y = pEmitterPtrRotate.prtStartRotate.y + (rr * pEmitterPtrRotate.prtStartRotateBias.y)
    startRotate.z = pEmitterPtrRotate.prtStartRotate.z + (rr * pEmitterPtrRotate.prtStartRotateBias.z)

    # Delta size.
    deltaRotate.x = (pEmitterPtrRotate.prtEndRotate.x + (rr * pEmitterPtrRotate.prtEndRotateBias.x)) - startRotate.x
    deltaRotate.y = (pEmitterPtrRotate.prtEndRotate.y + (rr * pEmitterPtrRotate.prtEndRotateBias.y)) - startRotate.y
    deltaRotate.z = (pEmitterPtrRotate.prtEndRotate.z + (rr * pEmitterPtrRotate.prtEndRotateBias.z)) - startRotate.z

    destRotate.x = startRotate.x + (fDeltaTime * deltaRotate.x)
    destRotate.y = startRotate.y + (fDeltaTime * deltaRotate.y)
    destRotate.z = startRotate.z + (fDeltaTime * deltaRotate.z)

#------------------------------------------------------------------
#	FuncName	: RebuildColor
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildMultiColor(self, destCol, seed, fDeltaTime, pEmitterPrtCol, pEmitterPrtMultiCol) -> None:
    RwReal fStartTime, fEndTime
    curColor: "RpPrtStdEmitterPrtColor" = None
    memcpy(curColor, pEmitterPrtCol, len(RpPrtStdEmitterPrtColor))

    fStartTime = 0.
    fEndTime = 1.

    i: "RwUInt32" = None
    for i in range(0, pEmitterPrtMultiCol.numCol):
        if fDeltaTime < pEmitterPrtMultiCol.list[i].time:
            break

    if i >= pEmitterPrtMultiCol.numCol:
        curColor.prtStartCol = pEmitterPrtMultiCol.list[pEmitterPrtMultiCol.numCol - 1].midCol
        curColor.prtStartColBias = pEmitterPrtMultiCol.list[pEmitterPrtMultiCol.numCol - 1].midColBias
        fStartTime = pEmitterPrtMultiCol.list[pEmitterPrtMultiCol.numCol - 1].time
    elif i > 0:
        curColor.prtStartCol = pEmitterPrtMultiCol.list[i-1].midCol
        curColor.prtStartColBias = pEmitterPrtMultiCol.list[i-1].midColBias
        fStartTime = pEmitterPrtMultiCol.list[i-1].time

        if i < pEmitterPrtMultiCol.numCol:
            curColor.prtEndCol = pEmitterPrtMultiCol.list[i].midCol
            curColor.prtEndColBias = pEmitterPrtMultiCol.list[i].midColBias
            fEndTime = pEmitterPrtMultiCol.list[i].time
    elif i == 0:
        curColor.prtEndCol = pEmitterPrtMultiCol.list[0].midCol
        curColor.prtEndColBias = pEmitterPrtMultiCol.list[0].midColBias
        fEndTime = pEmitterPrtMultiCol.list[0].time

    fDeltaTime = (fDeltaTime - fStartTime) / (fEndTime - fStartTime)


    RebuildColor(destCol, seed, fDeltaTime, curColor)

#------------------------------------------------------------------
#	FuncName	: RebuildMultiSize
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildMultiSize(self, destSize, seed, fDeltaTime, pEmitterPtrSize, pEmitterPrtMultiSize) -> None:
    RwReal fStartTime, fEndTime
    curSize: "SNtlPrtStdEmitterPrtSize" = None
    memcpy(curSize, pEmitterPtrSize, len(SNtlPrtStdEmitterPrtSize))

    fStartTime = 0.
    fEndTime = 1.

    i: "RwUInt32" = None
    for i in range(0, pEmitterPrtMultiSize.numSize):
        if fDeltaTime < pEmitterPrtMultiSize.list[i].time:
            break

    if i >= pEmitterPrtMultiSize.numSize:
        curSize.prtStartSize = pEmitterPrtMultiSize.list[pEmitterPrtMultiSize.numSize - 1].midSize
        curSize.prtStartSizeBias = pEmitterPrtMultiSize.list[pEmitterPrtMultiSize.numSize - 1].midSizeBias
        fStartTime = pEmitterPrtMultiSize.list[pEmitterPrtMultiSize.numSize - 1].time
    elif i > 0:
        curSize.prtStartSize = pEmitterPrtMultiSize.list[i-1].midSize
        curSize.prtStartSizeBias = pEmitterPrtMultiSize.list[i-1].midSizeBias
        fStartTime = pEmitterPrtMultiSize.list[i-1].time

        if i < pEmitterPrtMultiSize.numSize:
            curSize.prtEndSize = pEmitterPrtMultiSize.list[i].midSize
            curSize.prtEndSizeBias = pEmitterPrtMultiSize.list[i].midSizeBias
            fEndTime = pEmitterPrtMultiSize.list[i].time
    elif i == 0:
        curSize.prtEndSize = pEmitterPrtMultiSize.list[0].midSize
        curSize.prtEndSizeBias = pEmitterPrtMultiSize.list[0].midSizeBias
        fEndTime = pEmitterPrtMultiSize.list[0].time

    fDeltaTime = (fDeltaTime - fStartTime) / (fEndTime - fStartTime)

    RebuildSize(destSize, seed, fDeltaTime, curSize)

#------------------------------------------------------------------
#	FuncName	: RebuildMultiSize
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildMultiRotate(self, destRotate, seed, fDeltaTime, pEmitterPtrRotate, pEmitterPrtMultiRotate) -> None:
    if pEmitterPrtMultiRotate.numRotate <= 0:
        return

    RwReal fStartTime, fEndTime
    curRotate: "SNtlPrtStdEmitterPrtRotate" = None
    memcpy(curRotate, pEmitterPtrRotate, len(SNtlPrtStdEmitterPrtRotate))

    fStartTime = 0.
    fEndTime = 1.

    i = 0
    for i in range(0, pEmitterPrtMultiRotate.numRotate):
        if fDeltaTime < pEmitterPrtMultiRotate.list[i].time:
            break

    if i >= pEmitterPrtMultiRotate.numRotate:
        curRotate.prtStartRotate = pEmitterPrtMultiRotate.list[pEmitterPrtMultiRotate.numRotate - 1].midRotate
        curRotate.prtStartRotateBias = pEmitterPrtMultiRotate.list[pEmitterPrtMultiRotate.numRotate - 1].midRotateBias
        fStartTime = pEmitterPrtMultiRotate.list[pEmitterPrtMultiRotate.numRotate - 1].time
    elif i > 0:
        curRotate.prtStartRotate = pEmitterPrtMultiRotate.list[i-1].midRotate
        curRotate.prtStartRotateBias = pEmitterPrtMultiRotate.list[i-1].midRotateBias
        fStartTime = pEmitterPrtMultiRotate.list[i-1].time

        if i < pEmitterPrtMultiRotate.numRotate:
            curRotate.prtEndRotate = pEmitterPrtMultiRotate.list[i].midRotate
            curRotate.prtEndRotateBias = pEmitterPrtMultiRotate.list[i].midRotateBias
            fEndTime = pEmitterPrtMultiRotate.list[i].time
    elif i == 0:
        curRotate.prtEndRotate = pEmitterPrtMultiRotate.list[0].midRotate
        curRotate.prtEndRotateBias = pEmitterPrtMultiRotate.list[0].midRotateBias
        fEndTime = pEmitterPrtMultiRotate.list[0].time

    fDeltaTime = (fDeltaTime - fStartTime) / (fEndTime - fStartTime)


    RebuildRotate(destRotate, seed, fDeltaTime, curRotate)

#------------------------------------------------------------------
#	FuncName	: RebuildMultiTexture
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildMultiTexture(self, nCurrentIndex, seed, fElapsedTime, pEmitterMultiTexture) -> "RwTexture":
    m_fMultiTextureDeltaTime += fElapsedTime
    if m_nCurrentTexture == -1:
        if m_fMultiTextureDeltaTime < pEmitterMultiTexture.time:
            return m_pCurrentTexture
        m_fMultiTextureDeltaTime -= pEmitterMultiTexture.time
        m_nCurrentTexture = 0

    rr: "RwReal" = None
    NTLPRTSTD_SRAND(seed)
    rr = NTLPRTSTD_RSRAND(seed)
    fLocalTime = pEmitterMultiTexture.list[m_nCurrentTexture].time + (rr * pEmitterMultiTexture.list[m_nCurrentTexture].timeBias)
    if m_fMultiTextureDeltaTime > fLocalTime:
        if m_nCurrentTexture >= (pEmitterMultiTexture.numTextures - 1):
            if pEmitterMultiTexture.bLoop:
                m_nCurrentTexture = 0
                m_fMultiTextureDeltaTime -= fLocalTime
        else:
            m_nCurrentTexture += 1
            m_fMultiTextureDeltaTime -= fLocalTime
    return m_ppMultiTexture[m_nCurrentTexture]

def Finish(self) -> "RwBool":
    Stop()

    m_bFinish = True

    return False

def UpdateFinish(self, fElapsedTime) -> "RwBool":
    return False

def UpdateFinishAlpha(self, uiOriginAlpha, fElapsedTime, fFinishTime) -> "RwUInt8":
    if uiOriginAlpha == 0:
        return 0

    fDeltaAlpha = uiOriginAlpha / 255 * fElapsedTime / fFinishTime
    nDeltaAlpha = (fDeltaAlpha + 0.5)

    if nDeltaAlpha < 1:
        # 값이 너무 작아서 1보다 작게 나와서 적용이 안되는 경우가 있다.
        # 이런 경우엔 강제로 1을 제거한다.
        return 1

    return nDeltaAlpha

def UpdateFinishSize(self, v3dOriginSize, fElapsedTime, fFinishTime) -> "RwV3d":
    m_v3dFinishSize -= v3dOriginSize * fElapsedTime / fFinishTime

    if m_v3dFinishSize.x > 0 and m_v3dFinishSize.y > 0 and m_v3dFinishSize.z >0:
        RwMatrixScale(m_matScale, m_v3dFinishSize, rwCOMBINEREPLACE)

        SetWorldMatrix(m_matWorld)

    return m_v3dFinishSize

def Update(self, fElapsedTime) -> "RwBool":
    # Effect check located on the terrain
    if m_pResourceComponentSystem.m_sGroundFlag.bGround and not m_bIsApplyFlagGround:
        vPos = ZeroAxis
        fHeight = 0.0

        if m_pAttachParent:
            vPos = *RwMatrixGetPos(m_pAttachParent.GetMatrix())
        else:
            vPos = *RwMatrixGetPos(m_matWorld)

        if GetSceneManager().GetWorldHeight(vPos, fHeight, None):
            vPos.y = fHeight + m_pResourceComponentSystem.m_sGroundFlag.fOffsetY

            *RwMatrixGetPos(m_matWorld) = vPos
            RwMatrixUpdate(m_matWorld)
            SetWorldMatrix(m_matWorld)

        m_bIsApplyFlagGround = True  # When Create is processed, it is not processed because no resources have been created yet.

    return True

def GetBoundingSphere(self) -> "RwSphere":
    m_BoundingSphere.center = m_matRender.pos
    m_BoundingSphere.radius = m_pResourceComponentSystem.GetBoundingSphereRadius()
    m_BoundingSphere.radius = m_BoundingSphere.radius == 0.0 ? 5.0 : m_BoundingSphere.radius

    return &m_BoundingSphere
