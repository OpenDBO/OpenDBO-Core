# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/BaseType_Type.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/BaseType_Type.h` (280 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : BaseType_Type.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __BASE_TYPE_TYPE_H__  (preprocessor? i barely know her)
__BASE_TYPE_TYPE_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Forward Refenence Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Standard Template Library Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Const Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

class EEntityType(IntEnum):
    E_ENTITY_TYPE_NONE = 0x0
    E_ENTITY_TYPE_ATOMIC = 0x1
    E_ENTITY_TYPE_CLUMP = 0x2
    E_ENTITY_TYPE_LIGHT = 0x3
    E_ENTITY_TYPE_CAMERA = 0x4
    E_ENTITY_TYPE_EFFECT = 0x5
    E_ENTITY_TYPE_TEXTURE = 0x6
    E_ENTITY_TYPE_WORLD = 0x7
    E_ENTITY_TYPE_GEOMETRY = 0x8
    E_ENTITY_TYPE_MESH = 0x9
    E_ENTITY_TYPE_FOG = 0xA
    E_ENTITY_TYPE_SKY = 0xB
    E_ENTITY_TYPE_ENVIROMENT = 0xC
    E_ENTITY_TYPE_ANIMATION = 0xD
    E_ENTITY_TYPE_PLANE_SECTOR = 0xE
    E_ENTITY_TYPE_WORLD_SECTOR = 0xF
    E_ENTITY_TYPE_COUNT = auto()


class EEntityTypeFilter(IntEnum):
    E_ENTITY_TYPE_FILTER_NONE = 0x00000000
    E_ENTITY_TYPE_FILTER_ATOMIC = 0x00000002
    E_ENTITY_TYPE_FILTER_CLUMP = 0x00000004
    E_ENTITY_TYPE_FILTER_LIGHT = 0x00000008
    E_ENTITY_TYPE_FILTER_CAMERA = 0x00000010
    E_ENTITY_TYPE_FILTER_EFFECT = 0x00000020
    E_ENTITY_TYPE_FILTER_TEXTURE = 0x00000040
    E_ENTITY_TYPE_FILTER_WORLD = 0x00000080
    E_ENTITY_TYPE_FILTER_GEOMETRY = 0x00000100
    E_ENTITY_TYPE_FILTER_MESH = 0x00000200
    E_ENTITY_TYPE_FILTER_FOG = 0x00000400
    E_ENTITY_TYPE_FILTER_SKY = 0x00000800
    E_ENTITY_TYPE_FILTER_ENVIROMENT = 0x00001000
    E_ENTITY_TYPE_FILTER_ANIMATION = 0x00002000
    E_ENTITY_TYPE_FILTER_PLANE_SECTOR = 0x00004000
    E_ENTITY_TYPE_FILTER_WORLD_SECTOR = 0x00008000
    E_ENTITY_TYPE_FILTER_ALL = 0x0000FFFF


class EEntityCategory(IntEnum):
    E_ENTITY_CATEGORY_NORMAL = 0
    E_ENTITY_CATEGORY_INTERNAL = 1
    E_ENTITY_CATEGORY_HELPER = 2
    E_ENTITY_CATEGORY_EXTERNAL = 3
    E_ENTITY_CATEGORY_COUNT = auto()


class EEntityCategoryFilter(IntEnum):
    E_ENTITY_CATEGORY_FILTER_NORMAL = 0x01
    E_ENTITY_CATEGORY_FILTER_INTERNAL = 0x02
    E_ENTITY_CATEGORY_FILTER_HELPER = 0x04
    E_ENTITY_CATEGORY_FILTER_EXTERNAL = 0x08
    E_ENTITY_CATEGORY_FILTER_ALL = 0xFF


class EEntityContainerType(IntEnum):
    E_ENTITY_CONTAINER_TYPE_NONE = 0
    E_ENTITY_CONTAINER_TYPE_LIST = 1
    E_ENTITY_CONTAINER_TYPE_CUBE = 2
    E_ENTITY_CONTAINER_TYPE_HASH_MAP = 3
    E_ENTITY_CONTAINER_TYPE_HASH_TABLE = 4
    E_ENTITY_CONTAINER_TYPE_PERPERTY_SORT = 5
    E_ENTITY_CONTAINER_TYPE_COUNT = auto()


class EEntityState(IntEnum):
    ENTITY_COMMAND_STATE_NONE = 0
    ENTITY_COMMAND_STATE_CREATED = 1
    ENTITY_COMMAND_STATE_VISIBLE = 2
    ENTITY_COMMAND_STATE_INVISIBLE = 4
    ENTITY_COMMAND_STATE_DESTROYED = 8
    ENTITY_COMMAND_STATE_COUNT = auto()


class EEntityContainerTypeFilter(IntEnum):
    E_ENTITY_CONTAINER_TYPE_FILTER_NONE = 0x00
    E_ENTITY_CONTAINER_TYPE_FILTER_LIST = 0x02
    E_ENTITY_CONTAINER_TYPE_FILTER_CUBE = 0x04
    E_ENTITY_CONTAINER_TYPE_FILTER_ALL = 0xFF


