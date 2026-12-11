# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLRefractionEffect.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLRefractionEffect.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

@dataclass  # was a struct
class WaveElement:
    self.v2Pos: "RwV2d" = None  #굴절파발생지점
    self.fRound: "RwReal" = None  #파가번지는최대반지름
    self.fMaxHeight: "RwReal" = None  #파의최초높이(z값)
    self.fDelta: "RwReal" = None  #현재진행된시간(및현재파의반지름)

#
# \ingroup NtlPresentation
# \brief 화면의 굴절 반사 이펙트 클래스
#
# \date 2008-08-20
# \author agebreak
class CNtlPLRefractionEffect:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self, pVertices, nVertexCount) -> None: ...
    def Update(self, fElapsedTime) -> None: ...

    def InsertWave(self, fX, fY, fRound, fMaxHeight) -> None: ...

    # protected:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)
    list m_listWaveElement  #/< 파동원 리스트
    self.m_nVertexCnt: "RwInt32" = None
    self.m_pVertices: "RwIm2DVertex" = None
    self.m_pUVVerticesOrg: "RwV2d" = None
