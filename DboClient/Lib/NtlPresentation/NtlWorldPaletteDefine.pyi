# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldPaletteDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldPaletteDefine.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTLWORLDPALETTEDEFINE_H__  (preprocessor? i barely know her)
__NTLWORLDPALETTEDEFINE_H__ = True


class eMAP_EDIT_MODE(IntEnum):
    eMEM_RAISE = 0
    eMEM_DROP = auto()
    eMEM_PLATEAU = auto()
    eMEM_JUST = auto()
    eMEM_STANDARDIZE = auto()
    eMEM_SMOOTH = auto()
    eMEM_CUSTOMIZE = auto()
    eMEM_CUSTOMIZE_E = auto()
    eMEM_SLOPE = auto()
    eMEM_SMOOTH_RANGE = auto()
    eMEM_ROAD = auto()
    eMEM_NUM = auto()

class eWATER_EDIT_MODE(IntEnum):
    eWEM_IDLE = 0
    eWEM_EDIT = auto()
    eWEM_MOVE = auto()
    eWEM_NUM = auto()

class eOBJ_EDIT_MODE(IntEnum):
    eOEM_IDLE = 0
    eOEM_PLACE = auto()
    eOEM_EDIT = auto()
    eOEM_MOVE = auto()
    eOEM_NUM = auto()

class eSPAWN_EDIT_MODE(IntEnum):
    eSEM_IDLE = 0
    eSEM_PLACE = auto()
    eSEM_EDIT = auto()
    eSEM_NUM = auto()

class ePALETTE_MODE(IntEnum):
    ePM_DEFAULT = 0
    ePM_TERRAIN = auto()
    ePM_TEXTURE = auto()
    ePM_DIFFUSE = auto()
    ePM_ORNAMENT = auto()
    ePM_FIELDUI = auto()
    ePM_WATER = auto()
    ePM_SHADOW = auto()
    ePM_EFFECT = auto()
    ePM_NM_PROP = auto()
    ePM_SE = auto()
    ePM_UNIT = auto()
    ePM_REGION = auto()
    ePM_TRIGGER = auto()
    ePM_SPAWN = auto()
    # CZ-SS
    #ePM_SOFTSPOT,
    ePM_PERFORMANCE_SECTORCULL = auto()
    ePM_PERFORMANCE_OCCLUSION = auto()
    ePM_PERFORMANCE_PVS = auto()
    ePM_PERFORMANCE_IMPOSTER = auto()
    ePM_SHORE_LINE = auto()
    ePM_DECAL = auto()
    ePM_PLANT = auto()
    ePM_WORLDLIGHT = auto()
    ePM_HEATHAZE = auto()
    ePM_LIGHTOBJECT = auto()
    ePM_LIGHTMODE = auto()
    ePM_GAMEPROPERTY = auto()
    ePM_SKYFLOATING = auto()  # 인도어에서는 FIELDUI를 사용하지 않기 때문에 SKYFLOATING PALETTE_MODE가 필요하다.
    ePM_DECAL_VOLUME = auto()
    ePM_DOJO = auto()

g_PaletteMode: "ePALETTE_MODE" = None
dGET_CUR_PALETTE = lambda : (g_PaletteMode)

g_MapEditMode: "eMAP_EDIT_MODE" = None
dGET_TERRAIN_MODE = lambda : (g_MapEditMode)

g_ObjEditMode: "eOBJ_EDIT_MODE" = None
dGET_MAPOBJ_MODE = lambda : (g_ObjEditMode)

g_SpawnEditMode: "eSPAWN_EDIT_MODE" = None
dGET_SPAWN_MODE = lambda : (g_SpawnEditMode)

g_WaterEditMode: "eWATER_EDIT_MODE" = None
dGET_WATER_MODE = lambda : (g_WaterEditMode)


# #endif __NTLWORLDPALETTEDEFINE_H__
