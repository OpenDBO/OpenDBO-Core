# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLAnimSet.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLAnimSet.cpp` (385 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLAnimSet import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLAnimEvent import *  # noqa: F403 (it is fine)

from NtlPLCharacter import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pMainHierarchy(None),
m_bActiveFlag(False),
m_fOldAnimTime(0.)


def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# Frame의 Hierarchy를 얻어 온다.
# \param *frame 현재 frame
# \param *data return를 할 Hierarchy
def GetChildFrameHierarchy(frame, data) -> "RwFrame":
    hierarchy = *data

    hierarchy = RpHAnimFrameGetHierarchy(frame)
    if hierarchy == None:
        RwFrameForAllChildren(frame, GetChildFrameHierarchy, data)

        return frame

    *data = hierarchy

    return None

#
# Skin에 Hierarchy를 Setting을 한다.
# \param *atomic 현재 atomic
# \param *data Hierarchy
def SetHierarchyForSkinAtomic(atomic, data) -> "RpAtomic":
    RpSkinAtomicSetHAnimHierarchy(atomic, data)
    return atomic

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

#
# AnimSet를 생성을 한다.
# \param *pClump Target Clump
# \param *pDefaultAnim Default Animation(Idle): Hierarchy를 생성하기 위해서 필요
def Create(self, pClump, pDefaultAnim, pOwner) -> None:
    NTL_FUNCTION("CNtlPLAnimSet::Create(RpClump *pClump, RtAnimAnimation *pDefaultAnim)")

    NTL_ASSERT(pClump != None, "pClump = NULL")
    NTL_ASSERT(pDefaultAnim != None, "pDefaultAnim = NULL")

    m_pTargetClump = pClump
    m_pOwner = pOwner

    CreateAnimation(pDefaultAnim)

    NTL_RETURNVOID()

def CreateAnimation(self, pDefaultAnim) -> None:
    NTL_FUNCTION("CNtlPLAnimSet::CreatAnimation(RtAnimAnimaiton *pDefaultAnim)")
    NTL_ASSERT(m_pTargetClump != None, "m_pTargetClump = NULL")
    NTL_ASSERT(pDefaultAnim != None, "pDefaultAnim = NULL")

    #Hierarchy를 얻어온다.
    RwFrameForAllChildren( RpClumpGetFrame(m_pTargetClump), GetChildFrameHierarchy, (void *)&m_pMainHierarchy)

    #Skin에 Hierarchy 정보를 준다.
    RpClumpForAllAtomics( m_pTargetClump, SetHierarchyForSkinAtomic, m_pMainHierarchy)

    #Default Animation를 세팅한다.
    RpHAnimHierarchySetCurrentAnim(m_pMainHierarchy, pDefaultAnim)


    RpHAnimHierarchySetFlags( m_pMainHierarchy, (RpHAnimHierarchyGetFlags(m_pMainHierarchy) | rpHANIMHIERARCHYUPDATELTMS | rpHANIMHIERARCHYUPDATEMODELLINGMATRICES))


    RpHAnimHierarchyAttach(m_pMainHierarchy)
    RpHAnimUpdateHierarchyMatrices(m_pMainHierarchy)

    for i in range(0, ANIM_CHANNEL_END):
        m_Channel[i].pHierarchy = RpHAnimHierarchyCreateFromHierarchy(m_pMainHierarchy, RpHAnimHierarchyGetFlags(m_pMainHierarchy), m_pMainHierarchy.currentAnim.maxInterpKeyFrameSize)

        #Default Anim이 없으면 AddTogether 연산시 에러가 난다.
        RpHAnimHierarchySetCurrentAnim(m_Channel[i].pHierarchy, pDefaultAnim)
    m_eBlendType = BLEND_TWEEN
    m_bAnimChanging = False

    m_fDefaultBlendAlpha = 0.
    m_fDefaultBlendTargetAlpha = 1.
    m_fDefaultBlendTargetInterval = 0.1

    m_bActiveFlag = True
    NTL_RETURNVOID()

#
# AnimSet를 Destory 한다.
def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLAnimSet::Destroy")

    for i in range(0, ANIM_CHANNEL_END):
        if m_Channel[i].pHierarchy:
            RpHAnimHierarchyDestroy(m_Channel[i].pHierarchy)

    m_pTargetClump = None
    NTL_RETURNVOID()

def SendAnimEnd(self) -> None:
    msg: "SAnimMsg" = None
    animEnd: "SEventAnimEnd" = None
    msg.id = EVENT_ANIM_END
    msg.pEventData = animEnd
    animEnd.uiAnimKey = m_Channel[ANIM_CHANNEL_CURRENT].uiAnimKey
    m_pOwner.HandleEvent(msg)

