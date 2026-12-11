# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceTrailSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceTrailSystem.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlInstanceTraceSystem import *  # noqa: F403 (it is fine)

#
# \ingroup NtlPresentation
# \brief Particle및 Mesh System의 꼬리 부분을 표현하기 위한 이펙트 클래스. TraceSystem에서 상속받아서 만든다.
# \date 2006-12-29
# \author agebreak
class CNtlInstanceTrailSystem(CNtlInstanceTraceSystem):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # new/delete override
    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    # Create/Delete override
    def Create(self, pComponentSystem, pEmitterTrail) -> "RwBool": ...
    def Delete(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def Reset(self) -> None: ...

    def CreateEdge(self) -> None: ...  #/< 새로운 Edge를 추가한다.
    def SetEdgePoint(self) -> None: ...  #/< Edge 위치를 설정한다.

    # protected:  (we are all consenting adults here)
    self.m_pEmitterTrail: "SNtlPrtStdEmitterTrail" = None  #/< Trail 생성 정보를 가지고 있는 프로퍼티 객체
    self.m_pAttachComponent: "CNtlInstanceComponentSystem" = None  #/< Trail이 부착될 InstanceComponentSystem 객체

    self.m_vPrevTrailPoint: "RwV3d" = None  #/< 이전 프레임에 계산한 Trail Point;
