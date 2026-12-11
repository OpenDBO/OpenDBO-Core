# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcollis/collquery.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpcollis/collquery.c` (2121 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    collquery.c
# Purpose: World/Geometry/Atomic collision queries

#
# Include files

from rwcore import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rtintsec import *  # noqa: F403 (it is fine)

from ctdata import *  # noqa: F403 (it is fine)
from ctquery import *  # noqa: F403 (it is fine)
from colldata import *  # noqa: F403 (it is fine)
from collquery import *  # noqa: F403 (it is fine)


#
# Constants

# Half edge for cube completely inside unit radius sphere
CUBEINSPHEREFACTOR = 0.57


#
# Macros

# #ifdef RWDEBUG  (preprocessor? i barely know her)

MESSAGE_ONCE = lambda args: None
MACRO_START \
{ \
first = True
\
\
if first:
    \
{ \
RWMESSAGE(args); \
first = False
\
\
\
MACRO_STOP

# #else /* RWDEBUG */

MESSAGE_ONCE = lambda args: None

# #endif /* RWDEBUG */


# Line delta (and lengthSq) cannot be zero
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
RwV3dSub(vcenter, &(_sphere).center, _lineStart); \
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

#
# Test intersection of sphere and bbox by comparing shortest distance
# from sphere center to bbox boundary with the radius of the sphere.
# Also return square of the shortest distance.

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

TriangleNormalMacro = lambda _normal, _v0, _v1, _v2: None
MACRO_START \
{ \
RwV3d vTmp, vTmp2
\
recipLength: "RwReal" = None
\
lengthSq: "RwReal" = None
\
\
RwV3dSubMacro(vTmp, (_v1), (_v0)); \
RwV3dSubMacro(vTmp2, (_v2), (_v0)); \
RwV3dCrossProductMacro((_normal), vTmp, vTmp2); \
lengthSq = RwV3dDotProduct((_normal), (_normal)); \
rwInvSqrtMacro(recipLength, lengthSq); \
RwV3dScaleMacro((_normal), (_normal), recipLength); \
\
MACRO_STOP

CollisionTriangleInitMacro = lambda _ct, _ind, _v0, _v1, _v2: None
MACRO_START \
{ \
(_ct).point = *(_v0); \
(_ct).index = (_ind); \
(_ct).vertices[0] = (_v0); \
(_ct).vertices[1] = (_v1); \
(_ct).vertices[2] = (_v2); \
TriangleNormalMacro(&(_ct).normal, _v0, _v1, _v2); \
\
MACRO_STOP

LineStartNotEqualToEnd = lambda _line: None
( ((_line).start.x != (_line).end.x) \ or ((_line).start.y != (_line).end.y) \ or ((_line).start.z != (_line).end.z))

#
#
# Interpolation macros for morphed atomics
#
# The _v0, _v1, _v2 should be local pointers that will point to the
# interpolated vertices.
#

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    tri = [None] * 3  # was RwV3d[3]
    /* Interpolation buffer */
    vertsA: "RwV3d" = None
    vertsB: "RwV3d" = None
    fac: "RwReal" = None


V3dLerp = lambda _v, _va, _vb, _blend: None
MACRO_START \
{ \
RwV3dSub(_v, _vb, _va); \
RwV3dScale(_v, _v, _blend); \
RwV3dAdd(_v, _v, _va); \
\
MACRO_STOP


TriLerpInitMacro = lambda _lerp, _geom, _interp, _v0, _v1, _v2: None
MACRO_START \
{ \
RWASSERT((_interp).startMorphTarget < (_geom).numMorphTargets); \
RWASSERT((_interp).endMorphTarget < (_geom).numMorphTargets); \
\
(_lerp).vertsA = \
(_geom).morphTarget[(_interp).startMorphTarget].verts; \
(_lerp).vertsB = \
(_geom).morphTarget[(_interp).endMorphTarget].verts; \
(_lerp).fac = (_interp).recipTime * (_interp).position; \
\
{ \
# Init pointers to interp buffer
\
(_v0) = &(_lerp).tri[0]; \
(_v1) = &(_lerp).tri[1]; \
(_v2) = &(_lerp).tri[2]; \
\
\
MACRO_STOP


TriLerpUpdateMacro = lambda _lerp, _triangle, _v0, _v1, _v2: None
MACRO_START \
{ \
if (_lerp).vertsA == (_lerp).vertsB:
    \
{ \
(_v0) = (_lerp).vertsA + (_triangle).vertIndex[0]; \
(_v1) = (_lerp).vertsA + (_triangle).vertIndex[1]; \
(_v2) = (_lerp).vertsA + (_triangle).vertIndex[2]; \
\
else:
    \
{ \
RwV3d *va, *vb
\
\
va = (_lerp).vertsA + (_triangle).vertIndex[0]; \
vb = (_lerp).vertsB + (_triangle).vertIndex[0]; \
V3dLerp(&(_lerp).tri[0], va, vb, (_lerp).fac); \
\
va = (_lerp).vertsA + (_triangle).vertIndex[1]; \
vb = (_lerp).vertsB + (_triangle).vertIndex[1]; \
V3dLerp(&(_lerp).tri[1], va, vb, (_lerp).fac); \
\
va = (_lerp).vertsA + (_triangle).vertIndex[2]; \
vb = (_lerp).vertsB + (_triangle).vertIndex[2]; \
V3dLerp(&(_lerp).tri[2], va, vb, (_lerp).fac); \
\
\
MACRO_STOP


#
#
# Iteration over atomics in world sector

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    cur: "RwLLLink" = None
    end: "RwLLLink" = None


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



#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# WorldForAllSectors....
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


void: "static" = None
def WorldForAllSectorsIntsecLine(world, intersection, callBack, data):
    it: "RpSectorLineIt" = None
    sector: "RpWorldSector" = None

    RWFUNCTION(RWSTRING("WorldForAllSectorsIntsecLine"))

    # Iterate over sectors
    _rpSectorLineItInitMacro(it, world, intersection.t.line, None)
    while not RpSectorLineItFinished(it):
        _rpSectorLineItFindNextWorldSectorMacro(it, sector)
        if not callBack(intersection, sector, data):
            # Early out
            RWRETURNVOID()

    RWRETURNVOID()

#

void: "static" = None
def WorldForAllSectorsIntsecBBox(world, bbox, intersection, callBack, data):
    it: "RpSectorBBoxIt" = None
    sector: "RpWorldSector" = None

    RWFUNCTION(RWSTRING("WorldForAllSectorsIntsecBBox"))

    # Iterate over sectors
    _rpSectorBBoxItInitMacro(it, world, bbox)
    while not RpSectorBBoxItFinished(it):
        _rpSectorBBoxItFindNextWorldSectorMacro(it, sector)
        if not callBack(intersection, sector, data):
            # Early out
            RWRETURNVOID()

    RWRETURNVOID()

#

void: "static" = None
def WorldForAllSectorsIntsecSphere(world, sphere, intersection, callBack, data):
    bbox: "RwBBox" = None
    it: "RpSectorBBoxIt" = None

    RWFUNCTION(RWSTRING("WorldForAllSectorsIntsecSphere"))

    # Get sphere, and enclosing bbox
    SphereBBoxMacro(bbox, sphere.center, sphere.radius)

    # Iterate over sectors
    _rpSectorBBoxItInitMacro(it, world, bbox)
    while not RpSectorBBoxItFinished(it):
        sector: "RpWorldSector" = None
        distSq: "RwReal" = None
        result: "RwBool" = None

        _rpSectorBBoxItFindNextWorldSectorMacro(it, sector)

        # Check the sphere intersects the sector
        SphereBBoxTestMacro(result, sphere, sector.boundingBox, distSq)
        if result:
            if not callBack(intersection, sector, data):
                # Early out
                RWRETURNVOID()

    RWRETURNVOID()



#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# WorldForAllAtomics....
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


void: "static" = None
def WorldForAllAtomicsIntsecLine(world, is, callBack, data):
    line: "RwLine" = None
    delta: "RwV3d" = None
    lengthSq: "RwReal" = None
    ref: "RwUInt32" = None
    sectIt: "RpSectorLineIt" = None
    sector: "RpWorldSector" = None
    atomicIt: "WorldSectorAtomicIt" = None
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("WorldForAllAtomicsIntsecLine"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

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
                sphere = RpAtomicGetWorldBoundingSphere(atomic)
                LineSphereTestMacro(result, line.start, delta, lengthSq, sphere, dist, offsetSq)

                if result:
                    # Return parametric distance
                    dist /= lengthSq
                    if not callBack(is, sector, atomic, dist, data):
                        # Early out
                        RWRETURNVOID()

    RWRETURNVOID()

#

void: "static" = None
def WorldForAllAtomicsIntsecBBox(world, is, callBack, data):
    bbox: "RwBBox" = None
    ref: "RwUInt32" = None
    sectIt: "RpSectorBBoxIt" = None
    sector: "RpWorldSector" = None
    atomicIt: "WorldSectorAtomicIt" = None
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("WorldForAllAtomicsIntsecBBox"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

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
                sphere = RpAtomicGetWorldBoundingSphere(atomic)
                SphereBBoxTestMacro(result, sphere, bbox, distSq)
                if result:
                    if not callBack(is, sector, atomic, 0.0, data):
                        # Early out
                        RWRETURNVOID()

    RWRETURNVOID()


#

void: "static" = None
def WorldForAllAtomicsIntsecSphere(world, sphere, is, callBack, data):
    bbox: "RwBBox" = None
    sphereAtomic: "RpAtomic" = None
    ref: "RwUInt32" = None
    sectIt: "RpSectorBBoxIt" = None
    sector: "RpWorldSector" = None
    atomicIt: "WorldSectorAtomicIt" = None
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("WorldForAllAtomicsIntsecSphere"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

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
                atomSphere = RpAtomicGetWorldBoundingSphere(atomic)
                RwV3dSub(sep, sphere.center, atomSphere.center)
                distSq = RwV3dDotProduct(sep, sep)
                sumRadSq = sphere.radius + atomSphere.radius
                sumRadSq = sumRadSq * sumRadSq

                if distSq <= sumRadSq:
                    # Normalize distance
                    dist = distSq / sumRadSq
                    rwSqrt(dist, dist)

                    if not callBack(is, sector, atomic, dist, data):
                        # Early out
                        RWRETURNVOID()

    RWRETURNVOID()


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# WorldForAllTriangles....
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


void: "static" = None
def WorldForAllTriIntsecLine(world, is, callBack, data):
    sectIt: "RpSectorLineIt" = None

    RWFUNCTION(RWSTRING("WorldForAllTriIntsecLine"))

    # Iterator over the RpSectors
    _rpSectorLineItInitMacro(sectIt, world, is.t.line, None)
    while not RpSectorLineItFinished(sectIt):
        worldSector: "RpWorldSector" = None
        collTree: "RpCollTree" = None
        triangles: "RpTriangle" = None
        verts: "RwV3d" = None
        collIt: "RpCollSectorLineIt" = None

        # Get world sector data
        _rpSectorLineItFindNextWorldSectorMacro(sectIt, worldSector)
        collTree = RpCollisionWorldSectorGetCollTree(worldSector)
        if not collTree:
            continue

        RWASSERT(worldSector.triangles)
        RWASSERT(worldSector.vertices)
        triangles = worldSector.triangles
        verts = worldSector.vertices

        # Iterate over the RpCollSectors
        _rpCollSectorLineItInitFromSectorItMacro(collIt, collTree, sectIt)
        while not RpCollSectorLineItFinished(collIt):
            RwUInt16 i, start, count

            # Get next slice of polygons
            _rpCollSectorLineItFindNextEntriesMacro(collIt, start, count)
            for i in range(start, (start + count)):
                index = collTree.map ? collTree.map[i] : i
                tri = triangles + index
                v0 = verts + tri.vertIndex[0]
                v1 = verts + tri.vertIndex[1]
                v2 = verts + tri.vertIndex[2]
                dist: "RwReal" = None
                result: "RwBool" = None
                collTri: "RpCollisionTriangle" = None

                RtIntersectionLineTriangleMacro( result, sectIt.start, sectIt.delta, v0, v1, v2, dist)

                if result:
                    CollisionTriangleInitMacro(collTri, index, v0, v1, v2)
                    if not callBack(is, worldSector, collTri, dist, data):
                        # Early out
                        RWRETURNVOID()

    RWRETURNVOID()

#

void: "static" = None
def WorldForAllTriIntsecBBox(world, is, callBack, data):
    bbox = &is.t.box
    sectIt: "RpSectorBBoxIt" = None

    RWFUNCTION(RWSTRING("WorldForAllTriIntsecBBox"))

    # Iterator over the RpSectors
    _rpSectorBBoxItInitMacro(sectIt, world, bbox)
    while not RpSectorBBoxItFinished(sectIt):
        worldSector: "RpWorldSector" = None
        collTree: "RpCollTree" = None
        triangles: "RpTriangle" = None
        verts: "RwV3d" = None
        collIt: "RpCollSectorBBoxIt" = None

        # Get world sector data
        _rpSectorBBoxItFindNextWorldSectorMacro(sectIt, worldSector)
        collTree = RpCollisionWorldSectorGetCollTree(worldSector)
        if not collTree:
            continue

        RWASSERT(worldSector.triangles)
        RWASSERT(worldSector.vertices)
        triangles = worldSector.triangles
        verts = worldSector.vertices

        # Iterate over the RpCollSectors
        _rpCollSectorBBoxItInitMacro(collIt, collTree, bbox, bbox)
        while not RpCollSectorBBoxItFinished(collIt):
            RwUInt16 i, start, count
            clip: "RwUInt32" = None

            # Get next slice of polygons
            _rpCollSectorBBoxItFindNextEntriesMacro( collIt, start, count, clip)
            for i in range(start, (start + count)):
                index = collTree.map ? collTree.map[i] : i
                tri = triangles + index
                v0 = verts + tri.vertIndex[0]
                v1 = verts + tri.vertIndex[1]
                v2 = verts + tri.vertIndex[2]
                collTri: "RpCollisionTriangle" = None

                # Test individual triangle only if bbox clips them
                if not clip or RtIntersectionBBoxTriangle(bbox, v0, v1, v2):
                    # Note: distance not defined
                    CollisionTriangleInitMacro(collTri, index, v0, v1, v2)
                    if not callBack(is, worldSector, collTri, 0.0, data):
                        # Early out
                        RWRETURNVOID()

    RWRETURNVOID()


#


void: "static" = None
def WorldForAllTriIntsecSphere(world, sphere, is, callBack, data):
    RwReal recipRadius, radSq, innerSize
    RwBBox bbox, innerBBox
    sectIt: "RpSectorBBoxIt" = None

    RWFUNCTION(RWSTRING("WorldForAllTriIntsecSphere"))

    # Get sphere, and inner/outer bboxes. The inner bbox used for clip test
    # must fit entirely inside sphere
    radSq = sphere.radius * sphere.radius
    recipRadius = 1 / sphere.radius
    innerSize = CUBEINSPHEREFACTOR * sphere.radius
    SphereBBoxMacro(bbox, sphere.center, sphere.radius)
    SphereBBoxMacro(innerBBox, sphere.center, innerSize)

    # Iterator over the RpSectors
    _rpSectorBBoxItInitMacro(sectIt, world, bbox)
    while not RpSectorBBoxItFinished(sectIt):
        worldSector: "RpWorldSector" = None
        distSq: "RwReal" = None
        collTree: "RpCollTree" = None
        triangles: "RpTriangle" = None
        verts: "RwV3d" = None
        collIt: "RpCollSectorBBoxIt" = None
        result: "RwBool" = None

        # Get world sector
        _rpSectorBBoxItFindNextWorldSectorMacro(sectIt, worldSector)
        collTree = RpCollisionWorldSectorGetCollTree(worldSector)
        if not collTree:
            continue

        # Skip sectors not touching sphere
        SphereBBoxTestMacro(result, sphere, collTree.bbox, distSq)
        if not result:
            continue

        # Get sector data
        RWASSERT(worldSector.triangles)
        RWASSERT(worldSector.vertices)
        triangles = worldSector.triangles
        verts = worldSector.vertices

        # Iterate over the RpCollSectors
        _rpCollSectorBBoxItInitMacro(collIt, collTree, bbox, innerBBox)
        while not RpCollSectorBBoxItFinished(collIt):
            RwUInt16 i, start, count
            clip: "RwUInt32" = None

            # Get next slice of polygons
            _rpCollSectorBBoxItFindNextEntriesMacro( collIt, start, count, clip)
            for i in range(start, (start + count)):
                iPoly = collTree.map ? collTree.map[i] : i
                tri = triangles + iPoly
                v0 = verts + tri.vertIndex[0]
                v1 = verts + tri.vertIndex[1]
                v2 = verts + tri.vertIndex[2]
                dist: "RwReal" = None
                collTri: "RpCollisionTriangle" = None

                if not clip:
                    # Triangle is entirely inside inner bbox
                    offset: "RwV3d" = None

                    TriangleNormalMacro(collTri.normal, v0, v1, v2)
                    RwV3dSub(offset, sphere.center, v0)
                    dist = RwV3dDotProduct(offset, collTri.normal)
                elif not RtIntersectionSphereTriangle( sphere, v0, v1, v2, collTri.normal, dist):
                    continue

                # Normalize distance
                dist *= recipRadius

                collTri.point = (*v0)
                collTri.index = iPoly
                collTri.vertices[0] = v0
                collTri.vertices[1] = v1
                collTri.vertices[2] = v2

                if not callBack(is, worldSector, collTri, dist, data):
                    # Early out
                    RWRETURNVOID()

    RWRETURNVOID()


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Geometry without collision trees (slow...)
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


void: "static" = None
def SimpleGeomForAllTriIntsecLine(geometry, line, is, callBack, data):
    delta: "RwV3d" = None
    verts: "RwV3d" = None
    tri: "RpTriangle" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("SimpleGeomForAllTriIntsecLine"))
    RWASSERT(geometry.triangles or geometry.numTriangles == 0)

    # Line param
    RwV3dSub(delta, line.end, line.start)

    # Iterate over all triangles
    verts = geometry.morphTarget.verts
    while True:  # was: for(i=0, tri=geometry->triangles; i < geometry->numTriangles; ++i, ++tri)  TODO(snake): figure out what this loop does
        v0 = verts + tri.vertIndex[0]
        v1 = verts + tri.vertIndex[1]
        v2 = verts + tri.vertIndex[2]
        result: "RwBool" = None
        dist: "RwReal" = None
        collTri: "RpCollisionTriangle" = None

        RtIntersectionLineTriangleMacro( result, line.start, delta, v0, v1, v2, dist)

        if result:
            CollisionTriangleInitMacro(collTri, i, v0, v1, v2)
            if not callBack(is, collTri, dist, data):
                # Early out
                RWRETURNVOID()

    RWRETURNVOID()


#

void: "static" = None
def SimpleGeomForAllTriIntsecBBox(geometry, is, callBack, data):
    bbox: "RwBBox" = None
    verts: "RwV3d" = None
    tri: "RpTriangle" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("SimpleGeomForAllTriIntsecBBox"))
    RWASSERT(geometry.triangles or geometry.numTriangles == 0)

    # BBox
    bbox = is.t.box

    # Iterate over all triangles
    verts = geometry.morphTarget.verts
    while True:  # was: for(i=0, tri=geometry->triangles; i < geometry->numTriangles; ++i, ++tri)  TODO(snake): figure out what this loop does
        v0 = verts + tri.vertIndex[0]
        v1 = verts + tri.vertIndex[1]
        v2 = verts + tri.vertIndex[2]

        # Test for intersection
        if RtIntersectionBBoxTriangle(bbox, v0, v1, v2):
            collTri: "RpCollisionTriangle" = None

            # Note: distance not defined
            CollisionTriangleInitMacro(collTri, i, v0, v1, v2)
            if not callBack(is, collTri, 0.0, data):
                # Early out
                RWRETURNVOID()

    RWRETURNVOID()

#

void: "static" = None
def SimpleGeomForAllTriIntsecSphere(geometry, sphere, is, callBack, data):
    recipRadius: "RwReal" = None
    verts: "RwV3d" = None
    tri: "RpTriangle" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("SimpleGeomForAllTriIntsecSphere"))
    RWASSERT(geometry.triangles or geometry.numTriangles == 0)

    # Sphere params
    recipRadius = 1/sphere.radius

    # Iterate over all triangles
    verts = geometry.morphTarget.verts
    while True:  # was: for(i=0, tri=geometry->triangles; i < geometry->numTriangles; ++i, ++tri)  TODO(snake): figure out what this loop does
        v0 = verts + tri.vertIndex[0]
        v1 = verts + tri.vertIndex[1]
        v2 = verts + tri.vertIndex[2]
        collTri: "RpCollisionTriangle" = None
        dist: "RwReal" = None

        if RtIntersectionSphereTriangle( sphere, v0, v1, v2, collTri.normal, dist):
            # Normalize distance
            dist *= recipRadius

            collTri.point = (*v0)
            collTri.index = i
            collTri.vertices[0] = v0
            collTri.vertices[1] = v1
            collTri.vertices[2] = v2

            if not callBack(is, collTri, dist, data):
                # Early out
                RWRETURNVOID()

    RWRETURNVOID()


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Geometry Collisions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


void: "static" = None
def GeometryForAllTriIntsecLine(geometry, line, is, callBack, data):
    tree: "RpCollTree" = None

    RWFUNCTION(RWSTRING("GeometryForAllTriIntsecLine"))
    RWASSERT(geometry.triangles or geometry.numTriangles == 0)

    tree = RpCollisionGeometryGetCollTree(geometry)
    if tree:
        delta: "RwV3d" = None
        verts: "RwV3d" = None
        tris: "RpTriangle" = None
        it: "RpCollSectorLineIt" = None

        # Line param
        RwV3dSub(delta, line.end, line.start)

        # Geometry data
        verts = geometry.morphTarget.verts
        tris = geometry.triangles

        # Iterate over collision sectors
        _rpCollSectorLineItInitMacro(it, tree, line, None)
        while not RpCollSectorLineItFinished(it):
            RwUInt16 i, start, count

            # Get next slice of triangles
            _rpCollSectorLineItFindNextEntriesMacro(it, start, count)
            for i in range(start, (start + count)):
                index = tree.map ? tree.map[i] : i
                tri = tris + index
                v0 = verts + tri.vertIndex[0]
                v1 = verts + tri.vertIndex[1]
                v2 = verts + tri.vertIndex[2]
                result: "RwBool" = None
                dist: "RwReal" = None

                RtIntersectionLineTriangleMacro( result, line.start, delta, v0, v1, v2, dist)

                if result:
                    collTri: "RpCollisionTriangle" = None

                    CollisionTriangleInitMacro(collTri, index, v0, v1, v2)
                    if not callBack(is, collTri, dist, data):
                        # Early out
                        RWRETURNVOID()
    else:
        # No collision tree
        MESSAGE_ONCE((RWSTRING( "Geometry has no collision tree, so every triangle will be tested. ") RWSTRING("RpCollisionGeometryBuildData can be used to improve performance. ") RWSTRING("This message will not be repeated.")))

        SimpleGeomForAllTriIntsecLine(geometry, line, is, callBack, data)

    RWRETURNVOID()


#

void: "static" = None
def GeometryForAllTriIntsecBBox(geometry, is, callBack, data):
    tree: "RpCollTree" = None

    RWFUNCTION(RWSTRING("GeometryForAllTriIntsecBBox"))
    RWASSERT(geometry.triangles or geometry.numTriangles == 0)

    tree = RpCollisionGeometryGetCollTree(geometry)
    if tree:
        bbox: "RwBBox" = None
        verts: "RwV3d" = None
        tris: "RpTriangle" = None
        it: "RpCollSectorBBoxIt" = None

        # BBox
        bbox = is.t.box

        # Geometry data
        verts = geometry.morphTarget.verts
        tris = geometry.triangles

        # Iterate over collision sectors
        _rpCollSectorBBoxItInitMacro(it, tree, bbox, bbox)
        while not RpCollSectorBBoxItFinished(it):
            RwUInt16 i, start, count
            clip: "RwUInt32" = None

            # Get next slice of triangles
            _rpCollSectorBBoxItFindNextEntriesMacro( it, start, count, clip)
            for i in range(start, (start + count)):
                index = tree.map ? tree.map[i] : i
                tri = tris + index
                v0 = verts + tri.vertIndex[0]
                v1 = verts + tri.vertIndex[1]
                v2 = verts + tri.vertIndex[2]

                # Test individual triangle only if bbox clips them
                if not clip or RtIntersectionBBoxTriangle(bbox, v0, v1, v2):
                    collTri: "RpCollisionTriangle" = None

                    # Note: distance not defined
                    CollisionTriangleInitMacro(collTri, index, v0, v1, v2)
                    if not callBack(is, collTri, 0.0, data):
                        # Early out
                        RWRETURNVOID()
    else:
        # No collision tree
        MESSAGE_ONCE((RWSTRING( "Geometry has no collision tree, so every triangle will be tested. ") RWSTRING("RpCollisionGeometryBuildData can be used to improve performance. ") RWSTRING("This message will not be repeated.")))

        SimpleGeomForAllTriIntsecBBox(geometry, is, callBack, data)

    RWRETURNVOID()

#

void: "static" = None
def GeometryForAllTriIntsecSphere(geometry, sphere, is, callBack, data):
    tree: "RpCollTree" = None

    RWFUNCTION(RWSTRING("GeometryForAllTriIntsecSphere"))
    RWASSERT(geometry.triangles or geometry.numTriangles == 0)

    tree = RpCollisionGeometryGetCollTree(geometry)
    if tree:
        RwReal recipRadius, innerSize, distSq
        bbox: "RwBBox" = None
        innerBBox: "RwBBox" = None
        verts: "RwV3d" = None
        tris: "RpTriangle" = None
        it: "RpCollSectorBBoxIt" = None
        result: "RwBool" = None

        # Check for overlap with bbox bounding geometry
        SphereBBoxTestMacro(result, sphere, tree.bbox, distSq)
        if not result:
            RWRETURNVOID()

        # Sphere params
        recipRadius = 1/sphere.radius
        innerSize = CUBEINSPHEREFACTOR * sphere.radius
        SphereBBoxMacro(bbox, sphere.center, sphere.radius)
        SphereBBoxMacro(innerBBox, sphere.center, innerSize)

        # Geometry data
        verts = geometry.morphTarget.verts
        tris = geometry.triangles

        # Iterate over collision sectors
        _rpCollSectorBBoxItInitMacro(it, tree, bbox, innerBBox)
        while not RpCollSectorBBoxItFinished(it):
            RwUInt16 i, start, count
            clip: "RwUInt32" = None

            # Get next slice of triangles
            _rpCollSectorBBoxItFindNextEntriesMacro( it, start, count, clip)
            for i in range(start, (start + count)):
                index = tree.map ? tree.map[i] : i
                tri = tris + index
                v0 = verts + tri.vertIndex[0]
                v1 = verts + tri.vertIndex[1]
                v2 = verts + tri.vertIndex[2]
                dist: "RwReal" = None
                collTri: "RpCollisionTriangle" = None

                if not clip:
                    # Triangle is entirely inside inner bbox
                    offset: "RwV3d" = None

                    TriangleNormalMacro(collTri.normal, v0, v1, v2)
                    RwV3dSub(offset, sphere.center, v0)
                    dist = RwV3dDotProduct(offset, collTri.normal)
                elif not RtIntersectionSphereTriangle( sphere, v0, v1, v2, collTri.normal, dist):
                    continue

                # Normalize distance
                dist *= recipRadius

                collTri.point = (*v0)
                collTri.index = index
                collTri.vertices[0] = v0
                collTri.vertices[1] = v1
                collTri.vertices[2] = v2

                if not callBack(is, collTri, dist, data):
                    # Early out
                    RWRETURNVOID()
    else:
        # No collision tree
        MESSAGE_ONCE((RWSTRING( "Geometry has no collision tree, so every triangle will be tested. ") RWSTRING("RpCollisionGeometryBuildData can be used to improve performance. ") RWSTRING("This message will not be repeated.")))

        SimpleGeomForAllTriIntsecSphere(geometry, sphere, is, callBack, data)

    RWRETURNVOID()


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Morph geometry intersections (slow...)
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


void: "static" = None
def MorphGeomForAllTriIntsecLine(geom, interp, line, is, callBack, data):
    lerp: "TriLerp" = None
    delta: "RwV3d" = None
    i: "RwInt32" = None
    RwV3d *v0, *v1, *v2
    tri: "RpTriangle" = None

    RWFUNCTION(RWSTRING("MorphGeomForAllTriIntsecLine"))
    RWASSERT(geom)
    RWASSERT(interp)
    RWASSERT(geom.triangles or geom.numTriangles == 0)

    # Store line delta
    RwV3dSub(delta, line.end, line.start)

    # Initialize triangle interpolation
    TriLerpInitMacro(lerp, geom, interp, v0, v1, v2)

    # Iterate over all triangles
    while True:  # was: for(i=0, tri=geom->triangles; i < geom->numTriangles; ++i, ++tri)  TODO(snake): figure out what this loop does
        dist: "RwReal" = None
        result: "RwBool" = None
        collTri: "RpCollisionTriangle" = None

        # Interpolate next triangle
        TriLerpUpdateMacro(lerp, tri, v0, v1, v2)

        # Test for intersection
        RtIntersectionLineTriangleMacro( result, line.start, delta, v0, v1, v2, dist)

        if result:
            CollisionTriangleInitMacro(collTri, i, v0, v1, v2)
            if not callBack(is, collTri, dist, data):
                # Early out
                RWRETURNVOID()

    RWRETURNVOID()


#

void: "static" = None
def MorphGeomForAllTriIntsecSphere(geom, interp, sphere, is, callBack, data):
    recipRad: "RwReal" = None
    lerp: "TriLerp" = None
    RwV3d *v0, *v1, *v2
    i: "RwInt32" = None
    tri: "RpTriangle" = None

    RWFUNCTION(RWSTRING("MorphGeomForAllTriIntsecSphere"))
    RWASSERT(geom)
    RWASSERT(interp)
    RWASSERT(geom.triangles or geom.numTriangles == 0)

    # Cache reciprocal radius
    recipRad = 1.0 / sphere.radius

    # Initialize triangle interpolation
    TriLerpInitMacro(lerp, geom, interp, v0, v1, v2)

    # Iterate over all triangles
    while True:  # was: for(i=0, tri=geom->triangles; i < geom->numTriangles; ++i, ++tri)  TODO(snake): figure out what this loop does
        dist: "RwReal" = None
        collTri: "RpCollisionTriangle" = None

        # Interpolate next triangle
        TriLerpUpdateMacro(lerp, tri, v0, v1, v2)

        # Test for intersection
        if RtIntersectionSphereTriangle( sphere, v0, v1, v2, collTri.normal, dist):
            collTri.point = (*v0)
            collTri.index = i
            collTri.vertices[0] = v0
            collTri.vertices[1] = v1
            collTri.vertices[2] = v2

            # Normalize distance (0 - 1)
            dist *= recipRad
            if not callBack(is, collTri, dist, data):
                # Early out
                RWRETURNVOID()

    RWRETURNVOID()


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Atomic intersections
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


void: "static" = None
def AtomicForAllTriIntsecLine(atomic, is, callBack, data):
    line: "RwLine" = None
    geom: "RpGeometry" = None
    inverseLTM: "RwMatrix" = None
    localLine: "RwLine" = None

    RWFUNCTION(RWSTRING("AtomicForAllTriIntsecLine"))

    line = is.t.line
    geom = atomic.geometry
    RWASSERT(geom)

    # Transform the line into the frame of the atomic
    RwMatrixInvert(inverseLTM, RwFrameGetLTM(RpAtomicGetFrame(atomic)))
    RwV3dTransformPoints(localLine.start, line.start, 2, inverseLTM)

    # Now collide with geometry
    if geom.numMorphTargets > 1:
        MorphGeomForAllTriIntsecLine( geom, atomic.interpolator, localLine, is, callBack, data)
    else:
        GeometryForAllTriIntsecLine(geom, localLine, is, callBack, data)

    RWRETURNVOID()


#

void: "static" = None
def AtomicForAllTriIntsecSphere(atomic, sphere, is, callBack, data):
    geom: "RpGeometry" = None
    localSphere: "RwSphere" = None
    inverseLTM: "RwMatrix" = None
    RwReal scaleSq, scale

    RWFUNCTION(RWSTRING("AtomicForAllTriIntsecSphere"))

    # Get geometry
    geom = atomic.geometry
    RWASSERT(geom)

    # Get transform from world space to frame of atomic
    RwMatrixInvert(inverseLTM, RwFrameGetLTM(RpAtomicGetFrame(atomic)))

    # Transform the sphere position into object space
    RwV3dTransformPoints(localSphere.center, sphere.center, 1, inverseLTM)

    # Get sphere radius in object space - assume uniform scaling
    scaleSq = RwV3dDotProduct(inverseLTM.at, inverseLTM.at)
    rwSqrt(scale, scaleSq)
    localSphere.radius = scale * sphere.radius

    # Now collide with geometry
    if geom.numMorphTargets > 1:
        MorphGeomForAllTriIntsecSphere( geom, atomic.interpolator, localSphere, is, callBack, data)
    else:
        GeometryForAllTriIntsecSphere(geom, localSphere, is, callBack, data)

    RWRETURNVOID()


#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# API INTERFACE
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpcollis
# \ref RpWorldForAllWorldSectorIntersections returns, via a callback
# function, all world sectors in a world that intersect a given primitive.
# The callback may return NULL to terminate intersection testing.
#
# \param world         Pointer to the world.
# \param intersection  Pointer to an \ref RpIntersection value describing
# the intersection primitive. Supported types are:
# \li rpINTERSECTPOINT    Point intersections.
# \li rpINTERSECTLINE     Line intersections (the length
# should not be zero).
# \li rpINTERSECTSPHERE   Sphere intersections.
# \li rpINTERSECTBOX      Box intersections.
# \li rpINTERSECTATOMIC   Atomic intersections (based on
# the atomic's bounding sphere).
# \param callBack      Pointer to the \ref RpIntersectionCallBackWorldSector
# callback function.
# \param data          Pointer to the user supplied data to pass to the
# callback function.
#
# \return  Returns a pointer to the world (even if no intersections were
# found).
#
# The intersection volume of a world sector is equivalent to its bounding box
# (see \ref RpWorldSectorGetBBox).
#
# An alternative to this function is to use the lower-level RpSector
# iterator API (\ref RpSectorLineIt, \ref RpSectorBBoxIt) to find world
# sectors that intersect a line or bounding box.
#
# \see RpWorldForAllAtomicIntersections
# \see RpCollisionWorldForAllIntersections
# \see \ref rpcollisoverview
RpWorld *
def RpWorldForAllWorldSectorIntersections(world, intersection, callBack, data):
    RWAPIFUNCTION(RWSTRING("RpWorldForAllWorldSectorIntersections"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(world)
    RWASSERT(intersection)
    RWASSERT(callBack)

    match intersection.type:
        case rpINTERSECTPOINT:
            bbox: "RwBBox" = None

            bbox.inf = intersection.t.point
            bbox.sup = intersection.t.point

            WorldForAllSectorsIntsecBBox( world, bbox, intersection, callBack, data)
            RWRETURN(world)

        case rpINTERSECTLINE:
            RWASSERT(LineStartNotEqualToEnd(intersection.t.line))
            WorldForAllSectorsIntsecLine( world, intersection, callBack, data)
            RWRETURN(world)

        case rpINTERSECTSPHERE:
            WorldForAllSectorsIntsecSphere( world, intersection.t.sphere, intersection, callBack, data)
            RWRETURN(world)

        case rpINTERSECTBOX:
            WorldForAllSectorsIntsecBBox( world, intersection.t.box, intersection, callBack, data)
            RWRETURN(world)

        case rpINTERSECTATOMIC:
            atomic = intersection.t.object
            sphere: "RwSphere" = None

            RWASSERT(atomic)
            RWASSERTISTYPE(atomic, rpATOMIC)
            sphere = *RpAtomicGetWorldBoundingSphere(atomic)

            WorldForAllSectorsIntsecSphere( world, sphere, intersection, callBack, data)
            RWRETURN(world)

        case _:
            RWASSERT(0)
            RWMESSAGE(("Unsupported or invalid intersection type."))
            RWRETURN(world)


#
# \ingroup rpcollis
# \ref RpCollisionWorldForAllIntersections returns, via a callback function,
# all triangles in the static geometry of a world that intersect a given
# primitive. The call back function may return NULL to terminate
# intersection testing.
#
# \param world         Pointer to the world.
# \param intersection  Pointer to an \ref RpIntersection value describing
# the intersection primitive. Supported types are:
# \li rpINTERSECTLINE     Line intersections (the length
# should not be zero).
# \li rpINTERSECTSPHERE   Sphere intersections.
# \li rpINTERSECTBOX      Box intersections.
# \li rpINTERSECTATOMIC   Atomic intersections. Only
# the atomic뭩 world-space bounding sphere is tested
# against triangles in the world. A fine-grained
# intersection test between the atomic뭩
# triangles and the world is not performed.
# \param callBack      Pointer to the \ref RpIntersectionCallBackWorldTriangle
# callback function.
# \param data          Pointer to the user supplied data to pass to the
# callback function.
#
# \return  Returns a pointer to the world (even if no intersections were
# found).
#
# \note Collision data must exist for the world (see
# \ref RpCollisionWorldBuildData). The intersection test uses the world BSP
# structure and the additional collision data in each world sector to
# quickly isolate triangles that potentially intersect the primitive before
# individually testing them.
#
# For line queries, the triangles are returned in approximate order of
# distance along the line. It should not be assumed that the first triangle
# returned is the nearest.
#
# A more flexible way to construct intersection tests similar to this function
# is to use the iterator API to query the world's BSP tree, then each
# resulting world sector's collision tree before doing precise triangle tests.
# (see \ref RpSectorLineIt, \ref RpSectorBBoxIt,
# \ref RpCollisionWorldSectorGetCollTree, \ref RpCollSectorLineIt,
# \ref RpCollSectorBBoxIt, \ref rtintersectionoverview). In particular, the
# iterator API provides a method to efficiently determine the first
# intersection along a line.
#
# \see RpWorldForAllWorldSectorIntersections
# \see RpWorldForAllAtomicIntersections
# \see RpAtomicForAllIntersections
# \see RpCollisionGeometryForAllIntersections
# \see \ref rpcollisoverview
RpWorld *
def RpCollisionWorldForAllIntersections(world, intersection, callBack, data):
    RWAPIFUNCTION(RWSTRING("RpCollisionWorldForAllIntersections"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(world)
    RWASSERT(intersection)
    RWASSERT(callBack)

    match intersection.type:
        case rpINTERSECTLINE:
            RWASSERT(LineStartNotEqualToEnd(intersection.t.line))
            WorldForAllTriIntsecLine( world, intersection, callBack, data)
            RWRETURN(world)

        case rpINTERSECTSPHERE:
            WorldForAllTriIntsecSphere( world, intersection.t.sphere, intersection, callBack, data)
            RWRETURN(world)

        case rpINTERSECTBOX:
            WorldForAllTriIntsecBBox( world, intersection, callBack, data)
            RWRETURN(world)

        case (rpINTERSECTATOMIC):
            atomic = intersection.t.object
            sphere: "RwSphere" = None

            RWASSERT(atomic)
            RWASSERTISTYPE(atomic, rpATOMIC)
            sphere = *RpAtomicGetWorldBoundingSphere(atomic)

            WorldForAllTriIntsecSphere( world, sphere, intersection, callBack, data)
            RWRETURN(world)

        case _:
            RWASSERT(0)
            RWMESSAGE(("Unsupported or invalid intersection type."))
            RWRETURN(world)

#
# \ingroup rpcollis
# \ref RpWorldForAllAtomicIntersections returns, via a callback function,
# all collision atomics in a world whose bounding spheres intersect a given
# primitive. The callback may return NULL to terminate intersection tests.
#
# \param world         Pointer to the world containing the atomics.
# \param intersection  Pointer to an \ref RpIntersection value describing the
# intersection primitive. Supported types are:
# \li rpINTERSECTPOINT    Point intersections.
# \li rpINTERSECTLINE     Line intersections (the
# length should not be zero).
# \li rpINTERSECTSPHERE   Sphere intersections.
# \li rpINTERSECTATOMIC   Atomic intersections (based on
# the atomic's bounding sphere).
# \li rpINTERSECTBOX      Box intersections.
# \param callBack      Pointer to the \ref RpIntersectionCallBackAtomic
# callback function.
# \param data          Pointer to the user supplied data to pass to the
# callback function.
#
# \return  Returns a pointer to the world (even if no intersections were
# found).
#
# Note that tests are only made on collision atomics, that is, those which
# have their collision flag set (see \ref RpAtomicFlag).
#
# For a more precise intersection test with the triangles of an atomic's
# geometry, use \ref RpAtomicForAllIntersections or
# \ref RpCollisionGeometryForAllIntersections.
#
# \see RpWorldForAllWorldSectorIntersections
# \see RpCollisionWorldForAllIntersections
# \see RpWorldSectorForAllCollisionAtomics
# \see \ref rpcollisoverview
RpWorld *
def RpWorldForAllAtomicIntersections(world, intersection, callBack, data):
    RWAPIFUNCTION(RWSTRING("RpWorldForAllAtomicIntersections"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(world)
    RWASSERT(intersection)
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

            WorldForAllAtomicsIntsecSphere( world, sphere, intersection, callBack, data)
            RWRETURN(world)

        case (rpINTERSECTLINE):
            RWASSERT(LineStartNotEqualToEnd(intersection.t.line))
            WorldForAllAtomicsIntsecLine( world, intersection, callBack, data)
            RWRETURN(world)

        case (rpINTERSECTSPHERE):
            WorldForAllAtomicsIntsecSphere( world, intersection.t.sphere, intersection, callBack, data)
            RWRETURN(world)

        case (rpINTERSECTBOX):
            WorldForAllAtomicsIntsecBBox( world, intersection, callBack, data)
            RWRETURN(world)

        case (rpINTERSECTATOMIC):
            atomic = intersection.t.object
            sphere: "RwSphere" = None

            RWASSERT(atomic)
            RWASSERTISTYPE(atomic, rpATOMIC)
            sphere = *RpAtomicGetWorldBoundingSphere(atomic)

            WorldForAllAtomicsIntsecSphere( world, sphere, intersection, callBack, data)
            RWRETURN(world)

        case _:
            RWASSERT(0)
            RWMESSAGE(("Unsupported or invalid intersection type."))
            RWRETURN(world)


#
# \ingroup rpcollis
# \ref RpCollisionGeometryForAllIntersections returns, via a callback
# function, all triangles in a geometry that intersect a given primitive.
# The callback may return NULL to terminate intersection testing.
#
# \param geometry      Pointer to the geometry.
# \param intersection  Pointer to an \ref RpIntersection describing
# the intersection primitive, which must be specified
# in the <b>local coordinate system</b> of the geometry
# (this may require transformation from world
# coordinates using the inverse LTM of the parent
# atomic). Supported intersection types are:
# \li rpINTERSECTLINE      Line intersections
# (the length should not be zero).
# \li rpINTERSECTSPHERE    Sphere intersections.
# \li rpINTERSECTBOX       Box intersections.
# \li rpINTERSECTATOMIC    Atomic intersections (based
# on the atomic's bounding sphere).
# \param callBack      Pointer to the
# \ref RpIntersectionCallBackGeometryTriangle
# callback function.
# \param data          Pointer to the user supplied data to pass to the
# callback function.
#
# \return  Returns a pointer to the geometry (even if no intersections
# were found).
#
# This function is compatible with a geometry whether or not it has
# collision extension data, but performance will be significantly improved
# for complex models if the data is present. It can be generated using
# \ref RpCollisionGeometryBuildData (this may commonly be done when exporting
# the model).
#
# If the geometry has multiple morph targets, only the first is tested for
# intersections. To test for intersections with a morphed atomic, use
# \ref RpAtomicForAllIntersections.
#
# For line queries, the triangles are returned in approximate order of
# distance along the line. It should not be assumed that the first triangle
# returned is the nearest.
#
# A more flexible way to construct intersection tests similar to this function
# is to query a geometry's collision tree with the iterator API before
# doing precise triangle tests. (see \ref RpCollisionGeometryGetCollTree,
# \ref RpCollSectorLineIt, \ref RpCollSectorBBoxIt,
# \ref rtintersectionoverview). In particular, the iterator API provides a
# method to efficiently determine the first intersection along a line.
#
# \see RpAtomicForAllIntersections
# \see RpCollisionGeometryBuildData
# \see RpCollisionWorldForAllIntersections
# \see \ref rpcollisoverview
RpGeometry *
def RpCollisionGeometryForAllIntersections(geometry, intersection, callBack, data):
    RWAPIFUNCTION(RWSTRING("RpCollisionGeometryForAllIntersections"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(geometry)
    RWASSERT(intersection)
    RWASSERT(callBack)

    match intersection.type:
        case rpINTERSECTLINE:
            RWASSERT(LineStartNotEqualToEnd(intersection.t.line))
            GeometryForAllTriIntsecLine( geometry, intersection.t.line, intersection, callBack, data)
            RWRETURN(geometry)

        case rpINTERSECTSPHERE:
            GeometryForAllTriIntsecSphere(geometry, intersection.t.sphere, intersection, callBack, data)
            RWRETURN(geometry)

        case rpINTERSECTBOX:
            GeometryForAllTriIntsecBBox( geometry, intersection, callBack, data)
            RWRETURN(geometry)

        case rpINTERSECTATOMIC:
            atomic = intersection.t.object
            sphere: "RwSphere" = None

            RWASSERT(atomic)
            RWASSERTISTYPE(atomic, rpATOMIC)
            sphere = *RpAtomicGetWorldBoundingSphere(atomic)

            GeometryForAllTriIntsecSphere( geometry, sphere, intersection, callBack, data)
            RWRETURN(geometry)

        case _:
            RWASSERT(0)
            RWMESSAGE(("Unsupported or invalid intersection type."))
            RWRETURN(geometry)


#
# \ingroup rpcollis
# \ref RpAtomicForAllIntersections returns, via a callback function,
# all triangles in an atomic that intersect a given primitive.
# The callback may return NULL to terminate intersection testing.
#
# \param atomic        Pointer to the atomic.
# \param intersection  Pointer to an \ref RpIntersection value describing
# the intersection primitive. This must be specified
# in world-space coordinates. Supported types are:
# \li rpINTERSECTLINE      Line intersections
# (the length should not be zero).
# \li rpINTERSECTSPHERE    Sphere intersections.
# \li rpINTERSECTATOMIC    Atomic intersections (based
# on the atomic's bounding sphere).
# \param callBack      Pointer to the
# \ref RpIntersectionCallBackGeometryTriangle
# callback function.
# \param data          Pointer to the user supplied data to pass to the
# callback function.
#
# \return  Returns a pointer to the atomic (even if no intersections were
# found).
#
# If the atomic's geometry has a single morph target with collision
# extension data, then this will be used for faster results (see
# \ref RpCollisionGeometryBuildData). Otherwise, every triangle of the
# geometry is tested individually.
#
# If the geometry has multiple morph targets, then the triangles
# are interpolated according to the current \ref RpInterpolator value
# before being tested for intersection.
#
# Note that a bounding sphere test is not done before testing the
# triangles of the atomic, as this usually takes place as part of a first
# pass collision stage, e.g. as in \ref RpWorldForAllAtomicIntersections.
#
# \see RpCollisionGeometryForAllIntersections
# \see RpCollisionGeometryBuildData
# \see RpWorldForAllAtomicIntersections
# \see RpCollisionWorldForAllIntersections
# \see \ref rpcollisoverview
RpAtomic *
def RpAtomicForAllIntersections(atomic, intersection, callBack, data):
    RWAPIFUNCTION(RWSTRING("RpAtomicForAllIntersections"))
    RWASSERT(_rpCollisionNumInstances)
    RWASSERT(atomic)
    RWASSERT(intersection)
    RWASSERT(callBack)

    # This doesn't need the frame hierarchies to be synchronized.
    # The world space bounding sphere of the atomic is not used,
    # and the individual frames are synchronized as necessary with
    # RwFrameGetLtm().

    match intersection.type:
        case rpINTERSECTLINE:
            RWASSERT(LineStartNotEqualToEnd(intersection.t.line))
            AtomicForAllTriIntsecLine( atomic, intersection, callBack, data)
            RWRETURN(atomic)

        case rpINTERSECTSPHERE:
            AtomicForAllTriIntsecSphere( atomic, intersection.t.sphere, intersection, callBack, data)
            RWRETURN(atomic)

        case rpINTERSECTATOMIC:
            intsecAtomic = intersection.t.object
            sphere: "RwSphere" = None

            RWASSERT(intsecAtomic)
            RWASSERTISTYPE(intsecAtomic, rpATOMIC)
            sphere = *RpAtomicGetWorldBoundingSphere(intsecAtomic)

            AtomicForAllTriIntsecSphere( atomic, sphere, intersection, callBack, data)
            RWRETURN(atomic)

        case _:
            RWASSERT(0)
            RWMESSAGE(("Unsupported or invalid intersection type."))
            RWRETURN(atomic)
