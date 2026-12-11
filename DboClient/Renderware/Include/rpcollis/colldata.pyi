# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcollis/colldata.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpcollis/colldata.h` (136 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    colldata.h
# Purpose: Collision data management

# #ifndef COLLDATA_H  (preprocessor? i barely know her)
COLLDATA_H = True

#
# Global Types

#
# Internal globals/macros

_rpCollisionNumInstances: "RwInt32" = None
_rpCollisionGlobalRefOffset: "RwInt32" = None
_rpCollisionAtomicRefOffset: "RwInt32" = None


_rpCollisionGlobalRefMacro = lambda : None
(*RWPLUGINOFFSET(RwUInt32, RwEngineInstance, _rpCollisionGlobalRefOffset))

_rpCollisionAtomicRefMacro = lambda _atomic: None
(*RWPLUGINOFFSET(RwUInt32, _atomic, _rpCollisionAtomicRefOffset))


# RWPUBLIC

#
# API types/globals/macros

# #if !defined(DOXYGEN)
RpCollisionData = struct RpCollisionData
@dataclass  # was a struct
class RpCollisionData:
    self.tree: "RpCollTree" = None
# #endif /* !defined(DOXYGEN) */

_rpCollisionGeometryGetDataMacro = lambda _geometry: None
def RWPLUGINOFFSET(arg0, _geometry, _rpCollisionGeometryDataOffset):

    _rpCollisionWorldSectorGetDataMacro = lambda _sector: None
    def RWPLUGINOFFSET(arg0, _sector, _rpCollisionWorldSectorDataOffset):


        # #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

        RpCollisionGeometryGetCollTree = lambda _geometry: None
        (_rpCollisionGeometryGetDataMacro(_geometry).tree)

RpCollisionWorldSectorGetCollTree = lambda _sector: None
(_rpCollisionWorldSectorGetDataMacro(_sector).tree)

# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


#
# Functions

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    _rpCollisionGeometryDataOffset: "RwInt32" = None
    _rpCollisionWorldSectorDataOffset: "RwInt32" = None

    #
    # Collision data

    RwBool: "extern" = None
    RpCollisionPluginAttach(void)

    #
    # Worlds
    RwBool: "extern" = None
    RpCollisionWorldQueryData(RpWorld *world)

    extern RpWorld *
    RpCollisionWorldDestroyData(RpWorld *world)

    #
    # World Sectors

    extern RpWorldSector *
    RpCollisionWorldSectorDestroyData(RpWorldSector *worldSector)

    RwBool: "extern" = None
    RpCollisionWorldSectorQueryData(RpWorldSector *worldSector)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    extern RpCollTree *
    RpCollisionWorldSectorGetCollTree(RpWorldSector *worldSector)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    extern RpWorldSector *
    _rpCollisionWorldSectorSetCollTree(RpWorldSector *worldSector, RpCollTree *collTree)
    #
    # Geometries

    extern RpGeometry *
    RpCollisionGeometryDestroyData(RpGeometry *geometry)

    RwBool: "extern" = None
    RpCollisionGeometryQueryData(RpGeometry *geometry)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    extern RpCollTree *
    RpCollisionGeometryGetCollTree(RpGeometry *geometry)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    extern RpGeometry *
    _rpCollisionGeometrySetCollTree(RpGeometry *geometry, RpCollTree *collTree)


    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* COLLDATA_H */
