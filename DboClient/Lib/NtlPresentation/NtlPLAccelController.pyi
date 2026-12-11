# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLAccelController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLAccelController.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLAccelController
# Author		: agebreak
# Copyright		: (주)NTL
# Date			: 2007. 12. 29
# Abstract		: 가속도 계산용 컨트롤러
#
# Desc         : UI의 슬라이드등에서 사용되는 가속도 계산용 컨트롤러
#

# pragma once: Python only imports a module once, so this is now a feature

#/ 가속도 계산 컨트롤러
class CNtlPLAccelController:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetAccel(self, fStartVal, fEndVal, fStartVelocity, fAccel) -> None: ...  #/ 값을 설정한다.
    def Update(self, fElapsed) -> "RwBool": ...  #/< 업데이트
    def Stop(self) -> None: ...
    def GetCurrentValue(self) -> "RwReal":  #/< 현재값
        return m_fCurrentVal
    def GetCurrentVelocity(self) -> "RwReal":  #/< 현재 속도
        return m_fCurrVel
    def GetCurrentProgress(self) -> "RwReal": ...  #/< 0.0(시작) ~ 1.0(끝) 기준의 현재 진행

    # protected:  (we are all consenting adults here)
    self.m_fStartVal: "RwReal" = None  #/< 시작값
    self.m_fEndVal: "RwReal" = None  #/< 끝값
    self.m_fCurrentVal: "RwReal" = None  #/< 현재값
    self.m_fStartVelocity: "RwReal" = None  #/< 시작 속도
    self.m_fAccel: "RwReal" = None  #/< 가속도
    self.m_fCurrVel: "RwReal" = None  #/< 현재 속도
    self.m_fCurrProgress: "RwReal" = None  #/< 현재 진행치 ( 0.0f ~ 1.0f )
    self.m_bUpdate: "RwBool" = None  #/< 업데이트 유무 플래그
