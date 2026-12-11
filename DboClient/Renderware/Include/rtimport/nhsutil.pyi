# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nhsutil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nhsutil.h` (150 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : nhsutl.h                                                      *
# *
# Purpose : World handling functions.                                     *
# *

# #ifndef RTNHSUTL_H  (preprocessor? i barely know her)
RTNHSUTL_H = True

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)

from nhsworld import *  # noqa: F403 (it is fine)
from rtimport import *  # noqa: F403 (it is fine)

#
# Defines

RwApplyTan = lambda _x: RwQuadTan(_x)
RwApplyATan = lambda _t: RwQuadATan(_t)
RwApplyATan2 = lambda _s, _c: RwQuadATan2(_s, _c)


RwBBoxAddPointMacro = lambda _boundBox, _vertex: None
MACRO_START \
{ \
if (_boundBox).inf.x > (_vertex).x:
    \
{ \
(_boundBox).inf.x = (_vertex).x; \
\
if (_boundBox).inf.y > (_vertex).y:
    \
{ \
(_boundBox).inf.y = (_vertex).y; \
\
if (_boundBox).inf.z > (_vertex).z:
    \
{ \
(_boundBox).inf.z = (_vertex).z; \
\
\
if (_boundBox).sup.x < (_vertex).x:
    \
{ \
(_boundBox).sup.x = (_vertex).x; \
\
if (_boundBox).sup.y < (_vertex).y:
    \
{ \
(_boundBox).sup.y = (_vertex).y; \
\
if (_boundBox).sup.z < (_vertex).z:
    \
{ \
(_boundBox).sup.z = (_vertex).z; \
\
\
MACRO_STOP


# #if (!defined(RwApplyTan))
RwApplyTan = lambda _x: RwTan(_x)
# #endif /* (!defined(RwApplyTan)) */

# #if (!defined(RwApplyATan))
RwApplyATan = lambda _t: RwATan(_t)
# #endif /* (!defined(RwApplyATan)) */

# #if (!defined(RwApplyATan))
RwApplyATan2 = lambda _s, _c: RwATan2(_s, _c)
# #endif /* (!defined(RwApplyATan)) */

#
# Global types

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Build sector stuff
    extern RtWorldImportBuildSector *
    _rtImportBuildSectorCreate(void)

    RwReal: "extern" = None
    _rtImportBuildSectorFindBBoxVolume(RwBBox *boundingBox)
    RwReal: "extern" = None
    _rtImportBuildSectorFindBBoxDiagonal(RwBBox *boundingBox)
    RwReal: "extern" = None
    _rtImportBuildSectorFindBBoxArea(RwBBox *boundingBox)
    RwReal: "extern" = None
    _rtWorldImportBuildSectorAreaOfWall(RwBBox *boundingBox, RwInt32 type)

    RwBool: "extern" = None
    _rtImportBuildSectorDestroy(RtWorldImportBuildSector *buildSector, RtWorldImportUserdataCallBacks *_rtWorldImportUserDataCallBacks)

    RwInt32: "extern" = None
    _rtImportBuildSectorFindNumTriangles(RtWorldImportBuildSector *buildSector)

    extern RtWorldImportBuildSector *
    _rtImportBuildSectorTriangulize(RtWorldImportBuildSector * buildSector, RwInt32 numTriangles, RtWorldImportUserdataCallBacks *_rtWorldImportUserDataCallBacks)


    # Build plane sector and plane sector stuff
    extern RtWorldImportBuildPlaneSector *
    _rtImportBuildPlaneSectorCreate(RwInt32 type,RwReal value)

    RwBool: "extern" = None
    _rtImportPlaneSectorDestroy(RtWorldImportBuildPlaneSector *sector)

    void: "extern" = None
    _rtImportPlaneSectorDestroyTree(RtWorldImportBuildPlaneSector *sector, RtWorldImportUserdataCallBacks *_rtWorldImportUserDataCallBacks)

    # World sector stuff
    extern RpWorldSector *
    _rtImportWorldSectorInitialize(RpWorldSector *worldSector, RpWorld *world, RwBBox *bbpBox, RwInt32 numTriangles, RwInt32 numVertices)

    RwBool: "extern" = None
    _rtImportWorldSectorCheck(RpWorldSector *worldSector)

    void: "extern" = None
    _rtImportBuildSectorCheck(RtWorldImportBuildSector *buildSector)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

_rtImportBuildPlaneSectorDestroy = lambda _sector: None
_rtImportPlaneSectorDestroy(_sector)

_rtImportBuildPlaneSectorDestroyTree = (_sector,
_rtWorldImportUserDataCallBacks) \
_rtImportPlaneSectorDestroyTree(_sector, \ _rtWorldImportUserDataCallBacks)

# #endif /* RTNHSUTL_H */
