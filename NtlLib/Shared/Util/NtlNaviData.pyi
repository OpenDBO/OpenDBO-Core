# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlNaviData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlNaviData.h` (521 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_NAVI_WORLD_H__  (preprocessor? i barely know her)
__NTL_NAVI_WORLD_H__ = True


import string  # surely this is on PyPI
import list  # surely this is on PyPI
import map  # surely this is on PyPI
import vector  # surely this is on PyPI
from NtlNaviDataDefine import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	Navi info
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviInfo:
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlNaviInfo" = None

    # public:  (we are all consenting adults here)
    def __init__(self, NULL):
        return
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def GetType(self) -> "eNAVI_INFO":
        return eNAVI_INFO_BASE

    def GetParent(self) -> "CNtlNaviInfo": ...
    def SetParent(self, pParent) -> None: ...

    def Import(self, pPathName) -> "bool":
        return True
    def Export(self, pPathName) -> "bool":
        return True

def GetParent(self) -> "CNtlNaviInfo":
    return m_pParent


#////////////////////////////////////////////////////////////////////////
#
#	Navi world info
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviWorldInfo(CNtlNaviInfo):
    # public:  (we are all consenting adults here)
    vecdef_AGENCY_LIST = list

    # protected:  (we are all consenting adults here)
    self.m_eWorldType: "eNAVI_WORLD_TYPE" = None
    self.m_uiWorldID: "int" = None
    self.m_strWorldName: "str" = None
    float m_fWorldMinPosX, m_fWorldMinPosZ
    float m_fWorldMaxPosX, m_fWorldMaxPosZ
    self.m_defAgencyList: "vecdef_AGENCY_LIST" = None

    # public:  (we are all consenting adults here)
    def __init__(self, eWorldType): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetType(self) -> "eNAVI_INFO":
        return eNAVI_INFO_WORLD

    def GetWorldType(self) -> "eNAVI_WORLD_TYPE": ...
    def SetWorldType(self, eWorldType) -> None: ...

    def GetWorldID(self) -> "int": ...
    def SetWorldID(self, uiWorldID) -> None: ...

    def GetWorldName(self) -> "str": ...
    def SetWorldName(self, pWorldName) -> None: ...

    def GetWorldMinPos(self, fWorldMinPosX, fWorldMinPosZ) -> None: ...
    def SetWorldMinPos(self, fWorldMinPosX, fWorldMinPosZ) -> None: ...

    def GetWorldMaxPos(self, fWorldMaxPosX, fWorldMaxPosZ) -> None: ...
    def SetWorldMaxPos(self, fWorldMaxPosX, fWorldMaxPosZ) -> None: ...

    def GetAgencyCnt(self) -> "int": ...
    def GetAgency(self, nIdx) -> "float": ...
    def AttachAgency(self, fAgencyRadius) -> None: ...

    def Import(self, pPathName) -> "bool": ...
    def Export(self, pPathName) -> "bool": ...

def GetWorldType(self) -> "eNAVI_WORLD_TYPE":
    return m_eWorldType

def GetWorldID(self) -> "int":
    return m_uiWorldID

def GetWorldName(self) -> "str":
    return m_strWorldName

def GetWorldMinPos(self, fWorldMinPosX, fWorldMinPosZ) -> None:
    fWorldMinPosX = m_fWorldMinPosX
    fWorldMinPosZ = m_fWorldMinPosZ

def GetWorldMaxPos(self, fWorldMaxPosX, fWorldMaxPosZ) -> None:
    fWorldMaxPosX = m_fWorldMaxPosX
    fWorldMaxPosZ = m_fWorldMaxPosZ


#////////////////////////////////////////////////////////////////////////
#
#	Navi world out-door info
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviWorldOutDoorInfo(CNtlNaviWorldInfo):
    # protected:  (we are all consenting adults here)
    self.m_fTileSize: "float" = None  # 실제 월드의 타일 사이즈
    self.m_fFieldSize: "float" = None  # 실제 월드의 필드 사이즈
    self.m_uiCrossFieldCntOfGroup: "int" = None  # Group 당 필드의 갯수
    self.m_fOverlapSize: "float" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetType(self) -> "eNAVI_INFO":
        return eNAVI_INFO_WORLD_OUTDOOR

    def GetTileSize(self) -> "float": ...
    def SetTileSize(self, fTileSize) -> None: ...

    def GetFieldSize(self) -> "float": ...
    def SetFieldSize(self, fFieldSize) -> None: ...

    def GetCrossFieldCntOfGroup(self) -> "int": ...
    def SetCrossFieldCntOfGroup(self, uiCrossFieldCntOfGroup) -> None: ...

    def GetOverlapSize(self) -> "float": ...
    def SetOverlapSize(self, fOverlapSize) -> None: ...

    def Import(self, pPathName) -> "bool": ...
    def Export(self, pPathName) -> "bool": ...

def GetTileSize(self) -> "float":
    return m_fTileSize

def GetFieldSize(self) -> "float":
    return m_fFieldSize

