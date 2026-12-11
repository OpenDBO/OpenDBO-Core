# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nhsworld.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nhsworld.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : nhsworld.h                                                    *
# *
# Purpose : World handling functions.                                     *
# *

# #ifndef RTNHSWORLD_H  (preprocessor? i barely know her)
RTNHSWORLD_H = True

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rtimport import *  # noqa: F403 (it is fine)

#
# Defines


RtWorldImportGetMaterialMacro = lambda _nohsworld, _matInd: None
( (_nohsworld) ? \ rpMaterialListGetMaterial(&(_nohsworld).matList, (_matInd)): \ (None) )


#
# Global types




#
# Build plane sector -
# the beginning of this needs to look like a RwPlaneSector
RtWorldImportBuildPlaneSector = struct RtWorldImportBuildPlaneSector
@dataclass  # was a struct
class RtWorldImportBuildPlaneSector:
    # Polymorphism by inclusion - this way we can make conversion easier
    # (at the cost of 12 bytes per plane sector)
    # We'll just treat this whole structure as though it were an
    # RwPlaneSector - OK, since this is a transient stage.
    self.planeSector: "RpPlaneSector" = None

#
# External variables

_rtWorldImportTotalPolysInWorld: "RwInt32" = None
_rtWorldImportNumPolysInLeaves: "RwInt32" = None
_rtWorldImportNumPolysInCompressedLeaves: "RwInt32" = None

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RpSector *
    _rtImportWorldSectorCompressTree(RpSector *rootSector, RpWorld *world, RpMaterialList *noHsMatList, RtWorldImportUserdataCallBacks *_rtWorldImportUserDataCallBacks)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RTNHSWORLD_H */
