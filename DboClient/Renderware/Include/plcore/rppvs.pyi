# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rppvs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rppvs.h` (400 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Potentially Visible Set plug-in

#
#
# file :     rppvs.h
#
# abstract : handle culling of worldsectors in RenderWare
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Criterion Software Ltd.
#

# #ifndef _RPPVS_H  (preprocessor? i barely know her)
_RPPVS_H = True

#
# \defgroup rppvs RpPVS
# \ingroup pvs
#
# Geometric Potentially Visible Set Plugin for RenderWare Graphics.

#
# Defines

RpPVSVisMap = RwUInt8

PVSFROMWORLDSECTOR = lambda sector: None
((((sector))+rpPVSGlobals.sectorOffset))

WORLDSECTORFROMPVS = lambda pvs: None
((((pvs))-rpPVSGlobals.sectorOffset))

PVSFROMCONSTWORLDSECTOR = lambda sector: None
((((sector))+rpPVSGlobals.sectorOffset))


PVSCACHEFROMWORLD = lambda world: None
((((world))+rpPVSGlobals.worldOffset))
PVSCACHEFROMCONSTWORLD = lambda world: None
((((world))+rpPVSGlobals.worldOffset))

PVSVISMAPSETSECTOR = lambda _vismap, _id: None
(_vismap)[(_id) >> 3] |= (1 << ((_id) & 7))

PVSVISMAPUNSETSECTOR = lambda _vismap, _id: None
(_vismap)[(_id) >> 3] ^= (1 << ((_id) & 7))

PVSVISMAPGETSECTOR = lambda _vismap, _id: None
((_vismap)[(_id) >> 3] & (1 << ((_id) & 7)))

PVSVISMAPLENGTH = lambda _vismaplength, _nosectors: None
(_vismaplength) = ((_nosectors + 7) >> 3)


# Progress callback message types
rpPVSPROGRESSSTART = 20
rpPVSPROGRESSUPDATE = 12
rpPVSPROGRESSEND = 22

#
# \ingroup rppvs
# \ref RpPVSProgressCallBack
# This typedef sets the callback function for sampling within a world sector.
#
# \param value     A value between 0.0 and 100.0 to represent the percentage
# completion.
# \param msg       The message may take one of the following:
# \li rpPVSPROGRESSSTART
# The PVS creation process is about to start. The argument
# value is equal to 0.0.
# \li rpPVSPROGRESSUPDATE
# The PVS creation process has finished processing a
# subsection of the world. The argument value is equal to
# the percentage of the world processed up to this point.
# \li rpPVSPROGRESSEND
# The PVS creation process has ended. All world sectors
# have been processed. The argument value is equal to 100.0.
#
# \return  The progress callback may return FALSE to indicate that the
# generation of PVS data should terminate. Otherwise, return
# TRUE to continue.
#
# typedef             RwBool(*RpPVSProgressCallBack) (RwInt32 msg, RwReal value)


#
# \ingroup rppvs
# \ref RpPVSCallBack
# This typedef sets the callback function for sampling within a world sector.
#
# \param worldSector       A pointer to the \ref RpWorldSector being sampled.
# \param box               The bounding box of the region being sampled.
# \param pData             A pointer to private data for the sampling function.
#
# \return Pointer to the current world sector or NULL to terminate the
# iteration and exit early.
# typedef RpWorldSector *(*RpPVSCallBack) (RpWorldSector * worldSector, const RwBBox * box, void *pData)

RpPVSCallback = RpPVSCallBack

_RpPVSCallBack = struct _RpPVSCallBack

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class _RpPVSCallBack:
    self.callback: "RpPVSCallBack" = None
    self.data: "void" = None
# #endif /* (!defined(DOXYGEN)) */

class _rpPVSPartitionId(IntEnum):
    rpNAPVSPARTITIONID = 0
    rpPVSFRONT = auto()
    rpPVSBACK = auto()
    rpPVSSPLIT = auto()
    rpPVSCOPLANAR = auto()
    rpPVSPARTITIONIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
