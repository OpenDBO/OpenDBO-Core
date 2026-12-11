# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusPlayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusPlayer.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusPlayer.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by NTL CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

import rphanim  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rtdict  # surely this is on PyPI

from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLResource import *  # noqa: F403 (it is fine)

import vector  # surely this is on PyPI

from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)

#
# \ingroup Venus
# \brief Event Layer에서 사용하는 캐릭터 객체
# \date 2006-08-02
# \author agebreak
class CVenusPlayer:
    # public:  (we are all consenting adults here)
    class FADE_OUT_TYPE(IntEnum):
        FADE_OUT_NONE = auto()
        FADE_OUT_DELEETE = auto()
        FADE_OUT_STOP = auto()
        FADE_OUT_BALL = auto()

    @dataclass  # was a struct
    class EVENT:
        self.strEffectName: "str" = None
        self.nBoneIndex: "RwInt32" = None

        self.bFadeIn: "RwBool" = None
        self.bFadeOut: "RwBool" = None
        self.fFadeInTime: "RwReal" = None
        self.fFadeOutTime: "RwReal" = None
        self.nFadeOutType: "RwInt32" = None

        self.pEffectEntity: "CNtlPLEntity" = None
    svdef_EVENT = list

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> None: ...
    def Delete(self) -> None: ...
    def DeleteEffectEntity(self) -> None: ...

    def CopyData(self, pSrcPlayer) -> None: ...

    def InitializeEvent(self, pEvent) -> None: ...

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def SetWorldMatrix(self, matWorld) -> None: ...

    def GetNumNode(self) -> "RwInt32": ...  #/< Bone의 개수를 반환한다.
    def GetBoneName(self, nIndex) -> "RwChar": ...  #/< Bone의 이름을 반환한다.
    def GetNodeMatrix(self, nNode) -> "RwMatrix": ...

    def Save(self, pFile) -> "RwBool": ...
    def Load(self, pFile) -> "RwBool": ...

    def GetEvent(self, nIndex) -> "CVenusPlayer.EVENT":
        return m_svEvent[nIndex]

    # Get/Set 메소드
    def GetClumpName(self) -> "str":  #/< Clump 이름을 반환한다.
        return m_strClumpName
    def SetClumpName(self, strClumpName) -> None:  #/< Clump 이름을 설정한다.
        m_strClumpName = strClumpName

    def GetAnimationName(self) -> "str":  #/< Animation 이름을 반환한다.
        return m_strAnimationName
    def SetAnimationName(self, strAnimName) -> None:  #/< Animation 이름을 설정한다.
        m_strAnimationName = strAnimName

    def GetAnimationResource(self) -> "CNtlPLResource":  #/< Animation Resource를 반환한다.
        return m_pAnimationResource

    def GetEventVector(self) -> "svdef_EVENT":  #/< Event Vector를 반환한다.
        return m_svEvent

    def GetAnimCurrentTime(self) -> "RwReal":  #/< 현재 애니메이션 시간을 반환한다.
        return m_fCurrentTime
    def GetMaxTime(self) -> "RwUInt32":  #/< MaxTime를 반환한다.
        return m_nMaxTime

    # protected:  (we are all consenting adults here)
    def DeleteEvent(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_svEvent: "svdef_EVENT" = None  #/< Event 객체들의 Vector

    self.m_strClumpName: "str" = None  #/< Clump Name
    self.m_strAnimationName: "str" = None  #/< Animation Name

    self.m_pClumpResource: "CNtlPLResource" = None  #/< Clump Resource
    self.m_pAnimationResource: "CNtlPLResource" = None  #/< Animation Resource
    self.m_pBaseHierarchy: "RpHAnimHierarchy" = None  #/< 캐릭터 모델의 Hierarchy

    self.m_fLifeTime: "RwReal" = None

    self.m_fCurrentTime: "RwReal" = None
    self.m_nMaxTime: "RwUInt32" = None
    self.m_pToonData: "SToonData" = None  #/< 툰이 적용된 메시를 위한 툰 정보
