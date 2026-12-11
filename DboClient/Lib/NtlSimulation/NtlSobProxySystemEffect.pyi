# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobProxySystemEffect.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobProxySystemEffect.h` (167 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSoundDefines import *  # noqa: F403 (it is fine)

CNtlSobProxy = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntityAlphaWeightBlend = object  # forward declaration (python: "what is a forward declaration")

#////////////////////////////////////////////////////////////////////////
class CNtlSobProxySystemEffect:
    # public:  (we are all consenting adults here)
    class EProxySystemEffectType(IntEnum):
        PROXY_SYSTEM_EFFECT_ALPHA_BLEND = auto()
        PROXY_SYSTEM_EFFECT_COLOR = auto()
        PROXY_SYSTEM_EFFECT_COLOR_FLICKER = auto()
        PROXY_SYSTEM_EFFECT_COLOR_ADD = auto()
        PROXY_SYSTEM_EFFECT_SCALE = auto()

        PROXY_SYSTEM_EFFECT_COUNT = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pSobProxy): ...
    def __del__(self): ...

    def Enter(self) -> None:
        pass
    def Exit(self) -> None:
        pass
    def Update(self, fElapsed) -> None:
        pass

    def IsFinish(self) -> "RwBool":
        return False
    def IsCalcWeightValue(self) -> "RwBool":
        return False

    def GetType(self) -> "EProxySystemEffectType":
        return m_eType

    def SetExtraSound(self, hSound) -> None:  #/< 추가 사운드 핸들을 설정한다.
        m_hSound = hSound

    # protected:  (we are all consenting adults here)
    self.m_pSobProxy: "CNtlSobProxy" = None
    self.m_eType: "EProxySystemEffectType" = None
    self.m_hSound: "SOUND_HANDLE" = None  #/< 추가 사운드 핸들

#////////////////////////////////////////////////////////////////////////
class CNtlSobProxySystemEffectAlphaBlend(CNtlSobProxySystemEffect):
    # private:  (we are all consenting adults here)

    self.m_pWeightAlpha: "CNtlPLEntityAlphaWeightBlend" = None
    self.m_bExceptDecorationProxy: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, pSobProxy): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def IsFinish(self) -> "RwBool": ...
    def IsCalcWeightValue(self) -> "RwBool": ...

    def GetWeightValue(self) -> "RwReal": ...

    def IsExceptDecorationProxy(self) -> "RwBool": ...

    def SetData(self, fWeightAlpha, fLifeTime, bLoop, bExceptDecorationProxy=False) -> None: ...
    def SetData(self, fStartWeightAlpha, fEndWeightAlpha, fBlendTime, fLifeTime, bLoop, bExceptDecorationProxy=False) -> None: ...

#////////////////////////////////////////////////////////////////////////

class CNtlSobProxySystemEffectColor(CNtlSobProxySystemEffect):
    # protected:  (we are all consenting adults here)

    self.m_byRed: "RwUInt8" = None
    self.m_byGreen: "RwUInt8" = None
    self.m_byBlue: "RwUInt8" = None

    self.m_fWeightRed: "RwReal" = None
    self.m_fWeightGreen: "RwReal" = None
    self.m_fWeightBlue: "RwReal" = None

    self.m_byUpdateCount: "RwUInt8" = None

    self.m_bAddColorFlag: "RwBool" = None  #/< 색상을 블렌드가 아닌 더할지 유무 플래그

    # protected:  (we are all consenting adults here)
    def SetWeightValue(self, fWeightRed, fWeightGreen, fWeightBlue) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, pSobProxy): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def IsFinish(self) -> "RwBool": ...
    def IsCalcWeightValue(self) -> "RwBool": ...

    def GetWeightValue(self, fWeightRed, fWeightGreen, fWeightBlue) -> None: ...
    def SetData(self, byRed, byGreen, byBlue, bAddColor=False) -> None: ...
    def IsAddColorFlag(self) -> "RwBool":
        return m_bAddColorFlag


#////////////////////////////////////////////////////////////////////////
class CNtlSobProxySystemEffectColorFlickering(CNtlSobProxySystemEffectColor):
    # private:  (we are all consenting adults here)

    self.m_bOn: "RwBool" = None
    self.m_fTime: "RwReal" = None
    self.m_fFlickerTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, pSobProxy): ...
    def __del__(self): ...


    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def IsCalcWeightValue(self) -> "RwBool": ...

    def SetData(self, byRed, byGreen, byBlue, fFlickerTime) -> None: ...

#////////////////////////////////////////////////////////////////////////
#/ 크기를 변경하는 이펙트
class CNtlSobProxySystemEffectScale(CNtlSobProxySystemEffect):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pSobProxy): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def IsFinish(self) -> "RwBool": ...
    def IsCalcWeightValue(self) -> "RwBool": ...

    def GetWeightValue(self) -> "RwReal": ...
    def SetData(self, fEndScale, fTime) -> None: ...  #/< 스케일 변경과 시간을 설정한다.

    # protected:  (we are all consenting adults here)
    self.m_fWeightValue: "RwReal" = None  #/< 현재값
    self.m_fStartValue: "RwReal" = None  #/< 시작값
    self.m_fEndValue: "RwReal" = None  #/< 끝값
    self.m_fTime: "RwReal" = None  #/< 시간
    self.m_fElapsedTime: "RwReal" = None  #/< 총 경과한 시간
    self.m_bFinish: "RwBool" = None  #/< 적용이 끝났는지 여부
