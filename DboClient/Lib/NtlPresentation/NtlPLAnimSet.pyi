# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLAnimSet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLAnimSet.h` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLAnimSet.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 8. 20
# Abstract		: NTL PLAnimSet
#
# Desc         :
#
# #ifndef _CNTL_PL_ANIM_SET_  (preprocessor? i barely know her)
_CNTL_PL_ANIM_SET_ = True

#
# #include <rwcore.h>
# #include <rtanim.h>
# #include <rpworld.h>
# #include <rtquat.h>
# #include <rtanim.h>
# #include <rphanim.h>
# #include <vector>

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLCharacterAnimTable import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# Animation 관련 처리하는 Class 이다.
#

class EAnimChannel(IntEnum):
    ANIM_CHANNEL_CURRENT = 0
    ANIM_CHANNEL_NEXT = auto()
    ANIM_CHANNEL_END = auto()

class EBlendType(IntEnum):
    BLEND_MIX = auto()  #이전의 Animation를 Play를 하고, 현재의 Animation도 Play를 하면서 보간을 한다.
    BLEND_TWEEN = auto()  #이전의 Animation은 멈추고, 현재의 Animation의 Start까지 보간을 한다.


@dataclass  # was a struct
class SAnimChannel:
    self.pHierarchy: "RpHAnimHierarchy" = None
    self.bLoop: "RwBool" = None  #loop로 작동을 해야 하는 Animation 인지
    self.bNotLoopEnd: "RwBool" = None  #loop가 아닌 Animation이 끝났는지
    self.fAnimSpeed: "RwReal" = None  #Animation Speed
    self.uiAnimKey: "int" = None

    self.pAnimData: "SAnimData" = None

    def __init__(self):
        pHierarchy = None
        bLoop = False
        pAnimData = None
        bNotLoopEnd = False
        fAnimSpeed = 1.

CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
class CNtlPLAnimSet:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    # private:  (we are all consenting adults here)
    self.m_pTargetClump: "RpClump" = None  #Target Clump
    self.m_pOwner: "CNtlPLCharacter" = None  #현재 Class를 소유하는 Class

    self.m_pMainHierarchy: "RpHAnimHierarchy" = None  #Character Main Hierarchy


    self.m_Channel = [None] * ANIM_CHANNEL_END  # was SAnimChannel[ANIM_CHANNEL_END]  #AnimChannel
    self.m_eBlendType: "EBlendType" = None

    self.m_fBlendAlpha: "RwReal" = None  # Blend 값 (0.. 1)
    self.m_fBlendTargetAlpha: "RwReal" = None  # Target Blend
    self.m_fBlendTargetInterval: "RwReal" = None  # Blend 될 시간(초)

    self.m_bAnimChanging: "RwBool" = None

    self.m_fDefaultBlendAlpha: "RwReal" = None
    self.m_fDefaultBlendTargetAlpha: "RwReal" = None
    self.m_fDefaultBlendTargetInterval: "RwReal" = None

    self.m_bActiveFlag: "RwBool" = None

    self.m_fOldAnimTime: "RwReal" = None
    # private:  (we are all consenting adults here)
    def SendAnimEnd(self) -> None: ...
    def SendAnimHit(self) -> None: ...
    def SendFootStep(self) -> None: ...

    # public:  (we are all consenting adults here)
    def Create(self, pClump, pDefaultAnim, pOwner) -> None: ...
    def CreateAnimation(self, pDefaultAnim) -> None: ...


    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def SetChangeAnimation(self, pAnimData, bLoop, uiAnimKey) -> None: ...
    def SetChangeChannelAnimation(self, eChannel, pAnim) -> None: ...

    def SetChangeBlend(self, blendType, fBlendTargetAlpha=1., fBlendTargetInterval=0.1) -> "RwBool": ...
    def SetChangeAnimSpeed(self, fSpeed=1.) -> "RwBool": ...

    def GetHierarchy(self) -> "RpHAnimHierarchy":
        NTL_ASSERTE(m_pMainHierarchy != None)
        return m_pMainHierarchy

# #endif