_rpPVSPartitionId = enum _rpPVSPartitionId

_rpPVSPolyList = struct _rpPVSPolyList
_rpPVSPolyListPtr = struct _rpPVSPolyList

_rpPVSPoly = struct _rpPVSPoly
_rpPVSPolyPtr = struct _rpPVSPoly

# #if (!defined(DOXYGEN))
_rpPVSPlaneEq = struct _rpPVSPlaneEq
@dataclass  # was a struct
class _rpPVSPlaneEq:
    self.x: "RwReal" = None
    self.y: "RwReal" = None
    self.z: "RwReal" = None
    self.w: "RwReal" = None

    self.l: "RwReal" = None
    /* recip of length of the normal */

    self.lastresult: "_rpPVSPartitionId" = None
    /* temp: stores result of last polygon wrt self plane */

RwV3i = struct RwV3i
@dataclass  # was a struct
class RwV3i:
    self.x: "RwInt32" = None
    self.y: "RwInt32" = None
    self.z: "RwInt32" = None

_rpPVSPolyRecord = struct _rpPVSPolyRecord
@dataclass  # was a struct
class _rpPVSPolyRecord:
    self.original: "RwBool" = None
    /* True if not a fragment */
    self.priority: "RwReal" = None
    /* Used for sorting, lower values higher priority */
    self.parent: "_rpPVSPolyListPtr" = None
    /* Unique pointer to original parent */
    self.geom: "_rpPVSPolyPtr" = None
    /* corners of the poly */
    self.plane: "_rpPVSPlaneEq" = None
    /* plane equation of the poly */
    self.home: "RwInt32" = None
    /* world sector id in range 0..numsectors */
    self.homeaddr: "RpWorldSector" = None
    /* world sector pointer */
    self.translucent: "RwBool" = None

    self.hasbeenclipper: "RwBool" = None
    /* Used during WA creation */

    # used by proximity culling, calculated once
    self.centroid: "RwV3d" = None
    self.radius: "RwReal" = None
    self.extreme: "RwV3d" = None
    /* the vertex furthest away from the centroid */

    self.coneRadius: "RwReal" = None
    /* Used during clipping only */


@dataclass  # was a struct
class _rpPVSPoly:
    self.v: "RwV3d" = None
    self.next: "_rpPVSPoly" = None

    self.pscalar: "RwInt32" = None
    /* Used during clipping only */
    self.scalar: "RwReal" = None
    /* Used during clipping only */
    self.shadowPlane: "_rpPVSPlaneEq" = None
    /* Used during clipping only */

@dataclass  # was a struct
class _rpPVSPolyList:
    self.data: "_rpPVSPolyRecord" = None
    self.next: "_rpPVSPolyList" = None

RpPVS = struct RpPVS

@dataclass  # was a struct
class RpPVS:
    self.sectorID: "RwInt32" = None
    self.vismaplength: "RwInt32" = None
    self.sampleKey: "RwInt32" = None

    self.vismap: "RpPVSVisMap" = None

    self.sectailpoly: "_rpPVSPolyListPtr" = None
    self.potential: "_rpPVSPartitionId" = None

    self.numpols: "RwUInt32" = None
    self.sbox: "RwBBox" = None
    self.gbox: "RwBBox" = None
    self.diagonal: "RwReal" = None
    self.centre: "RwV3d" = None
    self.axessig = [None] * 3  # was RwInt32[3]

RpPVSCache = struct RpPVSCache
@dataclass  # was a struct
class RpPVSCache:
    self.processed: "RwBool" = None
    self.formatted: "RwBool" = None
    self.NumWorldSectors: "RwInt32" = None

    self.ptotal: "RwInt32" = None
    self.paccept: "RwInt32" = None

    self.hooked: "RwBool" = None

    self.nextID: "RwUInt32" = None

    self.viscount: "RwInt32" = None

    self.progressCallBack: "RpPVSProgressCallBack" = None

    self.polygons: "_rpPVSPolyListPtr" = None

    self.renderCallBack: "RpWorldSectorCallBackRender" = None

