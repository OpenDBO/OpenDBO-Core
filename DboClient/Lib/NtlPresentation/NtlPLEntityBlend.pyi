# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEntityBlend.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEntityBlend.h` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLEntityBlend.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2007. 11. 05
# Abstract		: Presentation object entity blend class
#
# Desc         :
#


# #ifndef __NTL_PLENTITY_BLEND_H__  (preprocessor? i barely know her)
__NTL_PLENTITY_BLEND_H__ = True

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

# Alpha Blend의 가중치 정보를 관리하는 클래스
class CNtlPLEntityAlphaWeightBlend:
    # private:  (we are all consenting adults here)

    class AnonymousEnum4154(IntEnum):
        PLEAW_BLEND = auto()  # 블렌드 중
        PLEAW_END = auto()  # 블렌드가 끝난 상태

    self.m_byBlendType: "RwUInt8" = None
    self.m_fWeightValue: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None

    self.m_fStartWeightValue: "RwReal" = None
    self.m_fEndWeightValue: "RwReal" = None
    self.m_fBlendTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None
    self.m_bLoop: "RwBool" = None

    self.m_bCalcWeightValue: "RwBool" = None
    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def IsCalcWeightValue(self) -> "RwBool": ...
    def IsFinish(self) -> "RwBool": ...

    def SetWeight(self, fWeightValue, fLifeTime=0.0, bLoop=True) -> None: ...
    def SetWeight(self, fStartWeightValue, fEndWeightValue, fBlendTime, fLifeTime, bLoop) -> None: ...

    def GetWeight(self) -> "RwReal":
        return m_fWeightValue

#/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlPLAtomicAlphaWeightBlend(CNtlPLEntityAlphaWeightBlend):
    # private:  (we are all consenting adults here)

    self.m_strName: "str" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def SetWeight(self, pAtomicName, fWeightValue, fLifeTime=0.0, bLoop=True) -> None: ...
    def SetWeight(self, pAtomicName, fStartWeightValue, fEndWeightValue, fBlendTime, fLifeTime, bLoop) -> None: ...

    def GetAtomicName(self) -> "str": ...

def GetAtomicName(self) -> "str":
    return m_strName

#/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# 알파 블렌드 가중치 객체들을 관리하는 컨트롤러
class CNtlPLEntityBlendController:

    # public:  (we are all consenting adults here)
    def __init__(self, pPLEntity): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def AddAlpha(self, fWeightAlpha, fLifeTime=0.0, bLoop=True) -> "CNtlPLEntityAlphaWeightBlend": ...
    def AddAlpha(self, fStartWeightAlpha, fEndWeightAlpha, fBlendTime, fLifeTime, bLoop) -> "CNtlPLEntityAlphaWeightBlend": ...

    def AddAtomicAlpha(self, pAtomicName, fWeightAlpha, fLifeTime=0.0, bLoop=True) -> "CNtlPLAtomicAlphaWeightBlend": ...
    def AddAtomicAlpha(self, pAtomicName, fStartWeightAlpha, fEndWeightAlpha, fBlendTime, fLifeTime, bLoop) -> "CNtlPLAtomicAlphaWeightBlend": ...

    def AddAlphaBlend(self, pAlphaBlend) -> None: ...  #/< 임의의 알파 블렌딩 객체를 리스트에 추가한다.
    def RemoveAlpha(self, pAlphaBlend) -> None: ...
    def RemoveAtomicAlpha(self, pAtomicAlphaBlend) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def UpdateEntityAlpha(self, fElasped) -> None: ...
    def UpdateAtomicAlpha(self, fElapsed) -> None: ...

    def FindAtomicAlphaBlend(self, pAtomicName) -> "CNtlPLAtomicAlphaWeightBlend": ...

    # protected:  (we are all consenting adults here)

    ListAlphaWeightBlend = list
    ListAtomicAlphaWeightBlend = list

    self.m_pPLEntity: "CNtlPLEntity" = None

    self.m_listAlphaBlend: "ListAlphaWeightBlend" = None
    self.m_listAtomicAlphaBlend: "ListAtomicAlphaWeightBlend" = None

def IsFinish(self) -> "RwBool":
    if m_listAlphaBlend.empty() and m_listAtomicAlphaBlend.empty():
        return True

    return False

# #endif
