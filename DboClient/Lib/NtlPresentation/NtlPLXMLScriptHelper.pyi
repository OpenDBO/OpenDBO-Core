# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLXMLScriptHelper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLXMLScriptHelper.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlSharedCommon import *  # noqa: F403 (it is fine)
from NtlAnimEventData import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)

#
# \ingroup NtlPresentation
# \brief Model Tool에 사용되는 XML Script중 Event들은 서로 공통된다.
# 이러한 공통된 이벤트를 저장하기 위한 공통된 코드를 모아놓기 위한 Helper 클래스
# \date 2007-10-25
# \author agebreak
class CNtlPLXMLScriptHelper(CNtlXMLDoc):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 공통되는 이벤트 저장/로드 헬퍼 함수들
    def SaveTMQEvent(self, pElemEvent, pEventTMQ) -> "RwBool": ...  #/< TMQ Event를 Save 한다.
    def LoadTMQEvent(self, pNodeEvent, pEventTMQ) -> "RwBool": ...

    def SaveAlphaEvent(self, pElemEvent, pEventAlpha) -> "RwBool": ...  #/< Alpha Event를 Save 한다.
    def LoadAlphaEvent(self, pNodeEvent, pEventAlpha) -> "RwBool": ...  #/< Alpha Event를 Load 한다.

    def SaveExplosionEvent(self, pElemEvent, pEventExplosion) -> "RwBool": ...  #/< 폭발 이벤트를 Save한다.
    def LoadExplosionEvent(self, pNodeEvent, pEventExplosion) -> "RwBool": ...  #/< 폭발 이벤트를 Load한다.

    def SaveSoundEvent(self, pElemEvent, pEventSound) -> "RwBool": ...  #/< Sound Event를 저장한다.
    def LoadSoundEvent(self, pNodeEvent, pEventSound) -> "RwBool": ...  #/< Sound Event를 로드한다.

    def SaveEffectEvent(self, pElemEvent, pEventEffect) -> "RwBool": ...  #/< 비주얼 이펙트 이벤트를 저장한다.
    def LoadEffectEvent(self, pNodeEvent, pEventEffect) -> "RwBool": ...  #/< 비주얼 이펙트 이벤트를 로드한다.

    def SaveAnimData(self, pElemAnimData, pAnimData) -> "RwBool": ...  #/< 애니메이션 데이터를 저장한다.
    def LoadAnimData(self, pNodeAnimData, pAnimData) -> "RwBool": ...  #/< 애니메이션 데이터를 로드한다.

    # 내부 헬퍼 함수들
    def SaveAttribute(self, pElem, szKey, nInt) -> None: ...  #/< Int형을 Attribute에 저장한다.
    def SaveAttribute(self, pElem, szKey, nInt) -> None: ...  #/< Int형을 Attribute에 저장한다.
    def SaveAttribute(self, pElem, szKey, fFloat) -> None: ...  #/< float형을 Attribute에 저장한다.
    def SaveAttribute(self, pElem, szKey, szChar) -> None: ...  #/< char형을 Attribute에 저장한다.
    def SaveAttribute(self, pElem, szKey, v3d) -> None: ...  #/< RwV3d형을 Attribute에 저장한다.
    def SaveAttribute(self, pElem, szKey, v2d) -> None: ...  #/< RwV2d형을 Attribute에 저장한다.
    def SaveAttribute(self, pElem, szKey, rgba) -> None: ...

    # protected:  (we are all consenting adults here)
    self.wBuf = [None] * 128  # was WCHAR[128]
    self.szBuf = [None] * 128  # was char[128]