RpPVSGlobalVars = struct RpPVSGlobalVars
@dataclass  # was a struct
class RpPVSGlobalVars:
    self.World: "RpWorld" = None

    self.worldOffset: "RwInt32" = None
    self.sectorOffset: "RwInt32" = None

    self.collis: "RwBool" = None
    self.bfc: "RwBool" = None


    self.progress_count: "RwInt32" = None
    self.diagonal: "RwReal" = None

    self.gran: "RwReal" = None

    self.InSector: "RwInt32" = None
    self.ViewPos: "RwV3d" = None
    self.CurrPVS: "RpPVS" = None
# #endif /* (!defined(DOXYGEN)) */


#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    rpPVSGlobals: "RpPVSGlobalVars" = None

    extern RpWorld *
    RpPVSSetProgressCallBack(RpWorld * wpWorld, RpPVSProgressCallBack callback)

    extern RpWorldSector *
    RpPVSSetViewPosition(RpWorld * wpWorld, RwV3d * pos)

    extern RpWorldSector *
    RpPVSSetViewSector(RpWorld * wpWorld, RpWorldSector * spSect)

    extern RpWorldSector *
    RpPVSSetWorldSectorPairedVisibility(RpWorldSector * spSectA, RpWorldSector * spSectB, RwBool visible, RwBool mutual)

    extern RpWorld *
    RpPVSDestroy(RpWorld * wpWorld)

    RwBool: "extern" = None
    RpPVSWorldSectorVisible(RpWorldSector * spSect)

    RwBool: "extern" = None
    RpPVSPluginAttach(void)

    RwBool: "extern" = None
    RpPVSQuery(RpWorld * wpWorld)

    RwBool: "extern" = None
    RpPVSAtomicVisible(RpAtomic * atom)

    extern RpWorld *
    RpPVSStatisticsGet(RpWorld * wpWorld, RwInt32 * ptotal, RwInt32 * paccept)

    RpPVSProgressCallBack: "extern" = None
    RpPVSGetProgressCallBack(RpWorld * wpWorld)

    extern RpWorld *
    RpPVSConstruct(RpWorld * wpWorld, RpPVSCallBack callback, void *pData)

    extern RpWorld*
    RpPVSConstructSector(RpWorld * wpWorld, RpWorldSector * spSector, RpPVSCallBack callback, void *pData)


    extern RpWorldSector *
    RpPVSGeneric(RpWorldSector * spSect, const RwBBox __RWUNUSED__ * box, void *data)

    RwBool: "extern" = None
    RpPVSSetCollisionDetection(RwBool collis)

    RwBool: "extern" = None
    RpPVSSetBackFaceCulling(RwBool bfc)

    extern RpWorld *
    RpPVSUnhook(RpWorld * wpWorld)

    extern RpWorld *
    RpPVSHook(RpWorld * wpWorld)

    extern RpWorldSector *
    RpPVSSetWorldSectorVisibility(RpWorldSector * spSect, RwBool visible)

    RwBool: "extern" = None
    RpPVSSamplePOV(RwV3d * pos, RwBool colltest)

    extern RxNodeDefinition *
    RxNodeDefinitionGetPVSWorldSectorCSL(void)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# These functions are added for backwards compatibility...
RpPVSCreate = (_wpWorld,
_raster, _zraster, _mindist, \
_maxdist, _maxdepth, _callback, _pData) \
def RpPVSConstruct(_wpWorld, _callback, _pData):

    RpPVSAddPOV = lambda _pos: None
    def RpPVSSamplePOV(_pos, arg1):

        RpPVSAddWorldSector = lambda _sector: None
        def RpPVSSetWorldSectorVisibility(_sector, arg1):

            RpPVSAddExtraPOV = lambda _world, _raster, _zraster, _mindist, _mazdist, _matrix: None
            MACRO_START \
{ \
rpPVSGlobals.World = (_world); \
RpPVSSamplePOV(&((_matrix).pos), True); \
\
MACRO_STOP


# #endif /*  _RPPVS_H */