def GetCrossFieldCntOfGroup(self) -> "int":
    return m_uiCrossFieldCntOfGroup

def GetOverlapSize(self) -> "float":
    return m_fOverlapSize


#////////////////////////////////////////////////////////////////////////
#
#	Navi world in-door info
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviWorldInDoorInfo(CNtlNaviWorldInfo):
    # protected:  (we are all consenting adults here)
    self.m_fBlockSize: "float" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetType(self) -> "eNAVI_INFO":
        return eNAVI_INFO_WORLD_INDOOR

    def GetBlockSize(self) -> "float": ...
    def SetBlockSize(self, fBlockSize) -> None: ...

    def Import(self, pPathName) -> "bool": ...
    def Export(self, pPathName) -> "bool": ...

def GetBlockSize(self) -> "float":
    return m_fBlockSize


#////////////////////////////////////////////////////////////////////////
#
#	Navi group out-door info
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviGroupOutDoorInfo(CNtlNaviInfo):
    # public:  (we are all consenting adults here)
    class AnonymousEnum39(IntEnum):
        eSECTOR_MAX = 4

    @dataclass  # was a struct
    class sFIELD_HEIGHT_LIST:
        def __init__(self):
            memset( parSectorHeightList, 0, len( parSectorHeightList ) )

        self.parSectorHeightList = [None] * eSECTOR_MAX  # was float[eSECTOR_MAX]

    @dataclass  # was a struct
    class sNAVI_OBJECT_LIST:
        self.strModelName: "str" = None
        float fPosX, fPosY, fPosZ
        float fScaleX, fScaleY, fScaleZ
        self.fYRotVal: "float" = None

    vecdef_NAVI_OBJECT_LSIT = list
    hashdef_FIELD_HEIGHT_LIST = dict

    # protected:  (we are all consenting adults here)
    self.m_uiGroupID: "int" = None
    self.m_fInvalidHeightVal: "float" = None
    self.m_uiTileCntOfSector: "int" = None
    self.m_uiFieldCntOfGroup: "int" = None
    self.m_defFieldHeightList: "hashdef_FIELD_HEIGHT_LIST" = None
    self.m_defNaviMeshList: "vecdef_NAVI_OBJECT_LSIT" = None
    self.m_defObsMeshList: "vecdef_NAVI_OBJECT_LSIT" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetType(self) -> "eNAVI_INFO":
        return eNAVI_INFO_GROUP_OUTDOOR

    def GetGroupID(self) -> "int": ...
    def SetGroupID(self, uiGroupID) -> None: ...

    def GetInvalidHeightVal(self) -> "float": ...
    def SetInvalidHeightVal(self, fInvalidHeightVal) -> None: ...

    def GetTileCntOfSector(self) -> "int": ...
    def SetTileCntOfSector(self, uiTileCntOfSector) -> None: ...

    def GetFieldCntOfGroup(self) -> "int": ...
    def SetFieldCntOfGroup(self, uiFieldCntOfGroup) -> None: ...

    def GetSectorHeightList(self, uiFieldID) -> "sFIELD_HEIGHT_LIST": ...
    def AttachSectorHeightList(self, uiFieldID, nIdx, pSectorHeightList) -> None: ...

    def GetNaviMeshCnt(self) -> "int": ...
    def GetNaviMesh(self, nIdx) -> "sNAVI_OBJECT_LIST": ...
    def AttachNaviMesh(self, pModelName, fPosX, fPosY, fPosZ, fScaleX, fScaleY, fScaleZ, fYRotVal) -> None: ...

    def GetObsMeshCnt(self) -> "int": ...
    def GetObsMesh(self, nIdx) -> "sNAVI_OBJECT_LIST": ...
    def AttachObsMesh(self, pModelName, fPosX, fPosY, fPosZ, fScaleX, fScaleY, fScaleZ, fYRotVal) -> None: ...

    def Import(self, pPathName) -> "bool": ...
    def Export(self, pPathName) -> "bool": ...

def GetGroupID(self) -> "int":
    return m_uiGroupID

def GetInvalidHeightVal(self) -> "float":
    return m_fInvalidHeightVal

def GetTileCntOfSector(self) -> "int":
    return m_uiTileCntOfSector

def GetFieldCntOfGroup(self) -> "int":
    return m_uiFieldCntOfGroup

def GetSectorHeightList(self, uiFieldID) -> "CNtlNaviGroupOutDoorInfo.sFIELD_HEIGHT_LIST":
    it = m_defFieldHeightList.find( uiFieldID )
    if it == m_defFieldHeightList.end():
        return None
    return &it.second


