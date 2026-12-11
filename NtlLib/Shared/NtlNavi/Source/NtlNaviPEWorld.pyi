# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPEWorld.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPEWorld.h` (194 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_PE_WORLD_H_  (preprocessor? i barely know her)
_NTL_NAVI_PE_WORLD_H_ = True


from NtlNaviSync import *  # noqa: F403 (it is fine)
from NtlNaviEntity import *  # noqa: F403 (it is fine)
from NtlNaviVector3 import *  # noqa: F403 (it is fine)


CNtlNaviDataMng = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviLoadingEntity = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPEWorld
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPEWorld(CNtlNaviEntityPE):
    # Declarations
    # public:  (we are all consenting adults here)
    class eNAVI_PE_STATE(IntEnum):
        eNAVI_PE_STATE_PRE_LOADING = auto()  # 전처리 로딩 중
        eNAVI_PE_STATE_LOADING = auto()  # 로딩 중
        eNAVI_PE_STATE_COMPLETE = auto()  # 로딩 완료

    # Property
    mapdef_ODPropList = dict
    mapdef_IDPropList = dict

    # Ground mesh
    @dataclass  # was a struct
    class sGROUP_DATA:
        def __init__(self):
            pGroundMesh = None
        def __init__(self, pGroundMesh):
            return

        self.pGroundMesh: "iMesh" = None
    mapdef_GroupDataList = dict

    # Agent
    @dataclass  # was a struct
    class sAGENT_DATA:
        self.fRadius: "float" = None
        self.pShape: "iShape" = None
    mapdef_AgentList = dict

    # Multi-thread
    vecdef_LoadingEntityList = list

    # Instance handler
    mapdef_ColContextList = dict
    @dataclass  # was a struct
    class sINNER_INST_HANDLER:
        self.defColContextList: "mapdef_ColContextList" = None

    mapdef_InstHandlerList = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_csCurState: "CNtlNaviCS" = None
    self.m_eCurState: "eNAVI_PE_STATE" = None

    self.m_strImportPath: "str" = None

    self.m_byLoadedFlags: "char" = None

    # World info
    self.m_pNaviDataMng: "CNtlNaviDataMng" = None

    # Property
    self.m_defODPropList: "mapdef_ODPropList" = None
    self.m_defIDPropList: "mapdef_IDPropList" = None

    # Navigation info
    self.m_defAgentList: "mapdef_AgentList" = None
    self.m_defGroupDataList: "mapdef_GroupDataList" = None

    # Loading entity list
    self.m_csLoadingEntityList: "CNtlNaviCS" = None
    self.m_defLoadingEntityList: "vecdef_LoadingEntityList" = None

    # Instance handler
    self.m_defInstHandlerList: "mapdef_InstHandlerList" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetCurState(self) -> "eNAVI_PE_STATE": ...

    def SetCurState(self, eState) -> None: ...

    def GetImportPath(self) -> "char": ...

    def GetLoadedFlags(self) -> "char": ...

    def ImportPathData(self, pPath, byLoadFlags) -> "bool": ...

    def CheckLoadComplete(self) -> "bool": ...

    def CreateInstanceHandler(self, uiWorldID) -> "NAVI_INST_HANDLE": ...

    def DeleteInstanceHandler(self, hHandle) -> None: ...

    def DeleteAllInstanceHandler(self) -> None: ...

    def CanSupportAgent(self, fAgentRadius) -> "bool": ...

    def GetAttribute(self, x, z) -> "int": ...

    def GetTextAllIndex(self, x, z) -> "int": ...

    def GetZoneIndex(self, x, z) -> "int": ...

    def GetHeight(self, x, y, z) -> "float": ...

    def GetGuaranteedHeight(self, x, y, z) -> "float": ...

    def FindNearestPos(self, hHandle, fAgentRadius, vSourcePos, nHorizRange, nClosestRange) -> "bool": ...

    def FindNearestPos(self, hHandle, fAgentRadius, vSourcePos) -> "bool": ...

    def CollisionTest(self, hHandle, fAgentRadius, vSourcePos, vTargetPos, nHorizRange) -> "eCOL_TEST_RESULT": ...

    def CollisionTest(self, hHandle, fAgentRadius, vSourcePos, vTargetPos) -> "eCOL_TEST_RESULT": ...

    def FirstCollisionTest(self, hHandle, fAgentRadius, vSourcePos, vTargetPos, vFirstCollison) -> "eCOL_TEST_RESULT": ...

    def FindPath(self, hHandle, fAgentRadius, vSourcePos, vTargetPos, defNaviPosList) -> "bool": ...

    def IsValidPos(self, sSrcPos) -> "bool": ...

    # Tool interface
    # public:  (we are all consenting adults here)
    def GetGroundVertexCount(self) -> "int": ...

    def GetGroundVertexToBuffer(self, pBuffer) -> "bool": ...

    def GetNearestMesh(self, vPos) -> "iMesh": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...

    def ImportWorldInfo(self, pPath) -> "bool": ...

    def ImportWorldProperty(self, pPath) -> "bool": ...

    def ImportWorldProperty_OD(self, pPath) -> "bool": ...

    def DestroyWorldProperty_OD(self) -> None: ...

    def ImportWorldProperty_ID(self, pPath) -> "bool": ...

    def DestroyWorldProperty_ID(self) -> None: ...

    def ImportWorldGroup(self, pPath) -> "bool": ...

    def ImportWorldGroup_OD(self, pPath) -> "bool": ...

    def ImportWorldGroup_ID(self, pPath) -> "bool": ...

    def DestroyWorldGroup(self) -> None: ...

    def AttachEntityToLoad(self, pEntity) -> None: ...

    def UpdateEntityToLoad(self) -> "bool": ...

    def IsColProp_Sphere(self, x, z, fSX, fSZ, fSRadius) -> "bool": ...

    def IsColProp_Plane(self, x, z, fPX, fPZ, fPWidth, fPDepth) -> "bool": ...

    def GetGroupID(self, x, z) -> "int": ...

    def GetGroupData(self, result, x, z) -> None: ...



# #endif
