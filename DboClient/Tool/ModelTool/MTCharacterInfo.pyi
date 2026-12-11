# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MTCharacterInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/MTCharacterInfo.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

FRAME_TABLE_MAP = dict
FRAME_TABLE_ITER = dict.iterator

MATERIAL_TABLE_MAP = dict
MATERIAL_TABLE_ITER = dict.iterator

ATOMIC_TABLE_MAP = dict
ATOMIC_TABLE_ITER = dict.iterator
MATERIAL_ATOMIC_MAP = dict
MATERIAL_ATOMIC_MAP_ITER = dict.iterator


MAX_NUM_BONES = 128

#/ 본의 정보 구조체
@dataclass  # was a struct
class _BoneMod:
    self.length: "RwReal" = None  #/< 본의 길이
    self.width: "RwReal" = None  #/< 본의 두께
    self.angles: "RwV3d" = None  #/< 본의 각도

#
# \ingroup ModelTool
# \brief Clump(캐릭터) 관련 정보를 관리하는 클래스
# \date 2006-04-10
# \author agebreak
class MTCharacterInfo:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self, pClump) -> "RwBool": ...  #/< 테이블 내용을 생성한다.
    def Destroy(self) -> None: ...  #/< 내용을 해제한다.

    def GetFrameByName(self, chFrameName) -> "RwFrame": ...  #/< 특정 Frame을 반환한다.
    def GetMaterialByName(self, chMaterialName) -> "RpMaterial": ...  #/< 특정 Material을 반환한다.
    def GetAtomicByName(self, chAtomicName) -> "RpAtomic": ...  #/< 특정 Atomic을 반환한다.
    def GetAtomicByMaterial(self, pMaterial) -> "RpAtomic": ...  #/< 해당 Material을 가지고있는 Atomic을 반환한다.

    def UpdateHeightWidth(self) -> None: ...  #/< 높이와 넓이 정보를 업데이트 한다.

    # 화면에 표시할 정보 관련
    def DisplayInfo(self, pCharSet) -> None: ...  #/< Clump 정보를 화면상에 표시한다.

    # CallBack 함수들
    def GetClumpAllAtomics(self, pAtomic, pData) -> "RpAtomic": ...  #/< Clump에서 모든 Atomic을 가져와 설정하는 콜백 함수
    def GetChildFrame(self, pFrame, pData) -> "RwFrame": ...  #/< 모든 자식 Frame을 가져와서 맵에 설정하는 콜백 함수
    def GetAllMaterials(self, material, pData) -> "RpMaterial": ...  #/< 모든 Material을 가져와서 맵에 설정하는 콜백 함수

    # protected:  (we are all consenting adults here)
    def SetClumpInfo(self) -> None: ...  #/< Clump 관련 정보를 Map에 세팅한다.


    # public:  (we are all consenting adults here)
    self.m_mapFrameTable: "FRAME_TABLE_MAP" = None  #/< Frame 테이블
    self.m_mapMaterialtable: "MATERIAL_TABLE_MAP" = None  #/< Material 테이블
    self.m_mapAtomicTable: "ATOMIC_TABLE_MAP" = None  #/< Atomic 테이블
    self.m_mapMaterialAtomicTable: "MATERIAL_ATOMIC_MAP" = None  #/< Material - Atomic 테이블

    self.m_pTempAtomic: "RpAtomic" = None  #/< Material - Atomic MAP을 만들기 위한 임시 Atomic 포인터

    # protected:  (we are all consenting adults here)
    self.m_pTargetClump: "RpClump" = None  #/< 정보를 읽어올 Clump

    # 화면에 표시할 정보들
    self.m_nTotalTriangels: "int" = None  #/< 전체 Triangle 개수
    self.m_nTotalVertices: "int" = None  #/< 전체 Vertex 개수

    self.m_fClumpHeight: "RwReal" = None  #/< Clump의 높이
    self.m_fClumpWidth: "RwReal" = None  #/< Clump의 넓이
