# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/NtlNaviDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/NtlNaviDefine.h` (275 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_DEFINE_H_  (preprocessor? i barely know her)
_NTL_NAVI_DEFINE_H_ = True


import vector  # surely this is on PyPI
import map  # surely this is on PyPI

# PathEngine (Windows-only SDK) is not needed by anything in this header; keep it for the Windows tools that
# get the PathEngine types through it.
# #ifdef _WIN32
from ..PathEngine.i_pathengine import *  # noqa: F403 (it is fine)
# #endif

#////////////////////////////////////////////////////////////////////////
# Attributes
#////////////////////////////////////////////////////////////////////////


# 프로그램에서 사용하는 하위 개념의 속성
class eDBO_WORLD_ATTR_BASIC(IntEnum):
    DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE = 0
    DBO_WORLD_ATTR_BASIC_FORBID_VEHICLE = auto()
    DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP = auto()
    DBO_WORLD_ATTR_BASIC_FORBID_PC_MOVE = auto()
    DBO_WORLD_ATTR_BASIC_FORBID_NPC_MOVE = auto()
    DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE = auto()
    DBO_WORLD_ATTR_BASIC_ENABLE_SWIM = auto()

    DBO_WORLD_ATTR_BASIC_MINI_INDOOR = auto()

    DBO_WORLD_ATTR_BASIC_DAMAGE_SMALL = auto()
    DBO_WORLD_ATTR_BASIC_DAMAGE_LARGE = auto()
    DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE = auto()
    DBO_WORLD_ATTR_BASIC_FREE_PVP_ZONE = auto()

    DBO_WORLD_ATTR_BASIC_COUNT = auto()

    DBO_WORLD_ATTR_BASIC_FIRST = DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE
    DBO_WORLD_ATTR_BASIC_LAST = DBO_WORLD_ATTR_BASIC_COUNT - 1


# 지형 툴에서 사용하는 상위 개념의 속성(eDBO_WORLD_ATTR_BASIC의 그룹)
class eDBO_WORLD_ATTR_GROUP(IntEnum):
    DBO_WORLD_ATTR_GROUP_TOWN = 0
    DBO_WORLD_ATTR_GROUP_SWIM = auto()
    DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE = auto()
    DBO_WORLD_ATTR_GROUP_FORBID_PC_SHOP = auto()
    DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE = auto()
    DBO_WORLD_ATTR_GROUP_FORBID_MOB_MOVE = auto()

    DBO_WORLD_ATTR_GROUP_LAVA = auto()
    DBO_WORLD_ATTR_GROUP_LAVA_SWIM = auto()
    DBO_WORLD_ATTR_GROUP_DRAGONBALL_SCRAMBLE_SAFE_ZONE = auto()
    DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE = auto()

    DBO_WORLD_ATTR_GROUP_MINI_INDOOR_TILE = 13
    DBO_WORLD_ATTR_GROUP_MINI_INDOOR_GATE = auto()
    DBO_WORLD_ATTR_GROUP_WORLD_SHADOW = auto()


DBO_WORLD_ATTR_BASIC_FLAG_FORBID_PC_BATTLE = (0x00000001 << DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE)
DBO_WORLD_ATTR_BASIC_FLAG_FORBID_VEHICLE = (0x00000001 << DBO_WORLD_ATTR_BASIC_FORBID_VEHICLE)
DBO_WORLD_ATTR_BASIC_FLAG_FORBID_PC_SHOP = (0x00000001 << DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP)
DBO_WORLD_ATTR_BASIC_FLAG_FORBID_PC_MOVE = (0x00000001 << DBO_WORLD_ATTR_BASIC_FORBID_PC_MOVE)
DBO_WORLD_ATTR_BASIC_FLAG_FORBID_NPC_MOVE = (0x00000001 << DBO_WORLD_ATTR_BASIC_FORBID_NPC_MOVE)
DBO_WORLD_ATTR_BASIC_FLAG_FORBID_MOB_MOVE = (0x00000001 << DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)
DBO_WORLD_ATTR_BASIC_FLAG_ENABLE_SWIM = (0x00000001 << DBO_WORLD_ATTR_BASIC_ENABLE_SWIM)


DBO_WORLD_ATTR_GROUP_FLAG_TOWN = (0x00000001 << DBO_WORLD_ATTR_GROUP_TOWN)
DBO_WORLD_ATTR_GROUP_FLAG_SWIM = (0x00000001 << DBO_WORLD_ATTR_GROUP_SWIM)
DBO_WORLD_ATTR_GROUP_FLAG_FORBID_PC_BATTLE = (0x00000001 << DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE)
DBO_WORLD_ATTR_GROUP_FLAG_FORBID_PC_SHOP = (0x00000001 << DBO_WORLD_ATTR_GROUP_FORBID_PC_SHOP)
DBO_WORLD_ATTR_GROUP_FLAG_FORBID_ALL_MOVE = (0x00000001 << DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE)
DBO_WORLD_ATTR_GROUP_FLAG_FORBID_MOB_MOVE = (0x00000001 << DBO_WORLD_ATTR_GROUP_FORBID_MOB_MOVE)
DBO_WORLD_ATTR_GROUP_FLAG_WORLD_SHADOW = (0x00000001 << DBO_WORLD_ATTR_GROUP_WORLD_SHADOW)


#////////////////////////////////////////////////////////////////////////
# Result
#////////////////////////////////////////////////////////////////////////