def SendAnimHit(self) -> None:
    msg: "SAnimMsg" = None
    animHit: "SEventAnimHit" = None
    msg.id = EVENT_ANIM_HIT
    msg.pEventData = animHit
    m_pOwner.HandleEvent(msg)

def SendFootStep(self) -> None:
    msg: "SAnimMsg" = None
    msg.id = EVENT_ANIM_FOOT_STEP
    msg.pEventData = None
    m_pOwner.HandleEvent(msg)

#
# AnimSet를 Update를 하는 함수이며 2개의 Animation
# 간의 Blend를 처리를 한다.
# \param fElapsed 이전 시간에서 경과된 시간
def Update(self, fElapsed) -> None:
    NTL_FUNCTION("CNtlPLAnimSet::Update")
    if m_pTargetClump and m_bActiveFlag:
        fCurrentElapsed = fElapsed * m_Channel[ANIM_CHANNEL_CURRENT].fAnimSpeed
        fNextElapsed = fElapsed * m_Channel[ANIM_CHANNEL_NEXT].fAnimSpeed

        fCurrentAnimTime = m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy.currentAnim.currentTime+fCurrentElapsed
        fDurationAnimTime = m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy.currentAnim.pCurrentAnim.duration

        # #ifndef _CHARACTER_TOOL_  (preprocessor? i barely know her)
        pAnimData = m_Channel[ANIM_CHANNEL_CURRENT].pAnimData
        if pAnimData and not pAnimData.vecEvent.empty():
            for i in range(0, pAnimData.vecEvent.size()):
                #if( pAnimData->vecEvent[i].id == EVENT_ANIM_HIT &&
                if pAnimData.vecEvent[i].fTime > m_fOldAnimTime and pAnimData.vecEvent[i].fTime < fCurrentAnimTime:
                    if pAnimData.vecEvent[i].id == EVENT_ANIM_HIT:
                        SendAnimHit()
                    elif pAnimData.vecEvent[i].id == EVENT_ANIM_FOOT_STEP:
                        SendFootStep()

        if fCurrentAnimTime > fDurationAnimTime:
            if m_Channel[ANIM_CHANNEL_CURRENT].bLoop == False:
                fEndTimeRange = fDurationAnimTime - m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy.currentAnim.currentTime
                if fEndTimeRange >= 0. and m_Channel[ANIM_CHANNEL_CURRENT].bNotLoopEnd == False:
                    if fEndTimeRange != 0.:
                        if not m_bAnimChanging or (m_bAnimChanging and m_eBlendType == BLEND_MIX):
                            RpHAnimHierarchyAddAnimTime(m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy, fEndTimeRange)

                        RpHAnimHierarchyUpdateMatrices(m_pMainHierarchy)
                        m_fOldAnimTime = m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy.currentAnim.currentTime

                    SendAnimEnd()

                    m_Channel[ANIM_CHANNEL_CURRENT].bNotLoopEnd = True
                if not m_bAnimChanging:
                    NTL_RETURNVOID()
            else:
                #if( m_Channel[ANIM_CHANNEL_CURRENT].pAnimData->strAnimFileName == "A_HFI_M_Jump_start.anm")
                SendAnimEnd()
        # #endif
        if not m_bAnimChanging or (m_bAnimChanging and m_eBlendType == BLEND_MIX):
            RpHAnimHierarchyAddAnimTime(m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy, fCurrentElapsed)

        if m_bAnimChanging and m_eBlendType == BLEND_MIX:
            RpHAnimHierarchyAddAnimTime(m_Channel[ANIM_CHANNEL_NEXT].pHierarchy, fNextElapsed)

        if m_bAnimChanging:
            RpHAnimHierarchyBlend(m_pMainHierarchy, m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy, m_Channel[ANIM_CHANNEL_NEXT].pHierarchy, m_fBlendAlpha)

            timeDelta = Min( 1.0, fElapsed / m_fBlendTargetInterval)
            alphaDelta = (m_fBlendTargetAlpha - m_fBlendAlpha) * timeDelta

            m_fBlendAlpha += alphaDelta

            m_fBlendTargetInterval -= fElapsed
            m_fBlendTargetInterval = Max(m_fBlendTargetInterval, 0.)

            if m_fBlendTargetInterval == 0.:
                m_bAnimChanging = False
                m_fBlendAlpha = 0.

                #Next Animation의 상태 및 Ani 정보를 Current로 옮긴다.
                RpHAnimHierarchySetCurrentAnim( m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy, RpHAnimHierarchyGetCurrentAnim(m_Channel[ANIM_CHANNEL_NEXT].pHierarchy) )
                animTime = m_Channel[ANIM_CHANNEL_NEXT].pHierarchy.currentAnim.currentTime
                RpHAnimHierarchySetCurrentAnimTime(m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy, animTime)

                RpHAnimHierarchyCopy(m_pMainHierarchy, m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy)
                m_Channel[ANIM_CHANNEL_CURRENT].bLoop = m_Channel[ANIM_CHANNEL_NEXT].bLoop
                m_Channel[ANIM_CHANNEL_CURRENT].bNotLoopEnd = m_Channel[ANIM_CHANNEL_NEXT].bNotLoopEnd
                m_Channel[ANIM_CHANNEL_CURRENT].uiAnimKey = m_Channel[ANIM_CHANNEL_NEXT].uiAnimKey
                m_Channel[ANIM_CHANNEL_CURRENT].pAnimData = m_Channel[ANIM_CHANNEL_NEXT].pAnimData
                m_Channel[ANIM_CHANNEL_CURRENT].fAnimSpeed = m_Channel[ANIM_CHANNEL_NEXT].fAnimSpeed
        else:
            RpHAnimHierarchyCopy(m_pMainHierarchy, m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy)

        RpHAnimHierarchyUpdateMatrices(m_pMainHierarchy)
        m_fOldAnimTime = m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy.currentAnim.currentTime
    NTL_RETURNVOID()
