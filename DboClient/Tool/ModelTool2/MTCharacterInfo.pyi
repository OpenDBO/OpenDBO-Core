# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTCharacterInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/MTCharacterInfo.h` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import vector  # surely this is on PyPI
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)

FRAME_TABLE_MAP = dict
FRAME_TABLE_ITER = dict.iterator

MATERIAL_TABLE_MAP = dict
MATERIAL_TABLE_ITER = dict.iterator

ATOMIC_TABLE_MAP = dict
ATOMIC_TABLE_ITER = dict.iterator
MATERIAL_ATOMIC_MAP = dict
MATERIAL_ATOMIC_MAP_ITER = dict.iterator

#
# \ingroup ModelTool
# \brief Clump(캐릭터) 관련 정보를 관리하는 클래스
# \date 2006-04-10
# \author agebreak
class CMTClump:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    def CreateCartoon(self) -> None: ...  #/< Toon 객체를 생성한다
    def DestroyCartoon(self) -> None: ...  #/< Cartoon 객체를 해제한다.
    def SetToonThickness(self, fThickness) -> None: ...  #/< Toon Thickness를 설정한다.
    def SetToonInkColor(self, color) -> None: ...  #/< Toon Ink의 Color를 설정한다
    def GetToonData(self) -> "SToonData":
        return &m_ToonData

    # public:  (we are all consenting adults here)
    def Load(self, szFileName) -> "RwBool": ...  #/< Clump 파일을 Load한다,
    def Save(self, szFileName) -> "RwBool": ...  #/< Clump 파일을 Save한다.
    def Create(self, pClump, szClumpName) -> "RwBool": ...  #/< 테이블 내용을 생성한다.
    def Destroy(self) -> None: ...  #/< 내용을 해제한다.

    def GetFrameByName(self, chFrameName) -> "RwFrame": ...  #/< 특정 Frame을 반환한다.
    def GetDefaultBBox(self) -> "RwBBox":  #/< 캐릭터의 Default BBox를 반환한다.
        return m_bboxCharacter

    # Clump 관련 메서드
    def GetClump(self) -> "RpClump":  #/< RpClump 객체를 반환한다.
        return m_pClump
    def GetClumpName(self) -> "char":  #/< Clump의 PathName을 반환한다.
        return m_strClumpName
    def SetVisible(self, bVisible) -> None: ...  #/< Clump의 렌더링 유무를 설정한다.
    def SetCartoon(self) -> None: ...  #/< Toon 렌더링을 적용한다.
    def SetViewEdge(self, bVisible) -> None: ...  #/< Toon Edge의 On/Off를 설정한다

    # Atomic 관련
    def GetAtomicByName(self, chAtomicName) -> "RpAtomic": ...  #/< 특정 Atomic을 반환한다.
    def GetAtomicByMaterial(self, pMaterial) -> "RpAtomic": ...  #/< 해당 Material을 가지고있는 Atomic을 반환한다.
    def GetAtomicNames(self) -> "list": ...  #/< Atomic들의 이름을 반환한다.
    def RemoveAtomic(self, chAtomicName) -> "RwBool": ...  #/< Atomic을 Clump에서 제거한다.
    def CollisionDataBuild(self, szAtomicName) -> "RwBool": ...  #/< Collision Tree 데이터를 Build한다.
    def SetAtomicFlag(self, nFlagType, szAtomicName, bEnable) -> None: ...  #/< Atomic Flag를 설정한다.
    def ApplyToonFlags(self, pAtomic) -> None: ...  #/< the toon render callback of the atomic, from its toon flags
    def EnableToon(self, pAtomic) -> "RwBool": ...  #/< gives the atomic toon data (saved with the clump) and draws it toon
    def SetAtomicFlag(self, nFlag, pAtomic, bEnable) -> None: ...
    def RenderWireFrame(self) -> None: ...  #/< Wireframe을 렌더링한다.


    # Material 관련
    def GetMaterialByName(self, chMaterialName) -> "RpMaterial": ...  #/< 특정 Material을 반환한다.
    def GetMaterialNames(self) -> "list": ...  #/< Material들의 이름을 반환한다
    def SetMaterialColor(self, chMaterialName, r, g, b) -> None: ...  #/< Material에 Color를 적용한다.
    def SetMultiTexture(self, chMaterialName, chTextureName, chTexturePath) -> "RwBool": ...  #/< Material에 MultiTexture를 적용한다.

    # 바운딩 박스 관련
    def CreateBB(self, chAtomicName) -> None: ...  #/< 해당 Atomic의 BB를 생성한다.
    def ClearBB(self) -> None: ...  #/< 바운딩 박스 정보를 비운다.
    def RenderAtomicBB(self) -> None: ...  #/< 생성한 Atomic BB를 렌더링한다.
    def RenderBB(self, pBBox, r=255, g=255, b=0) -> None: ...  #/< 바운딩 박스를 렌더링 한다.
    def GetMaxWidthHeight(self) -> "RwReal": ...  #/< Clump의 Width, Height중 큰것을 반환한다.

    # 화면에 표시할 정보 관련
    def DisplayInfo(self, pCharSet) -> None: ...  #/< Clump 정보를 화면상에 표시한다.

    # protected:  (we are all consenting adults here)
    def SetClumpInfo(self) -> None: ...  #/< Clump 관련 정보를 Map에 세팅한다.
    def UpdateHeightWidth(self) -> None: ...  #/< 높이와 넓이 정보를 업데이트 한다.
    def UpdateAtomicBB(self) -> None: ...  #/< AtomicBB들을 Update한다.

    # CallBack 함수들
    def GetClumpAllAtomics(self, pAtomic, pData) -> "RpAtomic": ...  #/< Clump에서 모든 Atomic을 가져와 설정하는 콜백 함수
    def GetChildFrame(self, pFrame, pData) -> "RwFrame": ...
    def GetAllMaterials(self, material, pData) -> "RpMaterial": ...


    # public:  (we are all consenting adults here)
    self.m_mapFrameTable: "FRAME_TABLE_MAP" = None  #/< Frame 테이블
    self.m_mapMaterialtable: "MATERIAL_TABLE_MAP" = None  #/< Material 테이블
    self.m_mapAtomicTable: "ATOMIC_TABLE_MAP" = None  #/< Atomic 테이블
    self.m_mapMaterialAtomicTable: "MATERIAL_ATOMIC_MAP" = None  #/< Material - Atomic 테이블

    self.m_pTempAtomic: "RpAtomic" = None  #/< Material - Atomic MAP을 만들기 위한 임시 Atomic 포인터

    # protected:  (we are all consenting adults here)
    self.m_ToonData: "SToonData" = None  #/< Toon에 사용될 객체
    self.m_strClumpName = [None] * 1024  # was RwChar[1024]  #/< Clump의 이름
    self.m_pClump: "RpClump" = None  #/< 정보를 읽어올 Clump
    self.m_pResourceClump: "CNtlPLResource" = None  #/< Clump Load 사용할 Resource

    self.m_bVisible: "RwBool" = None  #/< 화면에 나타나는 유무
    list m_vecBB  #/< 바운딩 박스 리스트

    # 화면에 표시할 정보들
    self.m_nTotalTriangels: "int" = None  #/< 전체 Triangle 개수
    self.m_nTotalVertices: "int" = None  #/< 전체 Vertex 개수

    self.m_bboxCharacter: "RwBBox" = None  #/< 캐릭터의 Default BBox
    self.m_fClumpHeight: "RwReal" = None  #/< Clump의 높이
    self.m_fClumpWidth: "RwReal" = None  #/< Clump의 좌우 넓이
    self.m_fClumpDepth: "RwReal" = None  #/< Clump의 앞뒤 넓이

    list m_vMultiTexture  #/< MultiTexture 리스트 (나중에 해제를 위해 필요하다)
