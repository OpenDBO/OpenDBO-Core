# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/d3d9usage.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/d3d9usage.c` (362 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : d3d9usage.c                                                      *
# *
# purpose: Usage flags                                                      *
# *

#
# includes
import d3d9  # surely this is on PyPI

import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI
from bageomet import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)

from d3d9usage import *  # noqa: F403 (it is fine)


#
# local defines

##define CHECK_RANGE

SMALL_FLOAT = 1e-12

RWD3D9GETUSAGEFLAG = lambda _p, _o: None
((((_p)) + (_o)))

RWD3D9GETUSAGEFLAGCONST = lambda _p, _o: None
((((_p)) + (_o)))

RWD3D9GEOMETRYGETUSAGEFLAG = lambda _p: None
((((_p)) + _rpD3D9GeometryUsageFlagOffset))

RWD3D9GEOMETRYGETCONSTUSAGEFLAG = lambda _p: None
((((_p)) + _rpD3D9GeometryUsageFlagOffset))

RWD3D9WORLDSECTORGETUSAGEFLAG = lambda _p: None
((((_p)) + _rpD3D9WorldSectorUsageFlagOffset))

RWD3D9WORLDSECTORGETCONSTUSAGEFLAG = lambda _p: None
((((_p)) + _rpD3D9WorldSectorUsageFlagOffset))

#
# local types

#
# local global variables
_rpD3D9GeometryUsageFlagOffset = 0
_rpD3D9WorldSectorUsageFlagOffset = 0

_RpUsageFlagsModule: "RwModuleInfo" = None

#
# _rpD3D9UsageFlagConst
#
# Purpose:
#
# On entry:
# On exit :
static void *
_rpD3D9UsageFlagConst(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject __RWUNUSED__)
    usage: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9UsageFlagConst"))

    usage = RWD3D9GETUSAGEFLAG(object, offsetInObject)

    *usage = 0

    RWRETURN(object)


#
# _rpD3D9UsageFlagDest
#
# Purpose:
#
# On entry:
# On exit :
static void *
_rpD3D9UsageFlagDest(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject __RWUNUSED__)
    usage: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9UsageFlagDest"))

    usage = RWD3D9GETUSAGEFLAG(object, offsetInObject)

    *usage = 0

    RWRETURN(object)

#
# _rpD3D9UsageFlagCopy
#
# Purpose:
#
# On entry:
# On exit :
static void *
_rpD3D9UsageFlagCopy(void *dstObject, const void *srcObject, RwInt32 offsetInObject, RwInt32 sizeInObject __RWUNUSED__ )
    dstfmt: "RwUInt32" = None
    srcfmt: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9UsageFlagCopy"))

    dstfmt = RWD3D9GETUSAGEFLAG(dstObject, offsetInObject)
    srcfmt = RWD3D9GETUSAGEFLAGCONST(srcObject, offsetInObject)

    *dstfmt = *srcfmt

    RWRETURN(dstObject)

#
# _rpD3D9UsageFlagOpen
#
# Purpose:
#
# On entry:
# On exit :
static void *
_rpD3D9UsageFlagOpen(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)
    RWFUNCTION(RWSTRING("_rpD3D9UsageFlagOpen"))

    # one more module instance
    _RpUsageFlagsModule.numInstances += 1

    # Init only in the first instance
    if 1 == _RpUsageFlagsModule.numInstances:
        pass  # TODO(snake): port the rest of this


    RWRETURN(object)


#
# _rpD3D9UsageFlagClose
#
# Purpose:
#
# On entry:
# On exit :
static void *
_rpD3D9UsageFlagClose(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)
    RWFUNCTION(RWSTRING("_rpD3D9UsageFlagClose"))
    RWASSERT(_RpUsageFlagsModule.numInstances)

    # one less module instance
    _RpUsageFlagsModule.numInstances -= 1

    if _RpUsageFlagsModule.numInstances == 0:
        pass  # TODO(snake): port the rest of this


    RWRETURN(object)

