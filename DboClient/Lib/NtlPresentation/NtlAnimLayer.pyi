# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlAnimLayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlAnimLayer.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLAnimLayer.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2006. 4. 11
# Abstract		: NTL NtlAnimLayer
#
# Desc         :
#

# #ifndef __NTL_PL_ANIM_LAYER_H__  (preprocessor? i barely know her)
__NTL_PL_ANIM_LAYER_H__ = True

from NtlInstanceAnimData import *  # noqa: F403 (it is fine)
from NtlAnimChannel import *  # noqa: F403 (it is fine)
from NtlCallbackWidget import *  # noqa: F403 (it is fine)

class EAnimChannel(IntEnum):
    ANIM_CHANNEL_CURRENT = 0
    ANIM_CHANNEL_NEXT = auto()
    ANIM_CHANNEL_END = auto()

class EBlendType(IntEnum):
    BLEND_MIX = auto()  #/< Current를 Play를 하고 Next를 Play를 하면서 보간을 한다.
    BLEND_TWEEN = auto()  #/< Current를 Stop하고 Next의 Start까지 보간을 한다.

@dataclass  # was a struct
class SBlendData:
    self.fBlendAlpha: "RwReal" = None  #/< Current Blend값(0.f - 1.f)
    self.fBlendTargetAlpha: "RwReal" = None  #/< Target Blend값
    self.fBlendTargetInterval: "RwReal" = None  #/< 변화량
    self.eBlendType: "EBlendType" = None  #/< BlendType

    def __init__(self):
        def eBlendType(self, arg1):
            pass

    # !
    # \Animation
    # Animation의 Blending을 처리하기 위한 Class
    #
    class CNtlAnimLayer:
        # public:  (we are all consenting adults here)
        def __init__(self): ...
        def __del__(self):
            pass

        # protected:  (we are all consenting adults here)
        self.m_pBaseHierarchy: "RpHAnimHierarchy" = None  #/< Base Hierarchy Reference
        self.m_AnimChannel = [None] * ANIM_CHANNEL_END  # was CNtlAnimChannel[ANIM_CHANNEL_END]  #/< Blending은 최대 2개

        self.m_CurBlendData: "SBlendData" = None  #/< 현재 Blend 값
        self.m_DefaultBlendData: "SBlendData" = None  #/< Default Blend 값
        self.m_bBlendChange: "RwBool" = None  #/< Blending 중인지

        self.m_iLastSendEventIndex: "RwInt32" = None  #/< 마지막으로 보낸 Event Index
        self.m_fLastSendEventTime: "RwReal" = None  #/< 마지막으로 보낸 Event를 보낸 시간

        self.m_pCallBack: "CNtlCallbackVPParam1" = None

        # public:  (we are all consenting adults here)
        def Create(self, pBaseHierarchy) -> "RwBool": ...
        def Update(self, fElapsed) -> "RwBool": ...
        def Destroy(self) -> None: ...

        def SetAllAnimation(self, pInstanceAnimData, fStartTime=1., bLoop=True) -> "RwBool": ...
        def SetAnimation(self, pInstanceAnimData, fStartTime=1., bLoop=True, bBlending=True) -> "RwBool": ...
        def SetBlend(self, eBlendType, fBlendAlpha=0., fBlendInterval=0.1) -> "RwBool": ...

        def GetCurrentAnimTime(self) -> "RwReal": ...
        def SetCurrentAnimTime(self, fCurrTime) -> None: ...  #/< 애니메이션의 현재 플레이 타임을 설정한다. (By agebreak 2006.05.01)
        def GetDurationAnimTime(self) -> "RwReal": ...  #/< 애미메이션의 전체 시간

        def GetCurrentAnimEnd(self) -> "RwBool": ...

        def IsBlendEnable(self) -> "RwBool": ...

        def OnAfterAnimEventRun(self) -> None: ...  #/< 현재 시간 이후 Anim Event를 모두 실행시킨다.

        # template <class Callbackclass>  (duck typing has entered the chat)
        def SetCallBack(self, cbclass, EventData) -> None:
            m_pCallBack = NTL_NEW CNtlCallbackVPWidget1<Callbackclass> (cbclass,callback)


# #endif