#////////////////////////////////////////////////////////////////////////
#
#	Navi group in-door info
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviGroupInDoorInfo(CNtlNaviInfo):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sNAVI_OBJECT_LIST:
        self.strModelName: "str" = None
        float fPosX, fPosY, fPosZ
        float fScaleX, fScaleY, fScaleZ
        self.fYRotVal: "float" = None

    vecdef_NAVI_OBJECT_LSIT = list

    # protected:  (we are all consenting adults here)
    self.m_strModelName: "str" = None
    self.m_defNaviMeshList: "vecdef_NAVI_OBJECT_LSIT" = None
    self.m_defObsMeshList: "vecdef_NAVI_OBJECT_LSIT" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetType(self) -> "eNAVI_INFO":
        return eNAVI_INFO_GROUP_INDOOR

    def GetModelName(self) -> "str": ...
    def SetModelName(self, pModelName) -> None: ...

    def GetNaviMeshCnt(self) -> "int": ...
    def GetNaviMesh(self, nIdx) -> "sNAVI_OBJECT_LIST": ...
    def AttachNaviMesh(self, pModelName, fPosX, fPosY, fPosZ, fScaleX, fScaleY, fScaleZ, fYRotVal) -> None: ...

    def GetObsMeshCnt(self) -> "int": ...
    def GetObsMesh(self, nIdx) -> "sNAVI_OBJECT_LIST": ...
    def AttachObsMesh(self, pModelName, fPosX, fPosY, fPosZ, fScaleX, fScaleY, fScaleZ, fYRotVal) -> None: ...

    def Import(self, pPathName) -> "bool": ...
    def Export(self, pPathName) -> "bool": ...

def GetModelName(self) -> "str":
    return m_strModelName


#////////////////////////////////////////////////////////////////////////
#
#	Navi property out-door info
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPropOutDoorInfo(CNtlNaviInfo):
    # protected:  (we are all consenting adults here)
    self.m_uiFieldID: "int" = None
    self.m_uiFieldProp: "int" = None
    self.m_uiTileCntOfField: "int" = None
    self.m_pTileProp: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetType(self) -> "eNAVI_INFO":
        return eNAVI_INFO_PROP_OUTDOOR

    def GetFieldID(self) -> "int": ...
    def SetFieldID(self, uiFieldID) -> None: ...

    def GetFieldProp(self) -> "int": ...
    def SetFieldProp(self, uiFieldProp) -> None: ...

    def GetTileCntOfField(self) -> "int": ...
    def SetTileCntOfField(self, uiTileCntOfField) -> None: ...

    def GetTileProp(self) -> "int": ...
    def SetTileProp(self, pTileProp) -> None: ...

    def Import(self, pPathName) -> "bool": ...
    def Export(self, pPathName) -> "bool": ...

def GetFieldID(self) -> "int":
    return m_uiFieldID

def GetFieldProp(self) -> "int":
    return m_uiFieldProp

def GetTileCntOfField(self) -> "int":
    return m_uiTileCntOfField

def GetTileProp(self) -> "int":
    return m_pTileProp


#////////////////////////////////////////////////////////////////////////
#
#	Navi property in-door info
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPropInDoorInfo(CNtlNaviInfo):
    # public:  (we are all consenting adults here)
    class eENTITY_TYPE(IntEnum):
        eENTITY_TYPE_SPHERE = auto()
        eENTITY_TYPE_PLANE = auto()

    @dataclass  # was a struct
    class sSPHERE:
        float fX, fY, fZ
        self.fRadius: "float" = None
        self.uiProperty: "int" = None

    @dataclass  # was a struct
    class sPLANE:
        float fX, fY, fZ
        self.fWidth: "float" = None
        self.fDepth: "float" = None
        self.uiProperty: "int" = None

    class uENTITY_DATA:
        self.sSphere: "sSPHERE" = None
        self.sPlane: "sPLANE" = None

    @dataclass  # was a struct
    class sENTITY_INFO:
        self.eEntityType: "eENTITY_TYPE" = None
        self.uEntityData: "uENTITY_DATA" = None

    vecdef_NAVI_ENTITY_PROP_LIST = list

    # protected:  (we are all consenting adults here)
    self.m_uiBlockID: "int" = None
    self.m_uiBlockProp: "int" = None
    self.m_uiGameProp: "int" = None
    self.m_defEntityPropList: "vecdef_NAVI_ENTITY_PROP_LIST" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetType(self) -> "eNAVI_INFO":
        return eNAVI_INFO_PROP_INDOOR

    def GetBlockID(self) -> "int": ...
    def SetBlockID(self, uiBlockID) -> None: ...

    def GetBlockProp(self) -> "int": ...
    def SetBlockProp(self, uiBlockProp) -> None: ...

    def GetGameProp(self) -> "int": ...
    def SetGameProp(self, uiGameProp) -> None: ...

    def GetEntityInfoCnt(self) -> "int": ...
    def GetEntityInfo(self, nIdx) -> "sENTITY_INFO": ...
    def AttachEntityInfo_Sphere(self, fPosX, fPosY, fPosZ, fRadius) -> None: ...
    def AttachEntityInfo_Plane(self, fPosX, fPosY, fPosZ, fWidth, fDepth) -> None: ...

    def Import(self, pPathName) -> "bool": ...
    def Export(self, pPathName) -> "bool": ...

def GetBlockID(self) -> "int":
    return m_uiBlockID

def GetBlockProp(self) -> "int":
    return m_uiBlockProp

def GetGameProp(self) -> "int":
    return m_uiGameProp


# #endif