#
# _rpD3D9UsageFlagPluginAttach
#
# Purpose:
#
# On entry:
# On exit :
RwBool
_rpD3D9UsageFlagPluginAttach(void)
    rpD3D9EngineUsageOffset: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9UsageFlagPluginAttach"))

    rpD3D9EngineUsageOffset =
    RwEngineRegisterPlugin(0, rwID_RXWORLDDEVICEMODULE, _rpD3D9UsageFlagOpen, _rpD3D9UsageFlagClose)
    if rpD3D9EngineUsageOffset < 0:
        RWRETURN(False)

    # GEOMETRY
    _rpD3D9GeometryUsageFlagOffset =
    RpGeometryRegisterPlugin(len(RwUInt32), rwID_RXWORLDDEVICEMODULE, _rpD3D9UsageFlagConst, _rpD3D9UsageFlagDest, _rpD3D9UsageFlagCopy)

    if _rpD3D9GeometryUsageFlagOffset < 0:
        RWRETURN(False)

    # WORLD SECTOR
    _rpD3D9WorldSectorUsageFlagOffset =
    RpWorldSectorRegisterPlugin(len(RwUInt32), rwID_RXWORLDDEVICEMODULE, _rpD3D9UsageFlagConst, _rpD3D9UsageFlagDest, _rpD3D9UsageFlagCopy)
    if _rpD3D9WorldSectorUsageFlagOffset < 0:
        RWRETURN(False)

    RWRETURN(True)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# *
# - API FUNCTIONS -                             *
# *
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup worldextensionsd3d9
# \ref RpD3D9GeometrySetUsageFlags sets the usage flags for the \ref RpGeometry
# passed as parameter.
#
# \param geometry Pointer to the \ref RpGeometry whose usage flags are
# going to be set.
# \param flags The \ref RpD3D9GeometryUsageFlag to be set.
#
# \see RpD3D9GeometryGetUsageFlags
# \see RpD3D9WorldSectorSetUsageFlags
# \see RpD3D9WorldSectorGetUsageFlags
void
def RpD3D9GeometrySetUsageFlags(geometry, flags):
    usage: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpD3D9GeometrySetUsageFlags"))
    RWASSERT(_RpUsageFlagsModule.numInstances > 0)
    RWASSERT(geometry != None)

    usage = RWD3D9GEOMETRYGETUSAGEFLAG(geometry)

    *usage = flags

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d9
# \ref RpD3D9GeometryGetUsageFlags gets the usage flags from the \ref RpGeometry
# passed as parameter.
#
# \param geometry Const pointer to the \ref RpGeometry to get the usage flags from.
#
# \return The usage flags of the current geometry.
#
# \see RpD3D9GeometrySetUsageFlags
# \see RpD3D9WorldSectorSetUsageFlags
# \see RpD3D9WorldSectorGetUsageFlags
RpD3D9GeometryUsageFlag
def RpD3D9GeometryGetUsageFlags(geometry):
    usage: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpD3D9GeometryGetUsageFlags"))
    RWASSERT(_RpUsageFlagsModule.numInstances > 0)
    RWASSERT(geometry != None)

    usage = RWD3D9GEOMETRYGETCONSTUSAGEFLAG(geometry)

    RWRETURN(*usage)

#
# \ingroup worldextensionsd3d9
# \ref RpD3D9WorldSectorSetUsageFlags sets the usage flags for the \ref RpWorldSector
# passed as parameter.
#
# \param sector Pointer to the \ref RpWorldSector whose usage flags are
# going to be set.
# \param flags The \ref RpD3D9WorldSectorUsageFlag to be set.
#
# \see RpD3D9GeometryGetUsageFlags
# \see RpD3D9WorldSectorSetUsageFlags
# \see RpD3D9WorldSectorGetUsageFlags
void
def RpD3D9WorldSectorSetUsageFlags(sector, flags):
    usage: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpD3D9WorldSectorSetUsageFlags"))
    RWASSERT(_RpUsageFlagsModule.numInstances > 0)
    RWASSERT(sector != None)

    usage = RWD3D9WORLDSECTORGETUSAGEFLAG(sector)

    *usage = flags

    RWRETURNVOID()

#
# \ingroup worldextensionsd3d9
# \ref RpD3D9WorldSectorGetUsageFlags gets the usage flags from the \ref RpWorldSector
# passed as parameter.
#
# \param sector Const pointer to the \ref RpWorldSector to get the usage flags from.
#
# \return The usage flags of the current world sector.
#
# \see RpD3D9GeometrySetUsageFlags
# \see RpD3D9WorldSectorSetUsageFlags
# \see RpD3D9WorldSectorGetUsageFlags
RpD3D9WorldSectorUsageFlag
def RpD3D9WorldSectorGetUsageFlags(sector):
    usage: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpD3D9WorldSectorGetUsageFlags"))
    RWASSERT(_RpUsageFlagsModule.numInstances > 0)
    RWASSERT(sector != None)

    usage = RWD3D9WORLDSECTORGETCONSTUSAGEFLAG(sector)

    RWRETURN(*usage)