#
# Animation를 Change를 한다.
# \param *pAnim 현재 Play를 할 RtAnimation
# \param bLoop Loop Animation인가(이부분은 아직 코딩 안함)
def SetChangeAnimation(self, pAnimData, bLoop, uiAnimKey) -> None:
    NTL_FUNCTION("CNtlPLAnimSet::SetChangeAnimation")
    NTL_ASSERT(pAnimData != None, "pAnimData == NULL")

    if m_pTargetClump and m_bActiveFlag:
        if m_bAnimChanging == False:
            RpHAnimHierarchySetCurrentAnim(m_Channel[ANIM_CHANNEL_NEXT].pHierarchy, pAnimData.pAnimRes.GetData())
        else:
            #Next Animation의 상태 및 Ani 정보를 Current로 옮긴다.
            RpHAnimHierarchySetCurrentAnim( m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy, RpHAnimHierarchyGetCurrentAnim(m_Channel[ANIM_CHANNEL_NEXT].pHierarchy) )

            animTime = m_Channel[ANIM_CHANNEL_NEXT].pHierarchy.currentAnim.currentTime
            RpHAnimHierarchySetCurrentAnimTime(m_Channel[ANIM_CHANNEL_CURRENT].pHierarchy, animTime)
            RpHAnimHierarchySetCurrentAnim(m_Channel[ANIM_CHANNEL_NEXT].pHierarchy, pAnimData.pAnimRes.GetData())

        m_Channel[ANIM_CHANNEL_NEXT].bLoop = bLoop
        m_Channel[ANIM_CHANNEL_NEXT].uiAnimKey = uiAnimKey
        m_Channel[ANIM_CHANNEL_NEXT].pAnimData = pAnimData
        m_Channel[ANIM_CHANNEL_NEXT].bNotLoopEnd = False
        m_Channel[ANIM_CHANNEL_NEXT].fAnimSpeed = 1.
        m_fBlendAlpha = m_fDefaultBlendAlpha
        m_bAnimChanging = True
        m_eBlendType = BLEND_TWEEN

        m_fBlendTargetAlpha = m_fDefaultBlendTargetAlpha
        m_fBlendTargetInterval = m_fDefaultBlendTargetInterval
    NTL_RETURNVOID()


def SetChangeChannelAnimation(self, eChannel, pAnim) -> None:
    RpHAnimHierarchySetCurrentAnim(m_Channel[eChannel].pHierarchy, pAnim)

#
#
# \param blendType BlendType
# \param fBlendTargetAlpha    변해야 할 Blend의 값(0 - 1)
# \param fBlendTargetInterval TargetAlpha까지 Blend가 되어질 시간(초)
# \return
def SetChangeBlend(self, blendType, fBlendTargetAlpha, fBlendTargetInterval) -> "RwBool":
    NTL_FUNCTION("CNtlPLAnimSet::SetChangeBlend")
    if m_bAnimChanging:
        m_eBlendType = blendType
        m_fBlendTargetAlpha = fBlendTargetAlpha
        m_fBlendTargetInterval = fBlendTargetInterval
    else:
        NTL_RETURN(False)

    NTL_RETURN(True)

def SetChangeAnimSpeed(self, fSpeed) -> "RwBool":
    NTL_FUNCTION("CNtlPLAnimSet::SetChangeAnimSpeed")
    NTL_ASSERT(fSpeed > 0., "fSpeed <= 0")
    if m_bAnimChanging:
        m_Channel[ANIM_CHANNEL_NEXT].fAnimSpeed = fSpeed
    else:
        NTL_RETURN(False)

    NTL_RETURN(True)
