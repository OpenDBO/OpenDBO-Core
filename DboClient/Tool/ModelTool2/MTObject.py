# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTObject.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/MTObject.cpp` (236 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from MTObject import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from NtlPLEntityBlend import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pProperty = NTL_NEW CNtlPLObjectProperty()
    m_eFadeState = FADE_VISIBLE
    m_bActiveUpdate = True

def __del__(self):
    NTL_DELETE(m_pProperty)

    Destroy()


def new(size) -> "void* CMTObject.operator":
    return .operator new(size)

def delete(pObj) -> "void CMTObject.operator":
    .operator delete(pObj)


def LoadClump(self, szFileName) -> "RwBool":
    if m_pClumpResource:
        Destroy()

    # 설정된 UVAnim이 있으면 적용한다.(Clump가 Load되기전에 Load 되어야 한다)
    if m_pProperty and m_pProperty.m_strUVAnimFileName.size():
        SetUVAnim(m_pProperty.m_strUVAnimFileName.c_str())

    if m_pClumpResource == None:
        m_pClumpResource = CNtlPLResourceManager.GetInstance().LoadClump(szFileName, CModelToolApplication.GetInstance().GetTexturePath())
        if not m_pClumpResource:
            return False

    if not Create():
        return False

    m_MTClump.Create(GetClump(), szFileName)

    if not m_pProperty:
        return False

    if m_pClumpResource:
        Helper_SetClumpAllAtomics(m_pClumpResource.GetClump(), m_vecAtomicList, False)
        for i in range(0, m_vecAtomicList.size()):
            pAtomic = m_vecAtomicList[i].pData
            RpNtlAtomicSetRenderCallBack( pAtomic, RpAtomicGetRenderCallBack(pAtomic) )
            RpAtomicSetRenderCallBack(pAtomic, CNtlPLObject.RenderCallBack)
            RpNtlAtomicSetData(pAtomic, self)

    Helper_GetBoneList(GetClump(), m_mapFrame)  # Bone List를 저장해 둔다.

    # BBox가 없으면 데이터를 추가한다.
    pBBox = m_pProperty.GetBBox()
    if pBBox.sup.x == 0.0 and pBBox.inf.x == 0.0:
        CalcBBox()

    # UVAnim을 Clump에 적용한다.
    if m_pUVAnim:
        m_pUVAnim.SetClump(GetClump())
        m_pUVAnim.SetUVAnimSpeed(m_pProperty.GetUVAnimSpeed())
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() ^ NTL_PLEFLAG_NOTUPDATE)

    # Toon
    CheckToonData()

    #m_bCollision = m_pProperty->GetCollision();
    SetVisibleCullingDistance(m_pProperty.GetCullingDistance())

    # 블렌드 객체를 생성하고 리스트에 추가한다.
    m_pFadeBlend = GetAlphaBlendController().AddAlpha(1.0)

    # Link Effect를 설정한다.
    for i in range(0, m_pProperty.m_vLinkEffect.size()):
        pEventLinkEffect = m_pProperty.m_vLinkEffect[i]
        AttachLinkEffect(pEventLinkEffect)
    if not m_pProperty.m_vLinkEffect.empty():
        Update(0.0)  # 링크이펙트가 있으면 최초에 업데이트를 한번 해줘야 한다.

    # Sound를 재생한다.
    if strlen(m_pProperty.GetSoundProp().chSoundName) > 0:
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_OBJECT_MUSIC
        tSoundParam.pcFileName = m_pProperty.GetSoundProp().chSoundName
        tSoundParam.bLoop = True
        tSoundParam.fVolume = m_pProperty.GetSoundProp().fSoundVolume * 0.01
        tSoundParam.fPitch = m_pProperty.GetSoundProp().fSoundPitchMin
        tSoundParam.fXPos = m_vWorldPosition.x
        tSoundParam.fYPos = m_vWorldPosition.y
        tSoundParam.fZPos = m_vWorldPosition.z
        tSoundParam.fMinDistance = m_pProperty.GetSoundProp().fSoundDist
        tSoundParam.fMaxDistance = m_pProperty.GetSoundProp().fSoundDecayDist

        GetSoundManager().Play(tSoundParam)

        AddLoopSound(tSoundParam.hHandle)

    CalcBoundingSphere()

    m_sScheduleInfo.bLoadComplete = True

    return True

def Create(self, pParam) -> "RwBool":
    if not GetClump():
        return False

    RpNtlClumpSetData( GetClump(), self )
    RpWorldAddClump( CNtlPLGlobal.m_pRpWorld, GetClump() )


    return True

def Update(self, fElapsed) -> "RwBool":
    return CNtlPLObject.Update(fElapsed)

def SetVisible(self, bVisible) -> None:
    m_MTClump.SetVisible(bVisible)

    CNtlPLObject.SetVisible(bVisible)

def CalcBBox(self) -> None:
    m_pProperty.SetBBox(m_MTClump.GetDefaultBBox())

def GetLinkEffectFromName(self, szName) -> "CNtlInstanceEffect":
    return m_LinkEffectInstance.GetLinkEffectFromName(szName)

def GetBoundingBox(self) -> "RwBBox":
    m_bbox = GetTriggerAABBInfo()
    return &m_bbox

def RenderBBox(self) -> None:
    m_MTClump.RenderBB(RwBBox(GetBoundingBox()), 255, 0, 0)

def RenderWireFrame(self) -> None:
    m_MTClump.RenderWireFrame()

def CallBackBaseAnim(self, pEventData) -> "int":
    CNtlPLObject.CallBackBaseAnim(pEventData)

    # Model Tool에서만 따로 처리하는 부분만 처리한다.
    pEventAnim = pEventData
    match pEventAnim.eEventID:
        case EVENT_ANIM_ALPHA:
            OnEventAlphaFade(pEventData)
        break

    return True

def OnEventAlphaFade(self, pEventAlpha) -> None:
    if pEventAlpha.eAlphaEventType == SEventAlpha.E_ALPHA_EVENT_CLUMP:
        GetAlphaBlendController().AddAlpha(pEventAlpha.nStartAlpha / 255.0, pEventAlpha.nDestAlpha / 255.0, pEventAlpha.fFadeTime, pEventAlpha.fLifeTime, False)
    else:
        .CNtlPLObject.OnEventAlphaFade(pEventAlpha)

def SetTriggerAnimation(self, uiAnimKey, fStartTime=0.0*/, bLoop=True*/) -> "RwBool":
    SetAlpha(255)

    return CNtlPLObject.SetTriggerAnimation(uiAnimKey, fStartTime, bLoop)

def SetWeightAlpha(self, fWeightValue) -> None:
    CNtlPLObject.SetWeightAlpha(fWeightValue)

    SetAlpha((fWeightValue * 255.0))

def ClearLoopSound(self) -> None:
    CNtlPLObject.ClearLoopSound()
