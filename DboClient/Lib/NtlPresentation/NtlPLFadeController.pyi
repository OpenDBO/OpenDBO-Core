# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLFadeController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLFadeController.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLFadeController.h
# Author		: agebreak
# Copyright		: (주)NTL
# Date			: 2007. 11. 21
# Abstract		: Fade In/Out용 값을 위한 컨트롤러
#
# Desc         : Entity에는 AlphaWeight라는 컨트롤러가 있지만, Entity외에는
# 적용할 수 없기 때문에 새로 만든다.
#

# pragma once: Python only imports a module once, so this is now a feature

#/ Fade 값 계산용 컨트롤러
class CNtlPLFadeController:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Set(self, fOrgValue, fDestValue, fFadeTime) -> None: ...
    def Update(self, fElapsedTime) -> None: ...

    def GetValue(self) -> "RwReal":  #/< 현재의 Fade 값을 반환한다.
        return m_fValue
    def IsEnd(self) -> "RwBool":  #/< Fade가 끝났는지를 반환한다.
        return m_bEnd

    # protected:  (we are all consenting adults here)
    self.m_fOrgValue: "RwReal" = None  #/< 원본값
    self.m_fDestValue: "RwReal" = None  #/< 끝값
    self.m_fValue: "RwReal" = None  #/< 현재값
    self.m_fFadeTime: "RwReal" = None  #/< Fade Time
    self.m_fTime: "RwReal" = None  #/< 현재 Time
    self.m_bEnd: "RwBool" = None  #/< Fade가 끝났는지 여부
