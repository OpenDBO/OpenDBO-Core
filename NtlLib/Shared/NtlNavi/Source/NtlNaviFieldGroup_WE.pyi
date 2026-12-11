# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviFieldGroup_WE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviFieldGroup_WE.h` (179 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_FIELD_GROUP_WE_H_  (preprocessor? i barely know her)
_NTL_NAVI_FIELD_GROUP_WE_H_ = True


from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from ...PathEngine.i_pathengine import *  # noqa: F403 (it is fine)
from NtlNaviMath import *  # noqa: F403 (it is fine)
from NtlNaviEntity import *  # noqa: F403 (it is fine)

import vector  # surely this is on PyPI

CNtlNaviWorld_WE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviFieldHeight_WE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviFieldGroup_WE(CNtlNaviEntity_WE):
    # Declarations
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sAGENT:
        self.lRadius: "long" = None
        self.pShape: "iShape" = None

    listdef_AgentList = list

    mapdef_FieldHeightList = dict

    class CFieldGroup:
        # public:  (we are all consenting adults here)
        listdef_NaviFieldHeightList = list

        # protected:  (we are all consenting adults here)
        self.m_clWorldRgn: "CNaviAABB" = None
        self.m_fWorldTileSize: "float" = None
        self.m_nFieldCrossCnt: "int" = None
        self.m_nFieldCnt: "int" = None
        self.m_ppNaviFieldHeightList: "CNtlNaviFieldHeight_WE" = None
        self.m_defFieldHeightList: "listdef_NaviFieldHeightList" = None

        # public:  (we are all consenting adults here)
        def __init__(self): ...
        def __del__(self): ...

        # public:  (we are all consenting adults here)
        def Create(self, clWorldRgn, fWorldTileSize) -> "bool": ...
        def Delete(self) -> None: ...

        # public:  (we are all consenting adults here)
        def IsValid(self, fX, fZ) -> "bool": ...
        def GetHeight(self, fX, fZ) -> "float": ...

        def AttachField(self, pNaviFieldHeight) -> "bool": ...
        def ClearField(self) -> None: ...

    class CGroupEntity(iFaceVertexMesh):
        # public:  (we are all consenting adults here)
        @dataclass  # was a struct
        class sFace:
            def __init__(self):
                return
            def __init__(self, ver0, ver1, ver2):
                ver[0] = ver0
                ver[1] = ver1
                ver[2] = ver2
            def __init__(self, clVal):
                ver[0] = clVal.ver[0]
                ver[1] = clVal.ver[1]
                ver[2] = clVal.ver[2]

            self.ver = [None] * 3  # was tSigned32[3]
        FaceList = list

        # public:  (we are all consenting adults here)
        self.m_clGroupRgn: "CNaviAABB" = None
        self.m_fWorldTileSize: "float" = None
        self.m_pFieldGroup: "CFieldGroup" = None

        # protected:  (we are all consenting adults here)
        self.m_nVertCrossCnt: "int" = None
        self.m_nVertVerticalCnt: "int" = None
        self.m_nVertCnt: "int" = None
        self.m_defFaceList: "FaceList" = None

        # public:  (we are all consenting adults here)
        def Build(self) -> None: ...

        def IsValid(self, vertex) -> "bool": ...

        # public:  (we are all consenting adults here)
        def __init__(self): ...
        def __del__(self): ...

        # public:  (we are all consenting adults here)
        def faces(self) -> "tSigned32":
            return m_defFaceList.size()

        def vertices(self) -> "tSigned32":
            return m_nVertCnt

        def vertexIndex(self, face, vertexInFace) -> "tSigned32":
            return m_defFaceList[face].ver[vertexInFace]

        def vertexX(self, vertex) -> "tSigned32":
            return WORLD_COORD_TO_PATH_COORD( (vertex % m_nVertCrossCnt) * m_fWorldTileSize + m_clGroupRgn.minPos.x )

        def vertexY(self, vertex) -> "tSigned32":
            return WORLD_COORD_TO_PATH_COORD( (vertex / m_nVertCrossCnt) * m_fWorldTileSize + m_clGroupRgn.minPos.z )

        def vertexZ(self, vertex) -> "float":
            fX = (vertex % m_nVertCrossCnt) * m_fWorldTileSize + m_clGroupRgn.minPos.x
            fZ = (vertex / m_nVertCrossCnt) * m_fWorldTileSize + m_clGroupRgn.minPos.z

            return WORLD_COORD_TO_PATH_COORD( m_pFieldGroup.GetHeight( fX, fZ ) )

        def faceAttribute(self, face, attributeIndex) -> "tSigned32":
            return -1


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlNaviWorld_WE" = None

    self.m_nGroupSize: "int" = None

    self.m_fGroupOverlap: "float" = None

    self.m_defAgentList: "listdef_AgentList" = None

    self.m_defFieldHeightList: "mapdef_FieldHeightList" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetParent(self) -> "CNtlNaviWorld_WE": ...
    def SetParent(self, pParent) -> None: ...

    def GetGroupSize(self) -> "int": ...
    def SetGroupSize(self, nGroupSize) -> None: ...

    def GetGroupOverlap(self) -> "float": ...
    def SetGroupOverlap(self, fGroupOverlap) -> None: ...

    def AttachAgent(self, lRadius) -> "bool": ...
    def ClearAgent(self) -> None: ...

    def AttachFieldHeight(self, pFieldHeight) -> "bool": ...
    def ClearFieldHeightList(self) -> None: ...

    def ImportWorldData(self, pPath) -> "bool": ...
    def ExportPathData(self, pPath) -> "bool": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...


# #endif
