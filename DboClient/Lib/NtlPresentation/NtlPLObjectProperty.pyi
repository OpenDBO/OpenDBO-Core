# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLObjectProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLObjectProperty.h` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLObjectProperty.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 22
# Abstract		: Presentation layer object property class
#
# Desc         :
#

# #ifndef __NTL_PLOBJECT_PROPERTY_H__  (preprocessor? i barely know her)
__NTL_PLOBJECT_PROPERTY_H__ = True

from NtlPLProperty import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)

XML_PARSING_BUFFER_SIZE = ( 1024 )

#/ 오브젝트의 타입
class EPLObjectType(IntEnum):
    E_OBJECT_NORMAL = 0  #/< 일반 오브젝트
    E_OBJECT_MILEPOST = auto()  #/< 이정표용 오브젝트 (화살표)

#/ 오브젝트 플래그 (기존의 Bool값들도 플래그로 바꾸고 싶지만, 그러면 하위 호환성이 깨진다)
OBJ_FLAG_SORT_BY_POS = 0x00000001
OBJ_FLAG_FORCE_PICKING = 0x00000002
OBJ_FLAG_PE_NAVI_PRESS = 0x00000004
OBJ_FLAG_CULLTEST_ATOMIC = 0x00000008

#
# \ingroup NtlPresentation
# CNtlPLObject에 해당하는 property class이다.
# property data는 xml file로 작성되어져 있다.
#
class CNtlPLObjectProperty(CNtlPLProperty):
    # public:  (we are all consenting adults here)

    self.m_strVer: "int" = None
    /* property file version **/
    static str m_strObjectDataPath; /* Object Data File Path(*.xml) **/
    self.m_strMeshPath: "str" = None
    /* object mesh file의 path name **/
    self.m_strAniPath: "str" = None
    /* object animation file의 path name **/
    self.m_strTexPath: "str" = None
    /* object texture file의 path name **/

    self.m_strDffFile: "str" = None
    /* object mesh file name **/
    self.m_strUVAnimFileName: "str" = None  #/< UVAnim File Name (상대 경로 포함)
    self.m_strAnimFileName: "str" = None  #/< AnimFileName (상대 경로 포함)
    self.m_strCollisionMeshName: "str" = None  #/< Path Engine용 Collision Mesh File Name

    list m_vLinkEffect  #/< Link Effect의 리스트

    # protected:  (we are all consenting adults here)
    self.m_bbox: "RwBBox" = None  #/< Server Object의 BBox
    self.m_bCollision: "RwBool" = None  #/< Server Collision 유무
    self.m_bShadow: "RwBool" = None  #/< Shadow 표시 유무
    self.m_fUvAnimSpeed: "RwReal" = None  #/< UVAnim Speed
    self.m_fCullingDistance: "RwReal" = None  #/< Culling Distance
    self.m_bApplyPVS: "RwBool" = None  #/< PVS 영향을 받는지 안받는지 유무
    self.m_nObjectFlag: "RwInt32" = None

    self.m_TypeAnimTable: "CNtlTypeAnimTable" = None  #/< Animation Table
    self.m_eObjectType: "EPLObjectType" = None  #/< Object Type

    self.m_SoundProp: "SEventSound" = None  #/< 기본 재생 사운드 프로퍼티



    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 'ObjectPropertyList.xml'에서 프로퍼티 파일명을 가져오는 함수
    def Load(self, pDoc, pNode) -> "RwBool": ...
    def Save(self, pDoc, pNode) -> "RwBool": ...

    def SaveScript(self, strFileName) -> "RwBool": ...  #/< XML 스크립트 파일로 저장한다.
    def LoadScript(self, strFileName) -> "RwBool": ...  #/< XML 스크립트로 부터 데이터를 로드한다.

    def SaveSerialize(self, sOut) -> None: ...  #/< Serialize에 데이터를 저장하는 함수
    def LoadSerialize(self, sIn) -> None: ...  #/< Serialize로부터 데이터를 가져오는 함수

    def SetDffName(self, strDffName) -> None:
        m_strDffFile = strDffName
    def GetDffName(self) -> "char":
        return m_strDffFile.c_str()

    def SetEnableShadow(self, bEnable) -> None:
        m_bShadow = bEnable
    def GetEnableShadow(self) -> "RwBool":
        return m_bShadow

    def SetBBox(self, bbox) -> None:  #/< BBox를 설정한다
        m_bbox = bbox
    def GetBBox(self) -> "RwBBox":  #/< 설정된 BBox를 반환한다.
        return &m_bbox

    def SetUVAnimSpeed(self, fSpeed) -> None:  #/< UVAnim 속도를 설정한다
        m_fUvAnimSpeed = fSpeed
    def GetUVAnimSpeed(self) -> "RwReal":  #/< UVAnim 속도를 반환한다.
        return m_fUvAnimSpeed

    def SetCollision(self, bCollision) -> None:  #/< Collision 가능 유무를 설정한다.
        m_bCollision = bCollision
    def GetCollision(self) -> "RwBool":  #/< Collision 가능 유무를 반환한다.
        return m_bCollision

    def SetCullingDistance(self, fDistance) -> None:  #/< Culling Distance를 설정한다.
        m_fCullingDistance = fDistance
    def GetCullingDistance(self) -> "RwReal":  #/< Culling Distance를 반환한다.
        return m_fCullingDistance

    def GetAnimTable(self) -> "CNtlTypeAnimTable":  #/< AnimTable을 반환한다.
        return &m_TypeAnimTable

    def SetObjectType(self, eObjectType) -> None:  #/< Object Type을 설정한다.
        m_eObjectType = eObjectType
    def GetObjectType(self) -> "EPLObjectType":  #/< Object Type을 반환한다.
        return m_eObjectType

    def SetApplyPVS(self, bApplyPVS) -> None:  #/< PVS에 영향을 받는지 안받는지 설정한다.
        m_bApplyPVS = bApplyPVS
    def GetApplyPVS(self) -> "RwBool":  #/< PVS에 영향을 받는지 안받는지 반환한다.
        return m_bApplyPVS

    def GetSoundProp(self) -> "SEventSound":  #/< 오브젝트의 사운드 설정을 반환한다.
        return &m_SoundProp

    # 플래그 관련 함수들
    def IsSortByPos(self) -> "RwBool":
        return (GetFlag() & OBJ_FLAG_SORT_BY_POS)
    def IsForcePicking(self) -> "RwBool":
        return (GetFlag() & OBJ_FLAG_FORCE_PICKING)
    def IsNaviPress(self) -> "RwBool":  #/< 패스 엔진용으로 Obstacle Mesh에 대한 설정
        return (GetFlag() & OBJ_FLAG_PE_NAVI_PRESS)
    def IsCullTestAllAtomic(self) -> "RwBool":  #/< 애니메이션에서 Atomic에 대해서 Culling Test를 할지 유무를 반환한다.
        return (GetFlag() & OBJ_FLAG_CULLTEST_ATOMIC)

# #endif