class EItemType(IntEnum):
    E_ITEM_TYPE_NONE = 0
    E_ITEM_TYPE_PROPERTY = 1
    E_ITEM_TYPE_ENTITY = 2
    E_ITEM_TYPE_COUNT = auto()


class EEntityCommandType(IntEnum):
    ENTITY_COMMAND_TYPE_NONE = auto()

    ENTITY_COMMAND_TYPE_CREATE = auto()
    ENTITY_COMMAND_TYPE_DESTROY = auto()

    ENTITY_COMMAND_TYPE_ATTACH = auto()
    ENTITY_COMMAND_TYPE_DETACH = auto()

    ENTITY_COMMAND_TYPE_MOVE = auto()
    ENTITY_COMMAND_TYPE_ROTATE = auto()
    ENTITY_COMMAND_TYPE_SCALE = auto()

    ENTITY_COMMAND_TYPE_SELECT = auto()
    ENTITY_COMMAND_TYPE_UNSELECT = auto()

    ENTITY_COMMAND_TYPE_REPORT = auto()
    ENTITY_COMMAND_TYPE_VERIFY = auto()

    ENTITY_COMMAND_TYPE_ETCS = auto()

    ENTITY_COMMAND_TYPE_COUNT = auto()


class EEntityCommandCategory(IntEnum):
    ENTITY_COMMAND_CATEGORY_NONE = auto()

    ENTITY_COMMAND_CATEGORY_TEMP = auto()
    ENTITY_COMMAND_CATEGORY_UNDO = auto()
    ENTITY_COMMAND_CATEGORY_REDO = auto()

    ENTITY_COMMAND_CATEGORY_COUNT = auto()


ENTITY_RENDER_PRIORITY_NONE = 0x00
ENTITY_RENDER_PRIORITY_FIRST = 0x01
ENTITY_RENDER_PRIORITY_CAMERA_DEFAULT = 0x18
ENTITY_RENDER_PRIORITY_LIGHT_DEFAULT = 0x48
ENTITY_RENDER_PRIORITY_NORMAL_DEFAULT = 0x88
ENTITY_RENDER_PRIORITY_EXTERNAL_DEFAULT = 0xA8
ENTITY_RENDER_PRIORITY_LAST = 0xFE
ENTITY_RENDER_PRIORITY_NOT_RENDERED = 0xFF


class EEntityEventType(IntEnum):
    E_ENTITY_EVENT_TYPE_NONE = 0x00
    E_ENTITY_EVENT_TYPE_LIGHT_COLOR = 0x01
    E_ENTITY_EVENT_TYPE_COUNT = auto()


class EEntityEventApplyType(IntEnum):
    E_ENTITY_EVENT_APPLY_TYPE_NONE = auto()
    E_ENTITY_EVENT_APPLY_TYPE_DIRECT = auto()
    E_ENTITY_EVENT_APPLY_TYPE_OVER_TIME = auto()
    E_ENTITY_EVENT_APPLY_TYPE_COUNT = auto()


class EEntityAlphaLevel(IntEnum):
    E_ENTITY_ALPHA_LEVEL_NONE = 0
    E_ENTITY_ALPHA_LEVEL_TREE = 16


class EUVAnimationLayer(IntEnum):
    E_UV_ANIMATION_LAYER_BASE = 0
    E_UV_ANIMATION_LAYER_DUAL = 1
    E_UV_ANIMATION_LAYER_COUNT = 2


#-----------------------------------------------------------------------------
# Macro & Template Function Table
#-----------------------------------------------------------------------------

def ConvertEntityTypeToFilter(eType) -> "EEntityTypeFilter":
    if eType > E_ENTITY_TYPE_NONE and eType < E_ENTITY_TYPE_COUNT:
        return EEntityTypeFilter(0x01 << RwInt8(eType))

    return E_ENTITY_TYPE_FILTER_NONE


def IsEntityTypeInFilter(eType, eTypeFilter) -> "RwBool":
    if ConvertEntityTypeToFilter( eType ) & eTypeFilter:
        return True
    else:
        return False


def ConvertEntityCategoryToFilter(eCategory) -> "EEntityCategoryFilter":
    if eCategory >= E_ENTITY_CATEGORY_NORMAL and eCategory < E_ENTITY_CATEGORY_COUNT:
        return EEntityCategoryFilter(0x01 << RwInt8(eCategory))

    return E_ENTITY_CATEGORY_FILTER_NORMAL


def IsEntityCategoryInFilter(eCategory, eCategoryFilter) -> "RwBool":
    if ConvertEntityCategoryToFilter( eCategory ) & eCategoryFilter:
        return True
    else:
        return False


# #endif //__BASE_TYPE_TYPE_H__

#*****************************************************************************
#
# End of File : BaseType_Type.h
#
#*****************************************************************************
