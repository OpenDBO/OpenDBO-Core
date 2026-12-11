# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlShareTargetMark.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlShareTargetMark.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlSimulation
# \brief 공유 타겟 마크를 관리하는 클래스
#
# \date 2009-08-13
# \author agebreak
class CNtlShareTargetMark:
    # public:  (we are all consenting adults here)
    # 공유 타겟 타입
    class EShareTargetType(IntEnum):
        SHARE_TARGET_NORMAL = auto()
        SHARE_TARGET_TARGET = auto()
        SHARE_TARGET_ATTACK = auto()
        SHARE_TARGET_NONE = auto()

    def __init__(self, pSobObject): ...
    def __del__(self): ...

    def CreateShareTargetMark(self, bySlot, type) -> None: ...  #/< 공유타겟 마크를 생성한다.
    def DeleteShareTargetMark(self) -> None: ...  #/< 공유타겟 마크를 해제한다.
    def IsShareTargeting(self) -> "RwBool": ...  #/< 공유타겟이 설정되어있는지를 반환한다.
    def GetSlot(self) -> "RwUInt8":  #/< 현재 설정된 슬롯을 반환한다.
        return m_bySlot

    # protected:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)
    self.m_pSobObj: "CNtlSob" = None  #/< 공유타겟이 붙을 메인 엔티티
    self.m_pShareTargetMark: "CNtlPLEntity" = None  #/< 공유타겟 이펙트
    self.m_bySlot: "RwUInt8" = None  #/< 공유타겟 넘버(슬롯)
    self.m_type: "EShareTargetType" = None  #/< 공유타겟 타입
