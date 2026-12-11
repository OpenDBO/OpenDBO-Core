# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Collis/collis/NtlCollis.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Collis/collis/NtlCollis.c` (467 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from rwcore import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rtintsec import *  # noqa: F403 (it is fine)

from ctdata import *  # noqa: F403 (it is fine)
from ctquery import *  # noqa: F403 (it is fine)
from colldata import *  # noqa: F403 (it is fine)
from collquery import *  # noqa: F403 (it is fine)

from NtlCollis import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	Declaration
#
#////////////////////////////////////////////////////////////////////////


# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    cur: "RwLLLink" = None
    end: "RwLLLink" = None



#////////////////////////////////////////////////////////////////////////
#
#	Macro
#
#////////////////////////////////////////////////////////////////////////


WorldSectorAtomicItInitMacro = lambda _it, _sector: None
MACRO_START \
{ \
list = &(_sector).collAtomicsInWorldSector; \
(_it).end = rwLinkListGetTerminator(list); \
(_it).cur = rwLinkListGetFirstLLLink(list); \
\
MACRO_STOP

WorldSectorAtomicItFinishedMacro = lambda _it: ((_it).cur == (_it).end)

WorldSectorAtomicItGetNextMacro = lambda _it, _atomic: None
MACRO_START \
{ \
tie = rwLLLinkGetData((_it).cur, RpTie, lAtomicInWorldSector); \
(_atomic) = tie.apAtom; \
(_it).cur = rwLLLinkGetNext((_it).cur); \
\
MACRO_STOP


LineStartNotEqualToEnd = lambda _line: None
( ((_line).start.x != (_line).end.x) \ or ((_line).start.y != (_line).end.y) \ or ((_line).start.z != (_line).end.z))


SphereBBoxMacro = lambda _bb, _center, _rad: None
MACRO_START \
{ \
(_bb).inf = (_bb).sup = *(_center); \
(_bb).inf.x -= (_rad); \
(_bb).inf.y -= (_rad); \
(_bb).inf.z -= (_rad); \
(_bb).sup.x += (_rad); \
(_bb).sup.y += (_rad); \
(_bb).sup.z += (_rad); \
\
MACRO_STOP

IntervalDistMacro = lambda _v, _a, _b: None
(((_v)<(_a)) ? ((_a)-(_v)) : (((_v)>(_b)) ? ((_v)-(_b)) : 0))

SphereBBoxTestMacro = lambda _result, _sph, _bb, _distSq: None
MACRO_START \
{ \
dist: "RwReal" = None
\
\
dist = IntervalDistMacro((_sph).center.x, (_bb).inf.x, (_bb).sup.x); \
*(_distSq) = dist*dist; \
dist = IntervalDistMacro((_sph).center.y, (_bb).inf.y, (_bb).sup.y); \
*(_distSq) += dist*dist; \
dist = IntervalDistMacro((_sph).center.z, (_bb).inf.z, (_bb).sup.z); \
*(_distSq) += dist*dist; \
\
(_result) = (*(_distSq) <= ((_sph).radius * (_sph).radius)); \
\
MACRO_STOP

LineSphereTestMacro = (_result, _lineStart, _lineDelta,
_lengthSq, _sphere, _centDist, _offsetSq) \
MACRO_START \
{ \
# Distances scaled by length to keep maths simple
\
RwV3d vcenter, temp
\
perpSq: "RwReal" = None
\
\
# Projection onto line of vector to sphere center
\
RwV3dSubMacro(vcenter, &(_sphere).center, _lineStart); \
*(_centDist) = RwV3dDotProduct(vcenter, _lineDelta); \
\
# Square of shortest distance from center to line.                 \
# NO pythagoras here otherwise we can lose precision.
\
RwV3dScale(temp, vcenter, _lengthSq); \
RwV3dIncrementScaled(temp, _lineDelta, -*(_centDist)); \
perpSq = RwV3dDotProduct(temp, vcenter); \
\
# Squared offset from centDist to sphere surface
\
*(_offsetSq) = \
(_sphere).radius * (_sphere).radius * (_lengthSq) - perpSq; \
\
# Does line trajectory hit the sphere?
\
if *(_offsetSq) >= 0:
    \
{ \
if *(_centDist) < 0:
    \
{ \
# Center before line start
\
(_result) = ((*(_centDist) * *(_centDist)) <= *(_offsetSq));\
\
elif *(_centDist) > (_lengthSq):
    \
{ \
# Center after line end
\
diff = *(_centDist) - (_lengthSq); \
(_result) = ((diff * diff) <= *(_offsetSq)); \
\
else:
    \
{ \
(_result) = True; \
\
\
else:
    \
{ \
(_result) = False; \
\
\
MACRO_STOP

#////////////////////////////////////////////////////////////////////////
#
#	Inner implementation
#
#////////////////////////////////////////////////////////////////////////


void: "static" = None
def NtlWorldForAllAtomicsIntsecSphere(world, sphere, is, callBBox, bboxdata, callBack, atomicdata):
    bbox: "RwBBox" = None
    sphereAtomic: "RpAtomic" = None
    ref: "RwUInt32" = None
    sectIt: "RpSectorBBoxIt" = None
    sector: "RpWorldSector" = None
    atomicIt: "WorldSectorAtomicIt" = None
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("NtlWorldForAllAtomicsIntsecSphere"))

    # Sphere info
    SphereBBoxMacro(bbox, sphere.center, sphere.radius)
    sphereAtomic = (is.type == rpINTERSECTATOMIC) ?
    is.t.object : None

    # Increment global collision reference
    ref = ++(_rpCollisionGlobalRefMacro())

    # Iterator over sectors
    _rpSectorBBoxItInitMacro(sectIt, world, bbox)
    while not RpSectorBBoxItFinished(sectIt):
        distSq: "RwReal" = None
        result: "RwBool" = None
        sectorBB: "RwBBox" = None

        _rpSectorBBoxItFindNextWorldSectorMacro(sectIt, sector)

        # Eliminate sectors not intersecting sphere
        sectorBB = RpWorldSectorGetBBox(sector)
        SphereBBoxTestMacro(result, sphere, sectorBB, distSq)
        if not result:
            continue

        # Iterate over atomics
        WorldSectorAtomicItInitMacro(atomicIt, sector)
        while not WorldSectorAtomicItFinishedMacro(atomicIt):
            WorldSectorAtomicItGetNextMacro(atomicIt, atomic)

            # Check that we're not colliding atomic with itself, that
            # we haven't already tested it via another sector and
            # that it is actually flagged for collision tests.
            if atomic and (atomic != sphereAtomic) and (_rpCollisionAtomicRefMacro(atomic) != ref) and (RpAtomicGetFlags(atomic) & rpATOMICCOLLISIONTEST):
                atomSphere: "RwSphere" = None
                sep: "RwV3d" = None
                sumRadSq: "RwReal" = None

                # Mark it
                _rpCollisionAtomicRefMacro(atomic) = ref

                # Test for intersection
                atomSphere = callBBox(atomic, bboxdata)
                RwV3dSub(sep, sphere.center, atomSphere.center)
                distSq = RwV3dDotProduct(sep, sep)
                sumRadSq = sphere.radius + atomSphere.radius
                sumRadSq = sumRadSq * sumRadSq

                if distSq <= sumRadSq:
                    # Normalize distance
                    dist = distSq / sumRadSq
                    rwSqrt(dist, dist)

                    if not callBack(is, sector, atomic, dist, atomicdata):
                        # Early out
                        RWRETURNVOID()

    RWRETURNVOID()


void: "static" = None
def NtlWorldForAllAtomicsIntsecLine(world, is, callBBox, bboxdata, callBack, atomicdata):
    line: "RwLine" = None
    delta: "RwV3d" = None
    lengthSq: "RwReal" = None
    ref: "RwUInt32" = None
    sectIt: "RpSectorLineIt" = None
    sector: "RpWorldSector" = None
    atomicIt: "WorldSectorAtomicIt" = None
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("NtlWorldForAllAtomicsIntsecLine"))

    # Line params
    line = is.t.line
    RwV3dSub(delta, line.end, line.start)
    lengthSq = RwV3dDotProduct(delta, delta)

    # Increment the global collision reference
    ref = ++(_rpCollisionGlobalRefMacro())

    # Iterate over sectors
    _rpSectorLineItInitMacro(sectIt, world, line, None)
    while not RpSectorLineItFinished(sectIt):
        _rpSectorLineItFindNextWorldSectorMacro(sectIt, sector)

        # Iterate over atomics
        WorldSectorAtomicItInitMacro(atomicIt, sector)
        while not WorldSectorAtomicItFinishedMacro(atomicIt):
            WorldSectorAtomicItGetNextMacro(atomicIt, atomic)

            # Check that atomic hasn't already been tested via another
            # sector and that it is flagged for collision tests.
            if atomic and (_rpCollisionAtomicRefMacro(atomic) != ref) and (RpAtomicGetFlags(atomic) & rpATOMICCOLLISIONTEST):
                sphere: "RwSphere" = None
                RwReal dist, offsetSq
                result: "RwBool" = None

                # Mark it
                _rpCollisionAtomicRefMacro(atomic) = ref

                # Test for intersection
                sphere = callBBox(atomic, bboxdata)
                LineSphereTestMacro(result, line.start, delta, lengthSq, sphere, dist, offsetSq)

                if result:
                    # Return parametric distance
                    dist /= lengthSq
                    if not callBack(is, sector, atomic, dist, atomicdata):
                        # Early out
                        RWRETURNVOID()

    RWRETURNVOID()


void: "static" = None
def NtlWorldForAllAtomicsIntsecBBox(world, is, callBBox, bboxdata, callBack, atomicdata):
    bbox: "RwBBox" = None
    ref: "RwUInt32" = None
    sectIt: "RpSectorBBoxIt" = None
    sector: "RpWorldSector" = None
    atomicIt: "WorldSectorAtomicIt" = None
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("NtlWorldForAllAtomicsIntsecBBox"))

    # Increment global collision reference
    ref = ++(_rpCollisionGlobalRefMacro())

    # Iterate over sectors
    bbox = is.t.box
    _rpSectorBBoxItInitMacro(sectIt, world, bbox)
    while not RpSectorBBoxItFinished(sectIt):
        _rpSectorBBoxItFindNextWorldSectorMacro(sectIt, sector)

        # Iterate over atomics
        WorldSectorAtomicItInitMacro(atomicIt, sector)
        while not WorldSectorAtomicItFinishedMacro(atomicIt):
            WorldSectorAtomicItGetNextMacro(atomicIt, atomic)

            # Check that atomic hasn't already been tested via another
            # sector and that it is flagged for collision tests.
            if atomic and (_rpCollisionAtomicRefMacro(atomic) != ref) and (RpAtomicGetFlags(atomic) & rpATOMICCOLLISIONTEST):
                sphere: "RwSphere" = None
                distSq: "RwReal" = None
                result: "RwBool" = None

                # Mark it
                _rpCollisionAtomicRefMacro(atomic) = ref

                # Test for intersection
                sphere = callBBox(atomic, bboxdata)
                SphereBBoxTestMacro(result, sphere, bbox, distSq)
                if result:
                    if not callBack(is, sector, atomic, 0.0, atomicdata):
                        # Early out
                        RWRETURNVOID()

    RWRETURNVOID()


#////////////////////////////////////////////////////////////////////////
#
#	NtlWorldForAllAtomicIntersections_CustomBBox
#
#////////////////////////////////////////////////////////////////////////


def NtlWorldForAllAtomicIntersections_CustomBBox(world, intersection, callBBox, bboxdata, callBack, atomicdata) -> "RpWorld":
    RWAPIFUNCTION(RWSTRING("NtlWorldForAllAtomicIntersections_CustomBBox"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(world)
    RWASSERT(intersection)
    RWASSERT(callBBox)
    RWASSERT(callBack)

    # Temporary fix: we resynch all dirty frames in case users do simulation
    # updates inside a camera update. Ideally (eventually), we will move
    # towards a system where the users do simulation updates whenever they
    # like and frame resynching is entirely their responsibility.
    _rwFrameSyncDirty()

    match intersection.type:
        case (rpINTERSECTPOINT):
            sphere: "RwSphere" = None

            sphere.center = intersection.t.point
            sphere.radius = 0

            NtlWorldForAllAtomicsIntsecSphere( world, sphere, intersection, callBBox, bboxdata, callBack, atomicdata)
            RWRETURN(world)

        case (rpINTERSECTLINE):
            RWASSERT(LineStartNotEqualToEnd(intersection.t.line))
            NtlWorldForAllAtomicsIntsecLine( world, intersection, callBBox, bboxdata, callBack, atomicdata)
            RWRETURN(world)

        case (rpINTERSECTSPHERE):
            NtlWorldForAllAtomicsIntsecSphere( world, intersection.t.sphere, intersection, callBBox, bboxdata, callBack, atomicdata)
            RWRETURN(world)

        case (rpINTERSECTBOX):
            NtlWorldForAllAtomicsIntsecBBox( world, intersection, callBBox, bboxdata, callBack, atomicdata)
            RWRETURN(world)

        case (rpINTERSECTATOMIC):
            atomic = intersection.t.object
            sphere: "RwSphere" = None

            RWASSERT(atomic)
            RWASSERTISTYPE(atomic, rpATOMIC)
            sphere = *callBBox(atomic, bboxdata)

            NtlWorldForAllAtomicsIntsecSphere( world, sphere, intersection, callBBox, bboxdata, callBack, atomicdata)
            RWRETURN(world)

        case _:
            RWASSERT(0)
            RWMESSAGE(("Unsupported or invalid intersection type."))
            RWRETURN(world)
