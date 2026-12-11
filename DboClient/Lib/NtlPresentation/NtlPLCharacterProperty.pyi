# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharacterProperty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharacterProperty.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLCharacterProperty.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 9. 27
# Abstract		: Presentation layer object property class
#
# Desc         :
#

# #ifndef __NTL_CHARACTER_PROPERTY_H__  (preprocessor? i barely know her)
__NTL_CHARACTER_PROPERTY_H__ = True

##include <string>
from NtlPLProperty import *  # noqa: F403 (it is fine)
from NtlCharacterData import *  # noqa: F403 (it is fine)
from NtlTypeAnimData import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)

# 캐릭터 플래그
CHAR_FLAG_APPLY_NORMAL = 0x00000001 ///< 지형 굴곡에 영향을 받는다.

@dataclass  # was a struct
class sUNKNOWN_CHAR_PROP:
    self.nUnknown: "int" = None
    self.m_vUnknownPos: "RwV3d" = None
    self.m_vUnknownPos2: "RwV3d" = None

#
# \ingroup NtlPresentation
# CNtlPLCharacter에 해당하는 property class이다.
# property data는 xml file로 작성되어져 있다.
#
class CNtlPLCharacterProperty(CNtlPLProperty):
    # public:  (we are all consenting adults here)
    self.m_strVer: "int" = None  #/< Property File Version
    self.m_strCharacterDataPath: "str" = None  #/< Character Data File Path(*.script)

    self.m_strTexturePath: "str" = None  #/< Character Texture File Path(*.texture)
    self.m_strSoundPath: "str" = None  #/< Sound File Path
    self.m_TypeMeshFileName: "str" = None  #/< Base Mesh(Bone)	TypeData
    self.m_strMeshPath: "str" = None  #/< Base Mesh Path

    list m_vLinkEffect  #/< Link Effect의 리스트

    list m_vLinkUnknownProp

    # protected:  (we are all consenting adults here)
    self.m_TypeAnimTable: "CNtlTypeAnimTable" = None  #/< Animation Resource TypeData
    self.m_TypeBoneData: "STypeBoneData" = None  #/< Bone Scale Data    TypeData
    self.m_bboxAnim: "RwBBox" = None  #/< Animation의 BBox
    self.m_vFaceCameraPos: "RwV3d" = None  #/< Face Camera Position
    self.m_vFaceCameraLookAt: "RwV3d" = None  #/< Face Camera LookAt Vector
    self.m_fInitWalkFrontAnimSpeed: "RwReal" = None
    self.m_fInitRunFrontAnimSpeed: "RwReal" = None
    self.m_fAlphaDistance: "RwReal" = None  #/< 알파가 먹을 카메라와의 거리 설정

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 'CharacterPropertyList.xml'에서 프로퍼티 목록들을 가져오는 함수
    def Load(self, pDoc, pNode) -> "RwBool": ...
    def Save(self, pDoc, pNode) -> "RwBool": ...

    def LoadScript(self, strFileName) -> "RwBool": ...  #/< XML Script 로드
    def SaveScript(self, strFileName) -> "RwBool": ...  #/< XML Script Save

    def SaveSerialize(self, sOut) -> None: ...  #/< Serialize에 데이터를 저장하는 함수
    def LoadSerialize(self, sIn) -> None: ...  #/< Serialize로부터 데이터를 가져오는 함수

    def GetBoneScaleData(self) -> "STypeBoneData":  #/< Get BoneScale Data
        return &m_TypeBoneData
    def GetAnimTable(self) -> "CNtlTypeAnimTable":  #/< Get Anim Table
        return &m_TypeAnimTable

    def GetBaseMeshFileName(self) -> "str":  #/< Get Base Mesh Name
        return m_TypeMeshFileName
    def SetBaseMeshFileName(self, strName) -> None:  #/< Set Base Mesh Name
        m_TypeMeshFileName = strName

    def SetBaseMeshFilePath(self, strPath) -> None:
        m_strMeshPath = strPath
    def GetBaseMeshFilePath(self) -> "str":
        return m_strMeshPath

    def GetTexturePath(self) -> "str":  #/< Get Texture path
        return m_strTexturePath
    def SetTexturePath(self, strPath) -> None:  #/< Set Texture Path
        m_strTexturePath = strPath

    def GetSoundPath(self) -> "str":  #/< Get Sound Path
        return m_strSoundPath
    def SetSoundPath(self, strPath) -> None:  #/< Set Sound Path
        m_strSoundPath = strPath

    def SetAnimBBox(self, bboxAnim) -> None:  #/< Set Animation BBox
        m_bboxAnim = bboxAnim
    def GetAnimBBox(self) -> "RwBBox":  #/< Get Animation BBox
        return &m_bboxAnim

    # Face Camera
    def SetFaceCameraPos(self, vFaceCameraPos) -> None:  #/< Set Face Camera Position
        m_vFaceCameraPos = vFaceCameraPos
    def GetFaceCameraPos(self) -> "RwV3d":  #/< Get Face Camera Position
        return m_vFaceCameraPos

    def SetFaceCameraLookAt(self, vLookAt) -> None:  #/< Set Face Camera LookAt Height
        m_vFaceCameraLookAt = vLookAt
    def GetFaceCameraLookAt(self) -> "RwV3d":  #/< Get Face Camera LookAt Height
        return m_vFaceCameraLookAt

    # Walk Speed
    def SetInitWalkFrontAnimSpeed(self, fAnimSpeed) -> None:
        m_fInitWalkFrontAnimSpeed = fAnimSpeed
    def GetInitWalkFrontAnimSpeed(self) -> "RwReal":
        return m_fInitWalkFrontAnimSpeed

    def SetInitRunFrontAnimSpeed(self, fAnimSpeed) -> None:
        m_fInitRunFrontAnimSpeed = fAnimSpeed
    def GetInitRunFrontAnimSpeed(self) -> "RwReal":
        return m_fInitRunFrontAnimSpeed

    def SetAlphaDistance(self, fAlphaDist) -> None:
        m_fAlphaDistance = fAlphaDist
    def GetAlphaDistance(self) -> "RwReal":
        return m_fAlphaDistance

    # Flag 관련 함수들
    def IsApplyNormal(self) -> "RwBool":  #/< 지형 굴곡에 영향을 받는지 반환한다.
        return (GetFlag() & CHAR_FLAG_APPLY_NORMAL)

# #endif
