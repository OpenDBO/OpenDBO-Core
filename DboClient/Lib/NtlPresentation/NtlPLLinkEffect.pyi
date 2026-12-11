# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLLinkEffect.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLLinkEffect.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlAnimEventData import *  # noqa: F403 (it is fine)

VecLinkEffect = list
#
# \ingroup NtlPresentation
# \brief Link Effect 클래스 (Model에 계속 붙어있는 이펙트)
# \date 2006-07-14
# \author agebreak
class CNtlPLLinkEffect:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def AttachLinkEffect(self, pAttach, pEventLinkEffect) -> "CNtlInstanceEffect": ...
    def DetachLinkEffect(self, pAttach, pLinkEffect) -> "RwBool": ...
    def GetLinkEffectFromName(self, szName) -> "CNtlInstanceEffect": ...  #/< 이름으로 LinkEffect Instance를 검색하여 반환한다. (모델툴에서만 사용)
    def SetVisible(self, bVisible) -> None: ...  #/< 모든 LinkEffect의 Visible을 설정한다.

    # public:  (we are all consenting adults here)
    self.m_vecLinkEffect: "VecLinkEffect" = None  #/< Link Effect Instance들의 벡터
