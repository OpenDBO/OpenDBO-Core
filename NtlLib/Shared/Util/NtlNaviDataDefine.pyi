# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlNaviDataDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlNaviDataDefine.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_NAVI_DATA_DEFINE_H__  (preprocessor? i barely know her)
__NTL_NAVI_DATA_DEFINE_H__ = True


class eNAVI_INFO(IntEnum):
    eNAVI_INFO_BASE = auto()
    eNAVI_INFO_WORLD = auto()
    eNAVI_INFO_WORLD_OUTDOOR = auto()
    eNAVI_INFO_WORLD_INDOOR = auto()
    eNAVI_INFO_GROUP_OUTDOOR = auto()
    eNAVI_INFO_GROUP_INDOOR = auto()
    eNAVI_INFO_PROP_OUTDOOR = auto()
    eNAVI_INFO_PROP_INDOOR = auto()


class eNAVI_WORLD_TYPE(IntEnum):
    eNAVI_WORLD_TYPE_OUTDOOR = auto()
    eNAVI_WORLD_TYPE_INDOOR = auto()

    eNAVI_WORLD_TYPE_INVALID = auto()

IDENTITY_SIZE_BY_BYTE = (4)

IDENTITY_NAVI_WORLD = ("NVWI")
IDENTITY_NAVI_GROUP = ("NVGI")
IDENTITY_NAVI_PROP = ("NVPI")

VERSION_NAVI_WORLD = (0)
VERSION_NAVI_GROUP = (0)
VERSION_NAVI_PROP = (0)

NAVI_WORLD_NAME = ("worldinfo.dat")
NAVI_GROUP_OUTDOOR_NAME = lambda b, p: sprintf( b, "groupinfo_od_%04d.dat", p )
NAVI_GROUP_INDOOR_NAME = lambda b: sprintf( b, "groupinfo_id.dat" )
NAVI_PROINFO_OUTDOOR_NAME = lambda b, p: sprintf( b, "propinfo_od_%04d.dat", p )
NAVI_PROINFO_INDOOR_NAME = lambda b, p: sprintf( b, "propinfo_id_%04d.dat.dat", p )


# #endif