class eCOL_TEST_RESULT(IntEnum):
    eCOL_TEST_RESULT_FAILED = auto()  # 충돌 검사 실패
    eCOL_TEST_RESULT_INVALID_SRC_POS = auto()  # 시작 위치가 잘못 되었음
    eCOL_TEST_RESULT_INVALID_DEST_POS = auto()  # 종료 위치가 잘못 되었음
    eCOL_TEST_RESULT_NOT_SAME_GROUP = auto()  # 시작점과 목표점의 소속 그룹이 다름
    eCOL_TEST_RESULT_COL = auto()  # 충돌 되었음
    eCOL_TEST_RESULT_NO_COL = auto()  # 충돌 안되었음


#////////////////////////////////////////////////////////////////////////
# Path engine path and token
#////////////////////////////////////////////////////////////////////////


PE_MODEL_DATA_FOLDER = (".\\tool\\ToolShareData\\NaviModel\\")
PE_TEXTURE_DATA_FOLDER = (".\\tool\\ToolShareData\\NaviTexture\\")

PE_PATHENGINE_FOLDER = ("pathengine")
PE_PROPERTY_FOLDER = ("property")

PE_FIELD_GROUP_MESH_EXT = ("mf")
PE_FIELD_GROUP_COL_PRE_EXT = ("cf")
PE_FIELD_GROUP_PATH_FIND_PRE_EXT = ("pf")

PE_DATA_NAVI_MESH_KEY = ("_PE_Nav_")
PE_DATA_OBS_MESH_KEY = ("_PE_Obs_")
PE_DATA_MESH_EXT = (".tok")


#////////////////////////////////////////////////////////////////////////
# Path engine <=> world coordination
#////////////////////////////////////////////////////////////////////////


PATH_RATIO = (100.)
PATH_COORD_TO_WORLD_COORD = lambda  v : ((v) / PATH_RATIO)
WORLD_COORD_TO_PATH_COORD = lambda  v : ((v) * PATH_RATIO)


#////////////////////////////////////////////////////////////////////////
# Path engine numeric define
#////////////////////////////////////////////////////////////////////////


MAX_PATH_HEIGHT = (1500000) // 15000 * PATH_RATIO

PATH_HORIZ_RANGE = (2000) // 20 * PATH_RATIO
PATH_VERT_RANGE = (5000) // 50 * PATH_RATIO
PATH_CLOSEST_RANGE = (2000) // 20 * PATH_RATIO


#////////////////////////////////////////////////////////////////////////
# Path engine handler
#////////////////////////////////////////////////////////////////////////


@dataclass  # was a struct
class sNAVI_INST_HANDLER:
    self.uiWorldID: "int" = None
    self.pInnerData: "void" = None

NAVI_INST_HANDLE = void


#////////////////////////////////////////////////////////////////////////
# Math numeric define
#////////////////////////////////////////////////////////////////////////


NAVI_ZERO_THRESHOLD = (1e-06)

NAVI_PI = ((3.14159265358979))

NAVI_FLT_MAX = (3.402823466e+38)
NAVI_FLT_MIN = (1.175494351e-38)


#////////////////////////////////////////////////////////////////////////
# Agent
#////////////////////////////////////////////////////////////////////////


NAVI_AGENT_COORD_COUNT = (8)


#////////////////////////////////////////////////////////////////////////
# Loading information
#////////////////////////////////////////////////////////////////////////


class ePATH_DATA_LOAD_FLAG(IntEnum):
    ePATH_DATA_LOAD_FLAG_NO_LOADING = (0x00)
    ePATH_DATA_LOAD_FLAG_LOAD_ONLY_PROPERTY = (0x01)
    ePATH_DATA_LOAD_FLAG_LOAD_ONLY_WORLD = (0x02)
    ePATH_DATA_LOAD_FLAG_LOAD_ALL = ePATH_DATA_LOAD_FLAG_LOAD_ONLY_PROPERTY | ePATH_DATA_LOAD_FLAG_LOAD_ONLY_WORLD

vecdef_WorldIDList = list

# Tool 과 NtlNavi 에서의 통신을 위한 자료구조
vecdef_GroupIDList = list
mapdef_ExportList = dict


#////////////////////////////////////////////////////////////////////////
# Simple math ( Interface parameter )
#////////////////////////////////////////////////////////////////////////


@dataclass  # was a struct
class sNAVI_POS:
    float x, y, z

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

vecdef_NaviPosList = list


# Navigation backend per world ([Navigator] Backend / BackendOverride in GameServer.ini).
class eNAVI_BACKEND(IntEnum):
    eNAVI_BACKEND_PATHENGINE = 0  # original PathEngine data (default, Windows only)
    eNAVI_BACKEND_DETOUR = auto()  # Recast/Detour navmesh (baked data in [Navigator] DetourDataPath)
    eNAVI_BACKEND_SHADOW = auto()  # PathEngine answers, a sample of the calls is also compared with Detour

    eNAVI_BACKEND_COUNT = auto()


#////////////////////////////////////////////////////////////////////////
# Data for Rendering
#////////////////////////////////////////////////////////////////////////

@dataclass  # was a struct
class sNAVI_VERTEX:
    float x, y, z
    self.diffuse: "int" = None

    def __init__(self):
        diffuse = 0xFFFFFFFF

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

        diffuse = 0xFFFFFFFF

NAVI_RENDER_FVF = (D3DFVF_XYZ | D3DFVF_DIFFUSE )

@dataclass  # was a struct
class sNAVI_PE_VERTEX:
    long x, y
    self.z: "float" = None

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

# #endif
