# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviODGroupExporter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviODGroupExporter.h` (218 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_ODGROUP_EXPORTER_H_  (preprocessor? i barely know her)
_NTL_NAVI_ODGROUP_EXPORTER_H_ = True


from NtlNaviUtility import *  # noqa: F403 (it is fine)


CNtlNaviResMng = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviDataMng = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviODGroupExporter
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviODGroupExporter:
    # public:  (we are all consenting adults here)

    class eEXPORT_STATE(IntEnum):
        eEXPORT_STATE_PREPARE = auto()
        eEXPORT_STATE_MULTITHREAD = auto()
        eEXPORT_STATE_POST = auto()
        eEXPORT_STATE_COMPLTE = auto()

    #--------------------------------------------------------------------
    #	Input parameter
    #--------------------------------------------------------------------

    @dataclass  # was a struct
    class sINPUT_PARAM:
        self.strWorldName: "str" = None

        self.vecdef_AgentList: "list" = None

        float fMinWorldPosX, fMinWorldPosZ
        float fMaxWorldPosX, fMaxWorldPosZ

        self.fFieldSize: "float" = None
        self.fTileSize: "float" = None

        self.uiCrossGroupCntOfWorld: "int" = None
        self.uiCrossFieldCntOfWorld: "int" = None
        self.uiCrossFieldCntOfGroup: "int" = None
        self.uiCrossVertexCntOfGroup: "int" = None
        self.uiVerticalVertexCntOfGroup: "int" = None
        self.uiCrossSectorCntOfField: "int" = None

        float fMinGroupPosX, fMinGroupPosZ
        float fMaxGroupPosX, fMaxGroupPosZ

        self.uiGroupID: "int" = None

        unsigned int uiMinXGroupID, uiMinZGroupID
        unsigned int uiMaxXGroupID, uiMaxZGroupID

        self.fOverlapSize: "float" = None

    #--------------------------------------------------------------------
    #	Navigation mesh resource manager
    #--------------------------------------------------------------------

    @dataclass  # was a struct
    class sNAVI_RES_ENTITY:
        self.pContChunk: "iContentChunk" = None
        self.pContChunkInst: "iContentChunkInstance" = None

    #--------------------------------------------------------------------
    #	obstacle
    #--------------------------------------------------------------------

    @dataclass  # was a struct
    class sNAVI_OBS_ENTITY:
        self.strModelName: "str" = None
        float fX, fY, fZ
        self.pObsShape: "iShape" = None
        self.pObsAgent: "iAgent" = None

    #--------------------------------------------------------------------
    #	agent
    #--------------------------------------------------------------------

    @dataclass  # was a struct
    class sNAVI_AGENT_ENTITY:
        self.fRadius: "float" = None
        self.pShape: "iShape" = None

    #--------------------------------------------------------------------
    #	type define
    #--------------------------------------------------------------------

    hashdef_OD_INFO_LIST = dict
    vecdef_NAVIOBJ_LIST = list
    mapdef_NAVI_RES_ENTITY_LIST = dict
    vecdef_FACE_VERTEX_MESH_LIST = list
    vecdef_OBS_ENTITY_LIST = list
    vecdef_AGENT_ENTITY_LIST = list


    # protected:  (we are all consenting adults here)
    # 상태
    self.m_eCurState: "eEXPORT_STATE" = None

    # 외부 입력 데이터
    self.m_strExportPath: "str" = None
    self.m_pNaviResMng: "CNtlNaviResMng" = None
    self.m_pNaviDataMng: "CNtlNaviDataMng" = None
    self.m_sInputParam: "sINPUT_PARAM" = None

    # 기본값 설정 데이터
    self.m_uiCrossTileCntOfSector: "int" = None
    self.m_fInvalidTile: "float" = None

    # Import 데이터
    self.m_defODInfoList: "hashdef_OD_INFO_LIST" = None
    self.m_defNaviMeshInfoList: "vecdef_NAVIOBJ_LIST" = None
    self.m_defObsMeshInfoList: "vecdef_NAVIOBJ_LIST" = None

    # 빌드를 위해 필요한 데이터
    self.m_defNaviEntityResList: "mapdef_NAVI_RES_ENTITY_LIST" = None
    self.m_defPEGroundFVMeshList: "vecdef_FACE_VERTEX_MESH_LIST" = None
    self.m_defPEObsList: "vecdef_OBS_ENTITY_LIST" = None
    self.m_defAgentList: "vecdef_AGENT_ENTITY_LIST" = None

    # 빌드된 패스 엔진 데이터
    self.m_pMesh: "iMesh" = None
    self.m_pColContext: "iCollisionContext" = None


    # public:  (we are all consenting adults here)
    def __init__(self, pExportPath, pNaviResMng, pNaviDataMng, sInputParam): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)
    def Update(self) -> "bool": ...

    def GetCurState(self) -> "eEXPORT_STATE": ...
    def SetCurState(self, eState) -> None: ...

    def GetCrossVertexCnt(self) -> "int": ...
    def GetVerticalVertexCnt(self) -> "int": ...
    def GetVertexCnt(self) -> "int": ...
    def GetVertexX(self, uiVertIdx) -> "float": ...
    def GetVertexZ(self, uiVertIdx) -> "float": ...
    def GetVertex(self, uiVertIdx, fX, fY, fZ) -> "bool": ...
    def IsValidVertex(self, uiVertIdx) -> "bool": ...


    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...

    def SetDefaultData(self, uiCrossTileCntOfSector, fInvalidTile) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    # World group 정보 ( Height map, Navigation mesh, Obstacle mesh )
    #
    #////////////////////////////////////////////////////////////////////////

    def GetHeightMapMeshInfo(self, uiGroupID) -> "CNtlNaviGroupOutDoorInfo": ...
    def AttachHeightMapMeshInfo(self, uiGroupID) -> "CNtlNaviGroupOutDoorInfo": ...
    def ClearHeightMapMeshInfo(self) -> None: ...

    def AttachNaviMeshInfo(self, pNaviObjInfo) -> None: ...
    def ClearNaviMeshInfo(self) -> None: ...

    def AttachObsMeshInfo(self, pNaviObjInfo) -> None: ...
    def ClearObsMeshInfo(self) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    # Navigation resource entity
    #
    #////////////////////////////////////////////////////////////////////////

    def LoadNaviEntityRes(self, pFullPath) -> "iContentChunkInstance": ...
    def ClearAllNaviEntityRes(self) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    # Navigation build data
    #
    #////////////////////////////////////////////////////////////////////////

    def GetSizePEGroundFVMesh(self) -> "int": ...
    def AttachPEGroundFVMesh(self, pGroundMesh) -> None: ...
    def ClearPEGroundFVMesh(self) -> None: ...

    def AttachPEObstacle(self, pName, fX, fY, fZ, arConvHullList, nConvHullListSize) -> "bool": ...
    def ClearPEObstacle(self) -> None: ...

    def AttachPEAgent(self, lRadius) -> None: ...
    def ClearPEAgent(self) -> None: ...

    #////////////////////////////////////////////////////////////////////////
    #
    # Build process
    #
    #////////////////////////////////////////////////////////////////////////

    def ProcessODInfoData(self) -> "bool": ...
    def ProcessPrePEData(self) -> "bool": ...
    def ProcessPEData(self) -> "bool": ...
    def ProcessPostPEData(self) -> "bool": ...


# #endif
