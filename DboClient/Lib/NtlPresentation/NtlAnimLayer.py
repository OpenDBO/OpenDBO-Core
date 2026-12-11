# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlAnimLayer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlAnimLayer.cpp` (347 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlAnimLayer import *  # noqa: F403 (it is fine)
from NtlCharacterData import *  # noqa: F403 (it is fine)

def __init__(self):
    m_bBlendChange(False),
m_iLastSendEventIndex(-1),
m_fLastSendEventTime(0.)
    m_pCallBack = None

def Create(self, pBaseHierarchy) -> "RwBool":
    NTL_FUNCTION("CNtlAnimLayer::Create()")
    NTL_ASSERTE(pBaseHierarchy != None)
    NTL_ASSERTE(pBaseHierarchy.currentAnim.pCurrentAnim != None)
    if pBaseHierarchy == None or pBaseHierarchy.currentAnim.pCurrentAnim == None:
        NTL_RETURN(False)

    m_pBaseHierarchy = pBaseHierarchy
    for i in range(0, ANIM_CHANNEL_END):
        if not m_AnimChannel[i].Create(pBaseHierarchy):
            NTL_RETURN(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlAnimLayer::Destroy()")

    for i in range(0, ANIM_CHANNEL_END):
        m_AnimChannel[i].Destroy()

    if m_pCallBack != None:
        NTL_DELETE (m_pCallBack)
        m_pCallBack = None

    NTL_RETURNVOID()


def Min(x, y) -> "float":
    if x < y:
        return x
    elif x > y:
        return y
    else:
        return x

def Max(x, y) -> "float":
    if x > y:
        return x
    elif x < y:
        return y

    return x


def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlAnimLayer::Update()")
    NTL_ASSERT(fElapsed >= 0., "fElapsed is minus\n")

    pCurrentHierarchy: "RpHAnimHierarchy" = None
    pNextHierarchy: "RpHAnimHierarchy" = None
    pCurrentHierarchy = m_AnimChannel[ANIM_CHANNEL_CURRENT].GetHierarchy()
    pNextHierarchy = m_AnimChannel[ANIM_CHANNEL_NEXT].GetHierarchy()

    fOldTime = pCurrentHierarchy.currentAnim.currentTime
    fUpdateElapsedTime = pCurrentHierarchy.currentAnim.currentTime + fElapsed
    if m_pCallBack and not m_bBlendChange and not m_AnimChannel[ANIM_CHANNEL_CURRENT].GetAnimEnd():
        pCurInstanceAnimData = m_AnimChannel[ANIM_CHANNEL_CURRENT].GetAnimData()

        # 이벤트 콜백
        uiEventSize = pCurInstanceAnimData.pTypeAnimData.vecAnimEvent.size()
        if uiEventSize:
            #Model Tool에서는 Sorting이 안되어 있을 수도 있다.
            for i in range(0, uiEventSize):
                fTime = pCurInstanceAnimData.pTypeAnimData.vecAnimEvent[i].fTime

                # 0은 Event를 안보낸다. 0을 보낼 수 있도록 수정 후 Test (by HoDong)
                if fOldTime < fTime and fTime <= fUpdateElapsedTime:
                    m_pCallBack.Call(pCurInstanceAnimData.pTypeAnimData.vecAnimEvent[i])

        #Animation의 End까지 Play가 될 경우 AnimEnd Event를 보낸다.
        #Loop가 아닐경우에만 Event를 보낸다.
        if fUpdateElapsedTime >= pCurrentHierarchy.currentAnim.pCurrentAnim.duration and not m_AnimChannel[ANIM_CHANNEL_CURRENT].GetLoop():
            sEventAnimEnd: "SEventAnimEnd" = None
            sEventAnimEnd.uiAnimKey = pCurInstanceAnimData.pTypeAnimData.uiAnimKey
            fElapsed = fUpdateElapsedTime - pCurrentHierarchy.currentAnim.pCurrentAnim.duration
            RpHAnimHierarchySetCurrentAnimTime(pCurrentHierarchy, pCurrentHierarchy.currentAnim.pCurrentAnim.duration)
            m_pCallBack.Call(sEventAnimEnd)
            m_AnimChannel[ANIM_CHANNEL_CURRENT].SetAnimEnd(True)

            RpHAnimHierarchyCopy(m_pBaseHierarchy, pCurrentHierarchy)
            NTL_RETURN(True)

    if not m_AnimChannel[ANIM_CHANNEL_CURRENT].GetLoop() and m_AnimChannel[ANIM_CHANNEL_CURRENT].GetAnimEnd() and not m_bBlendChange:
        #보간값이 갱신이 되어 있어야 Scale 적용시 문제가 안생긴다.
        RpHAnimHierarchyCopy(m_pBaseHierarchy, pCurrentHierarchy)
        NTL_RETURN(True)


    if not m_bBlendChange or m_CurBlendData.eBlendType == BLEND_MIX:
        m_AnimChannel[ANIM_CHANNEL_CURRENT].Update(fElapsed)

    if m_bBlendChange and m_CurBlendData.eBlendType == BLEND_MIX:
        m_AnimChannel[ANIM_CHANNEL_NEXT].Update(fElapsed)

    # 애니메이션 블렌딩
    if m_bBlendChange:
        RpHAnimHierarchyBlend(m_pBaseHierarchy, pCurrentHierarchy, pNextHierarchy, m_CurBlendData.fBlendAlpha)

        timeDelta = Min( 1.0, fElapsed / m_CurBlendData.fBlendTargetInterval)
        alphaDelta = (m_CurBlendData.fBlendTargetAlpha - m_CurBlendData.fBlendAlpha) * timeDelta

        m_CurBlendData.fBlendAlpha += alphaDelta

        m_CurBlendData.fBlendTargetInterval -= fElapsed
        m_CurBlendData.fBlendTargetInterval = Max(m_CurBlendData.fBlendTargetInterval, 0.)

        if m_CurBlendData.fBlendTargetInterval == 0.:
            m_bBlendChange = False

            m_AnimChannel[ANIM_CHANNEL_CURRENT].SetAnimData(m_AnimChannel[ANIM_CHANNEL_NEXT].GetAnimData())
            m_AnimChannel[ANIM_CHANNEL_CURRENT].SetLoop(m_AnimChannel[ANIM_CHANNEL_NEXT].GetLoop())
            m_AnimChannel[ANIM_CHANNEL_CURRENT].SetAnimEnd(m_AnimChannel[ANIM_CHANNEL_NEXT].GetAnimEnd())

            RpHAnimHierarchySetCurrentAnimTime(pCurrentHierarchy, pNextHierarchy.currentAnim.currentTime)
            RpHAnimHierarchyCopy(m_pBaseHierarchy, pCurrentHierarchy)
    else:
        RpHAnimHierarchyCopy(m_pBaseHierarchy, m_AnimChannel[ANIM_CHANNEL_CURRENT].GetHierarchy())
    NTL_RETURN(True)

def SetAllAnimation(self, pInstanceAnimData, fStartTime, bLoop) -> "RwBool":
    NTL_FUNCTION("CNtlAnimLayer::SetAllAnimation()")
    NTL_ASSERTE(pInstanceAnimData)
    NTL_ASSERTE(fStartTime > 0. or fStartTime < 1.)

    if pInstanceAnimData == None:
        NTL_RETURN(False)

    m_AnimChannel[ANIM_CHANNEL_CURRENT].SetAnimData(pInstanceAnimData)
    m_AnimChannel[ANIM_CHANNEL_NEXT].SetAnimData(pInstanceAnimData)

    m_AnimChannel[ANIM_CHANNEL_CURRENT].SetLoop(bLoop)
    m_AnimChannel[ANIM_CHANNEL_CURRENT].SetAnimEnd(False)

    m_AnimChannel[ANIM_CHANNEL_NEXT].SetLoop(bLoop)
    m_AnimChannel[ANIM_CHANNEL_NEXT].SetAnimEnd(False)

    pHierarchy = m_AnimChannel[ANIM_CHANNEL_CURRENT].GetHierarchy()
    fDurationTime = pHierarchy.currentAnim.pCurrentAnim.duration
    RpHAnimHierarchySetCurrentAnimTime(pHierarchy, fDurationTime * fStartTime)

    pHierarchy = m_AnimChannel[ANIM_CHANNEL_NEXT].GetHierarchy()
    fDurationTime = pHierarchy.currentAnim.pCurrentAnim.duration
    RpHAnimHierarchySetCurrentAnimTime(pHierarchy, fDurationTime * fStartTime)

    RpHAnimHierarchySetCurrentAnim(m_pBaseHierarchy, pInstanceAnimData.pResource.GetAnimation())
    fDurationTime = m_pBaseHierarchy.currentAnim.pCurrentAnim.duration
    RpHAnimHierarchySetCurrentAnimTime(m_pBaseHierarchy, fDurationTime * fStartTime)

    m_iLastSendEventIndex = -1
    m_fLastSendEventTime = 0.
    NTL_RETURN(True)

def SetAnimation(self, pInstanceAnimData, fStartTime=1. */, bLoop=True */, bBlending=True */) -> "RwBool":
    NTL_FUNCTION("CNtlAnimLayer::SetBaseAnimation()")
    NTL_ASSERTE(pInstanceAnimData)
    NTL_ASSERTE(fStartTime > 0. or fStartTime < 1.)

    if pInstanceAnimData == None:
        NTL_RETURN(False)

    if m_DefaultBlendData.fBlendTargetInterval > 0.:
        m_bBlendChange = bBlending
        m_CurBlendData = m_DefaultBlendData

    if m_bBlendChange:
        m_AnimChannel[ANIM_CHANNEL_NEXT].SetAnimData(pInstanceAnimData)
        m_AnimChannel[ANIM_CHANNEL_NEXT].SetLoop(bLoop)
        m_AnimChannel[ANIM_CHANNEL_NEXT].SetAnimEnd(False)

        pHierarchy = m_AnimChannel[ANIM_CHANNEL_NEXT].GetHierarchy()
        fDurationTime = pHierarchy.currentAnim.pCurrentAnim.duration
        RpHAnimHierarchySetCurrentAnimTime(pHierarchy, fDurationTime * fStartTime)
    else:
        m_AnimChannel[ANIM_CHANNEL_CURRENT].SetAnimData(pInstanceAnimData)
        m_AnimChannel[ANIM_CHANNEL_CURRENT].SetLoop(bLoop)
        m_AnimChannel[ANIM_CHANNEL_CURRENT].SetAnimEnd(False)

        pHierarchy = m_AnimChannel[ANIM_CHANNEL_CURRENT].GetHierarchy()
        fDurationTime = pHierarchy.currentAnim.pCurrentAnim.duration
        RpHAnimHierarchySetCurrentAnimTime(pHierarchy, fDurationTime * fStartTime)
        RpHAnimHierarchyCopy(m_pBaseHierarchy, m_AnimChannel[ANIM_CHANNEL_CURRENT].GetHierarchy())

    m_iLastSendEventIndex = -1
    m_fLastSendEventTime = 0.

    NTL_RETURN(True)


def SetBlend(self, eBlendType, fBlendAlpha, fBlendInterval) -> "RwBool":
    NTL_FUNCTION("CNtlAnimLayer::SetBlend()")

    #m_bBlendChange = TRUE;

    m_DefaultBlendData.eBlendType = eBlendType
    m_DefaultBlendData.fBlendAlpha = fBlendAlpha
    m_DefaultBlendData.fBlendTargetInterval = fBlendInterval

    #m_CurBlendData = m_DefaultBlendData;

    NTL_RETURN(True)

def GetCurrentAnimTime(self) -> "RwReal":
    NTL_FUNCTION("CNtlAnimLayer::GetCurrentAnimTime()")
    pHierarchy = m_AnimChannel[ANIM_CHANNEL_CURRENT].GetHierarchy()
    NTL_ASSERTE(pHierarchy)

    if pHierarchy != None and pHierarchy.currentAnim != None and pHierarchy.currentAnim.pCurrentAnim:
        NTL_RETURN(pHierarchy.currentAnim.currentTime)

    NTL_RETURN(0.)

def GetDurationAnimTime(self) -> "RwReal":
    NTL_FUNCTION("CNtlAnimLayer::GetDurationAnimTime()")
    pHierarchy = m_AnimChannel[ANIM_CHANNEL_CURRENT].GetHierarchy()
    NTL_ASSERTE(pHierarchy)

    if pHierarchy != None and pHierarchy.currentAnim != None and pHierarchy.currentAnim.pCurrentAnim:
        NTL_RETURN(pHierarchy.currentAnim.pCurrentAnim.duration)

    NTL_RETURN(0.)

def SetCurrentAnimTime(self, fCurrTime) -> None:
    NTL_FUNCTION(__FUNCTION__)

    pHierarchy = m_AnimChannel[ANIM_CHANNEL_CURRENT].GetHierarchy()
    NTL_ASSERTE(pHierarchy)

    if pHierarchy != None and pHierarchy.currentAnim != None and pHierarchy.currentAnim.pCurrentAnim:
        RpHAnimHierarchySetCurrentAnimTime(pHierarchy, fCurrTime)
        RpHAnimHierarchyCopy(m_pBaseHierarchy, pHierarchy)

    NTL_RETURNVOID()


def GetCurrentAnimEnd(self) -> "RwBool":
    return m_AnimChannel[ANIM_CHANNEL_CURRENT].GetAnimEnd()

def IsBlendEnable(self) -> "RwBool":
    if m_CurBlendData.fBlendTargetInterval > NTL_EPSILON:
        return True

    return False

def OnAfterAnimEventRun(self) -> None:
    # When a skill cancel event is triggered, all the events in the back are processed at once.
    # VE, Sound except
    if m_pCallBack and not m_AnimChannel[ANIM_CHANNEL_CURRENT].GetAnimEnd():
        pCurInstanceAnimData = m_AnimChannel[ANIM_CHANNEL_CURRENT].GetAnimData()
        fAnimTime = GetCurrentAnimTime()
        for each(SEventAnim* pEventAnim in pCurInstanceAnimData.pTypeAnimData.vecAnimEvent)
            if pEventAnim.eEventID != EVENT_ANIM_VISUAL_EFFECT and pEventAnim.eEventID != EVENT_ANIM_VISUAL_SOUND and pEventAnim.fTime >= fAnimTime:
                m_pCallBack.Call(pEventAnim)
