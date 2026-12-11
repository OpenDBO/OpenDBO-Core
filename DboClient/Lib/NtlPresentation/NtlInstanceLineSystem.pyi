# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceLineSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceLineSystem.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlInstanceImVertexSystem import *  # noqa: F403 (it is fine)
from NtlResourceLineSystem import *  # noqa: F403 (it is fine)

#/ LineSystem의 평면을 구성하는 정보를 가진 구조체
@dataclass  # was a struct
class SLineSystemVertex:
    self.vStrartPoint: "RwV3d" = None  #/< 시작점의 위치
    self.vUpdatePoint: "RwV3d" = None  #/< 업데이트 되는 끝점의 위치
    self.vDir: "RwV3d" = None  #/< 나아가는 방향
    self.imVertices = [None] * 6  # was RwIm3DVertex[6]  #/< Line을 구성하는 6개의 버텍스의 포인터
    self.fLifeTime: "RwReal" = None  #/< 라인의 Life Time
    self.vLineSize: "RwV2d" = None  #/< 라인의 Size (Size Action 때문에 필요하다)

ListLineSystemVertex = list

#
# \ingroup NtlPresentation
# \brief 라인 이펙트 인스턴스 클래스
# \date 2006-09-21
# \author agebreak
class CNtlInstanceLineSystem(CNtlInstanceImVertexSystem):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool": ...
    def Delete(self) -> None: ...

    def Update(self, fElapsedTime) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def GetPolyCount(self) -> "RwInt32":  #/< 현재의 폴리곤 갯수를 반환한다.
        return m_listLineSystemVertex.size()

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def Reset(self) -> None: ...
    def UpdateColor(self, fDeltaTime) -> None: ...
    def UpdateSize(self, fDeltaTime) -> None: ...

    def UpdateVertices(self, fElapsedTime) -> None: ...
    def BuildEmitterStandard(self) -> None: ...
    def CreateLine(self) -> None: ...  #/< 새로운 라인을 생성한다.
    def CreatePlane(self, pLineSystemVertex, vStartAxis, vEndAxis) -> None: ...  #/< 두점의 정보로 평면을 생성하여 라인을 만든다.
    def UpdateZBillBoard(self, pLineSystemVertex) -> None: ...  #/< z축 빌보드로 면을 생성한다.
    def UpdateNoneZBillBoard(self, pLineSystemVertex) -> None: ...  #/< Z축 빌보드가 적용되지 않은 면을 생성한다.
    def UpdateShake(self, pLineSystemVertex) -> None: ...  #/< Shake를 적용한다.
    def UpdateRotate(self, fDeltaTime) -> None: ...  #/< Rotate를 적용한다.

    # protected:  (we are all consenting adults here)
    self.m_pResourceLineSystem: "CNtlResourceLineSystem" = None  #/< 생성 정보를 가지고 있는 라인 리소스 클래스
    self.m_listLineSystemVertex: "ListLineSystemVertex" = None  #/< LineSystem을 구성하는 면들의 리스트
    self.m_poolLineSystemVertex: "SLineSystemVertex" = None  #/< LineSystem Vertex Memory Pool의 포인터
    self.m_nPoolIndex: "RwInt32" = None  #/< Memory Pool의 인덱스
    self.m_fCreateGapTime: "RwReal" = None  #/< 생성 주기를 비교하기위한 변수
    self.m_nRoateSeed: "RwInt32" = None  #/< Rotate Bias에 사용될 Seed값
