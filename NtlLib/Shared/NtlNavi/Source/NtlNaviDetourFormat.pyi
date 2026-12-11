# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviDetourFormat.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviDetourFormat.h` (145 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_DETOUR_FORMAT_H_  (preprocessor? i barely know her)
_NTL_NAVI_DETOUR_FORMAT_H_ = True

#////////////////////////////////////////////////////////////////////////
#
# On-disk format of the Detour navigation data (path_navi_detour/<world>/).
# Shared by the GameServer backend (NtlNaviDetour.cpp) and the offline bake
# tool (NtlLib/Shared/NtlNavi/Tools/NaviBake). Little-endian, fixed-width
# fields only, so the same files load on Windows and Linux.
#
#   <world>/navi_detour.idx          sNAVI_DT_INDEX_HEADER + groups + radii
#   <world>/<group>.dtground         ground triangles (the PathEngine ground mesh,
#                                    no agent expansion) + XZ grid index.
#                                    Answers height / valid-position queries.
#   <world>/<group>_<radiusCm>.dtnav Detour navmesh of the walkable area of the
#                                    agent centre for one radius class (PathEngine
#                                    diamond shape, burnt-in obstacles included).
#
# Coordinates are world coordinates (metres): x, y (height), z. PathEngine
# coordinates are centimetres with y and z swapped (see PATH_RATIO).
#
#////////////////////////////////////////////////////////////////////////

import stdint  # surely this is on PyPI

NAVI_DT_INDEX_FILE_NAME = "navi_detour.idx"
NAVI_DT_GROUND_EXT = "dtground"
NAVI_DT_NAVMESH_EXT = "dtnav"

NAVI_DT_MAGIC_INDEX = 0x4954444E // "NDTI"
NAVI_DT_MAGIC_GROUND = 0x4754444E // "NDTG"
NAVI_DT_MAGIC_NAVMESH = 0x4E54444E // "NDTN"

NAVI_DT_FORMAT_VERSION = 1

NAVI_DT_MAX_RADIUS_CLASSES = 8

class eNAVI_DT_WORLD_TYPE(IntEnum):
    eNAVI_DT_WORLD_OUTDOOR = 0
    eNAVI_DT_WORLD_INDOOR = 1

# #pragma pack( push, 4 )

# Bake parameters (recorded so that a re-bake can be compared and reproduced)
@dataclass  # was a struct
class sNAVI_DT_BAKE_PARAMS:
    self.fCellSize: "float" = None  # Recast cs (m)
    self.fCellHeight: "float" = None  # Recast ch (m)
    self.fWalkableClimb: "float" = None  # m
    self.fWalkableHeight: "float" = None  # m
    self.nTileSizeCells: "int32_t" = None  # tile edge in cells
    self.fMaxEdgeLen: "float" = None  # m
    self.fMaxSimplificationError: "float" = None  # cells
    self.fDetailSampleDist: "float" = None  # m
    self.fDetailSampleMaxError: "float" = None  # m
    self.uiReserved = [None] * 3  # was uint32_t[3]

@dataclass  # was a struct
class sNAVI_DT_INDEX_HEADER:
    self.uiMagic: "uint32_t" = None  # NAVI_DT_MAGIC_INDEX
    self.uiVersion: "uint32_t" = None  # NAVI_DT_FORMAT_VERSION
    self.uiWorldID: "uint32_t" = None  # path_navi_data folder id
    self.uiWorldType: "uint32_t" = None  # eNAVI_DT_WORLD_TYPE
    self.uiRadiusCount: "uint32_t" = None  # radius classes baked (<= NAVI_DT_MAX_RADIUS_CLASSES)
    self.auiRadiusCm = [None] * NAVI_DT_MAX_RADIUS_CLASSES  # was uint32_t[NAVI_DT_MAX_RADIUS_CLASSES]  # agent radius in cm (worldinfo agency list * 100)
    self.uiGroupCount: "uint32_t" = None  # sNAVI_DT_INDEX_GROUP entries that follow
    self.sParams: "sNAVI_DT_BAKE_PARAMS" = None
    self.uiBakeTimeUtc: "uint32_t" = None  # seconds since 1970
    self.uiReserved = [None] * 7  # was uint32_t[7]

@dataclass  # was a struct
class sNAVI_DT_INDEX_GROUP:
    self.uiGroupID: "uint32_t" = None  # PathEngine group id (indoor: 0)
    self.uiSourceMeshCrc: "uint32_t" = None  # CRC32 of pathengine/<group>.mf the data was baked from
    self.uiSourceMeshSize: "uint32_t" = None  # bytes of pathengine/<group>.mf
    self.uiGroundTriCount: "uint32_t" = None
    self.auiTileCount = [None] * NAVI_DT_MAX_RADIUS_CLASSES  # was uint32_t[NAVI_DT_MAX_RADIUS_CLASSES]  # tiles per radius class (0 = no walkable area)
    self.afBMin = [None] * 3  # was float[3]
    self.afBMax = [None] * 3  # was float[3]

@dataclass  # was a struct
class sNAVI_DT_GROUND_HEADER:
    self.uiMagic: "uint32_t" = None  # NAVI_DT_MAGIC_GROUND
    self.uiVersion: "uint32_t" = None
    self.uiGroupID: "uint32_t" = None
    self.uiVertCount: "uint32_t" = None  # float[3] each
    self.uiTriCount: "uint32_t" = None  # uint32[3] each
    self.afBMin = [None] * 3  # was float[3]
    self.afBMax = [None] * 3  # was float[3]
    self.fGridCellSize: "float" = None  # m
    self.uiGridW: "uint32_t" = None  # cells along x
    self.uiGridH: "uint32_t" = None  # cells along z
    self.uiGridRefCount: "uint32_t" = None  # uint32 triangle refs
    self.uiReserved = [None] * 4  # was uint32_t[4]
    # float  verts[uiVertCount * 3]
    # uint32 tris[uiTriCount * 3]
    # uint32 cellStart[uiGridW * uiGridH + 1]
    # uint32 cellTris[uiGridRefCount]

@dataclass  # was a struct
class sNAVI_DT_NAVMESH_HEADER:
    self.uiMagic: "uint32_t" = None  # NAVI_DT_MAGIC_NAVMESH
    self.uiVersion: "uint32_t" = None
    self.uiGroupID: "uint32_t" = None
    self.uiRadiusCm: "uint32_t" = None
    self.afOrig = [None] * 3  # was float[3]  # dtNavMeshParams
    self.fTileWidth: "float" = None
    self.fTileHeight: "float" = None
    self.nMaxTiles: "int32_t" = None
    self.nMaxPolys: "int32_t" = None
    self.uiTileCount: "uint32_t" = None  # sNAVI_DT_NAVMESH_TILE entries that follow
    self.uiReserved = [None] * 4  # was uint32_t[4]
    # per tile: sNAVI_DT_NAVMESH_TILE + data[uiDataSize] (dtCreateNavMeshData output)

@dataclass  # was a struct
class sNAVI_DT_NAVMESH_TILE:
    self.nTileX: "int32_t" = None
    self.nTileY: "int32_t" = None
    self.uiDataSize: "uint32_t" = None

# #pragma pack( pop )

def NaviDtCrc32(pData, nSize, uiCrc=0) -> "uint32_t":
    p = (const unsigned char*)pData
    uiCrc = ~uiCrc
    for i in range(0, nSize):
        uiCrc ^= p[i]
        for k in range(0, 8):
            uiCrc = ( uiCrc >> 1 ) ^ ( 0xEDB88320 & ( 0 - ( uiCrc & 1 ) ) )
    return ~uiCrc

# #endif
