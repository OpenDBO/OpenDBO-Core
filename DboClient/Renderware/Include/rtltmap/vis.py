# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmap/vis.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtltmap/vis.c` (480 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   vis.c                                                      -*
# -                                                                         -*
# -  Purpose :   RtLtMap toolkit                                            -*
# -                                                                         -*
# ===========================================================================

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

# Needed for memset
from string import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rprandom import *  # noqa: F403 (it is fine)

from rpcollis import *  # noqa: F403 (it is fine)
from rtintsec import *  # noqa: F403 (it is fine)
from rtbary import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppvs import *  # noqa: F403 (it is fine)
# We need to use the non-INCGEN-d version of rpltmap.h
from rpltmap import *  # noqa: F403 (it is fine)
from rtltmap import *  # noqa: F403 (it is fine)

from vis import *  # noqa: F403 (it is fine)
from ltmapvar import *  # noqa: F403 (it is fine)


# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local defines ---------------------------------------------------------*
# ===========================================================================

# These are used during lighting inconjunction with
# the rtLTMAPPMATERIALSKY material collision flag
rtLTMAPDIRECTIONALVIS = 1
rtLTMAPSKYCOLLISION = 2


# ===========================================================================
# --- Local types -----------------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Local variables -------------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

void
def LtMapCollisionInitCache():
    rtLtMapGlobals.cachedTriangle.sky = False
    rtLtMapGlobals.cachedTriangle.hit = 0
#
# LtMapAtomicTriangleCollisCallBack
static RpCollisionTriangle *
def LtMapAtomicTriangleCollisCallBack(intersection, collTriangle, distance, data):
    params = data
    material: "RpMaterial" = None

    RWFUNCTION(RWSTRING("LtMapAtomicTriangleCollisCallBack"))

    # Check for non-shadowing materials
    material = params.geom.matList.materials[params.geom.triangles[collTriangle.index].matIndex]
    if RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALNOSHADOW:
        RWRETURN(collTriangle)

    # TODO[3][ACQ]: WE USE cumulativeDist TO DETECT IF A COLLISION OCCURRED
    # ONCE THE CALLBACK'S EXITED, BUT DO WE NEED THIS TEST?
    # HRMM, rtLTMAPDIRECTIONALVIS TESTING DOES...
    if distance < params.dist:
        # For directional lights, we need to find the closest collision to the
        # sample point. NOTE: we are not even guaranteed to get the first
        # collision WITHIN an object, let alone between them (and sectors
        # overlap, not to mention that atomics overlap sectors) so we need
        # to keep on colliding
        params.dist = distance

        rtLtMapGlobals.cachedTriangle.triangle = *collTriangle
        rtLtMapGlobals.cachedTriangle.sky = (RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALSKY)
        rtLtMapGlobals.cachedTriangle.hit = 1

        if not (rtLtMapGlobals.skyFlags & rtLTMAPDIRECTIONALVIS):
            # If we hit anything, stop the search
            RWRETURN(None)
        else:
            # For directional lights, we need to track whether the
            # current closest collision is with a sky polygon or not
            if RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALSKY:
                rtLtMapGlobals.skyFlags |= rtLTMAPSKYCOLLISION
            else:
                rtLtMapGlobals.skyFlags &= ~rtLTMAPSKYCOLLISION

    RWRETURN(collTriangle)


#
# LtMapAtomicCollisCB
static RpAtomic *
def LtMapAtomicCollisCB(intersection, sector, atomic, distance, data):
    params: "LtMapBlib" = None

    RWFUNCTION(RWSTRING("LtMapAtomicCollisCB"))

    # Check for non-shadowing objects
    if RtLtMapAtomicGetFlags(atomic) & rtLTMAPOBJECTNOSHADOW:
        RWRETURN(atomic)

    # TODO[5]: SHOULD EARLY-OUT HERE IF THE ATOMIC BSPHERE COLLISION IS  FURTHER FROM
    # THE START THAN AN EXISTING COLLISION (SHOULD HELP THE DIRECTIONAL LIGHT
    # CASE). THIS IS COMPLICATED BY TWO THINGS:
    # o THE DISTANCE PASSED TO THIS FUNCTION IS STUPID, IT'S THE
    # SHORTEST DISTANCE FROM THE LINE TO THE SPHERE CENTRE, NOT
    # THE DISTANCE ALONG THE LINE TO THE COLLISION W/ THE SPHERE!
    # o WHEN A BSPHERE OVERLAPS THE START POINT, IT SHOULD BE GIVEN
    # A DISTANCE OF ZERO BUT IT'S NOT.

    params.geom = RpAtomicGetGeometry(atomic)
    params.dist = *data
    params.cumulativeDist = data

    RpAtomicForAllIntersections(atomic, intersection, LtMapAtomicTriangleCollisCallBack, params)

    # TODO[3][ACQ]: WE USE cumulativeDist TO DETECT IF A COLLISION OCCURRED
    # ONCE THE CALLBACK'S EXITED, BUT DO WE NEED THIS TEST?
    # HRMM, rtLTMAPDIRECTIONALVIS TESTING DOES...
    # For directional lights, params.dist should contain the
    # closest collision within the current atomic. For other
    # light types, it will contain the first detected collision.
    if params.dist < *(params.cumulativeDist):
        # For directional lights, we need to find the closest collision to the
        # sample point. NOTE: we are not even guaranteed to get the first
        # collision WITHIN an object, let alone between them (and sectors
        # overlap, not to mention that atomics overlap sectors) so we need
        # to keep on colliding
        *(params.cumulativeDist) = params.dist
        if not (rtLtMapGlobals.skyFlags & rtLTMAPDIRECTIONALVIS):
            # If we hit anything, stop the search
            RWRETURN(None)

    RWRETURN(atomic)


#
# LtMapSectorCollisCB
static RpCollisionTriangle *
def LtMapSectorCollisCB(is, sector, collPlane, distance, data):
    cumulativeDist = data
    material: "RpMaterial" = None

    RWFUNCTION(RWSTRING("LtMapSectorCollisCB"))

    # Check for non-shadowing objects
    if RtLtMapWorldSectorGetFlags(sector) & rtLTMAPOBJECTNOSHADOW:
        RWRETURN(collPlane)

    # Check for non-shadowing materials
    material = rtLtMapGlobals.lightWorld.matList.materials[
    sector.matListWindowBase + sector.triangles[collPlane.index].matIndex]
    if RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALNOSHADOW:
        RWRETURN(collPlane)

    # TODO[3][ACQ]: WE USE cumulativeDist TO DETECT IF A COLLISION OCCURRED
    # ONCE THE CALLBACK'S EXITED, BUT DO WE NEED THIS TEST?
    # HRMM, rtLTMAPDIRECTIONALVIS TESTING DOES...
    if distance < *cumulativeDist:
        # For directional lights, we need to find the closest collision to the
        # sample point. NOTE: we are not even guaranteed to get the first
        # collision WITHIN an object, let alone between them (and sectors
        # overlap, not to mention that atomics overlap sectors) so we need
        # to keep on colliding
        *cumulativeDist = distance

        rtLtMapGlobals.cachedTriangle.triangle = *collPlane
        rtLtMapGlobals.cachedTriangle.sky =
        (RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALSKY)
        rtLtMapGlobals.cachedTriangle.hit = 1

        if not (rtLtMapGlobals.skyFlags & rtLTMAPDIRECTIONALVIS):
            # If we hit anything, stop the search
            RWRETURN(None)
        else:
            # For directional lights, we need to track whether the
            # current closest collision is with a sky polygon or not
            if RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALSKY:
                rtLtMapGlobals.skyFlags |= rtLTMAPSKYCOLLISION
            else:
                rtLtMapGlobals.skyFlags &= ~rtLTMAPSKYCOLLISION

    RWRETURN(collPlane)


# ===========================================================================
# --- Toolkit API Functions -------------------------------------------------*
# ===========================================================================

#
# \ingroup rtltmap
# \ref RtLtMapDefaultVisCallBack is the default
# \ref RtLtMapIlluminateVisCallBack, called from within
# \ref RtLtMapIlluminate and \ref RtLtMapDefaultSampleCallBack.
#
# This is the default callback used for determining the visibility
# between lights and sample points. Currently, it returns either
# complete visibility or complete occlusion. User callbacks could
# implement color-filtering (due to glass or fog, say) by modifying
# the value of the \ref RwRGBAReal pointed to by the result parameter.
#
# This function performs line intersections tests using the \ref rpcollis
# plugin and \ref rtintersection toolkit. PVS information is not currently
# used (though area lights are culled using PVS information at a higher
# level in the lighting calculations).
#
# See \ref RtLtMapIlluminate for further details on lighting
# calculations.
#
# The lightmap plugin must be attached before using this function.
#
# \param  world      A pointer to the current world (used to perform collisions)
# \param  result     A pointer to an \ref RwRGBAReal light-filter value
# \param  samplePos  The world-space position of the current sample
# \param  lightPos   The world-space position of the current light
# \param  light      A pointer to the current light
#
# \return TRUE if the light is at least partially visible from this sample,
# otherwise FALSE
#
# \see RtLtMapDefaultSampleCallBack
# \see RtLtMapIlluminate
RwBool
def RtLtMapDefaultVisCallBack(world, result, samplePos, lightPos, light):
    is: "RpIntersection" = None
    RwReal distance, worldDist
    worldFlags: "RwUInt32" = None
    worldBkp: "RpWorld" = None

    RWAPIFUNCTION(RWSTRING("RtLtMapDefaultVisCallBack"))

    # TODO[2][5]: PUT THE PARAMS IN A STRUCT AND/OR MAYBE ALLOW TO DEAL W/ AN ARRAY OF VIS-TESTS

    # Can the sample see the light source?
    # [N.B. We do it this way around because otherwise lights outside the world
    # could see in to the sample, which is wrong. The collision test looks for
    # collisions w/ front-facing triangles in the direction of travel along
    # the line... so to do 'back-facing' collisions reverse the line... or to
    # do 'no-culling' collisions, do a test in both directions]
    is.t.line.start = *samplePos
    is.t.line.end = *lightPos
    is.type = rpINTERSECTLINE
    # TODO[3][ABE]: SHOULD WE PUSH SAMPLES AWAY FROM THE LIGHT TO IMPROVE LIGHTING?
    # I THINK NOT (TILL A BETTER METHOD CAN BE FOUND - NAIVE PUSHING
    # TOWARDS OR AWAY FROM THE LIGHT WILL ALWAYS BREAK IN HALF OF CASES)
    # THIS WORKS FOR DM4 WITH CONCAVE GEOMETRY AND LOTS OF ANNOYING
    # ORTHOGONAL TRIANGLES, BUT FOR A CONVEX *OBJECT* LIKE A TREE WITH
    # THIN LEAVES IT WILL MESS EVERYTHING UP (THOUGH IN THAT CASE VERTEX
    # LIGHTING WITH SHADOWS WILL ALIAS sooo BADLY YOU WON'T NOTICE :)
    # #if 0  (preprocessor? i barely know her)
    if True:  # scoped block (python does not have those, so here is an if)
        # Move the sample away from the light...
        delta: "RwV3d" = None
        RwV3dSub(delta, lightPos, samplePos)
        RwV3dNormalize(delta, delta)
        RwV3dScale(delta, delta, -0.05);/*+0.05);*/
        RwV3dAdd(&(is.t.line.start), &(is.t.line.start), delta)
    # #endif

    if rtLtMapGlobals.cachedTriangle.hit > 0:
        delta: "RwV3d" = None
        distance: "RwReal" = None

        RwV3dSub(delta, is.t.line.end, is.t.line.start)
        if RtIntersectionLineTriangle(is.t.line.start, delta, rtLtMapGlobals.cachedTriangle.triangle.vertices[0], rtLtMapGlobals.cachedTriangle.triangle.vertices[1], rtLtMapGlobals.cachedTriangle.triangle.vertices[2], distance):
            if not rtLtMapGlobals.cachedTriangle.sky:
                rtLtMapGlobals.cachedTriangle.hit += 1
                return (False)

    # We treat collisions with 'sky' materials differently - they should occlude
    # everything but directional lights. Hence we treat them as ordinary occluders
    # for all non-directional light types (including area light samples), but they
    # will transmit directional lights even after the ray has collided with them
    # (so, in true Quake-engine style, sky polygons can be used for VIS-blocking).
    # Note that this means that for directional lights we have to find the CLOSEST
    # collision to the lightmap sample, not just any collision - it matters whether
    # the closest polygon is a sky or non-sky polygon (if it's a sky polygon then
    # directional lights will be visible no matter what other polygons collide with
    # the ray behind it).
    if (None != light) and (rpLIGHTDIRECTIONAL == RpLightGetType(light)):
        rtLtMapGlobals.skyFlags = rtLTMAPDIRECTIONALVIS
    else:
        rtLtMapGlobals.skyFlags = 0

    # Collide with the world
    distance = rtLtMapGlobals.visCallBackCollisionScalar

    worldBkp = rtLtMapGlobals.lightWorld
    rtLtMapGlobals.lightWorld = world
    RpCollisionWorldForAllIntersections(world, is, LtMapSectorCollisCB, distance)
    rtLtMapGlobals.lightWorld = worldBkp

    # For directional lights, distance should contain the
    # closest collision with worldsectors. For other light
    # types, it will contain the first detected collision.
    worldDist = distance
    worldFlags = rtLtMapGlobals.skyFlags

    # If we haven't collided already (or if we're testing
    # a directional light), test for atomic intersections
    if (distance >= rtLtMapGlobals.visCallBackCollisionScalar) or (rtLtMapGlobals.skyFlags & rtLTMAPDIRECTIONALVIS):
        RpWorldForAllAtomicIntersections(world, is, LtMapAtomicCollisCB, distance)

    if rtLtMapGlobals.skyFlags & rtLTMAPDIRECTIONALVIS:
        # Was the closest collision with the world or atomics?
        if worldDist < distance:
            rtLtMapGlobals.skyFlags = worldFlags

    # The reason for the ">= 0.95f" test is that, for area light emitters, you will
    # collide with the emitter surface roughly at the point when you reach the light.
    # TODO[3][ABE]: USE A #DEFINE FOR THIS VALUE (SHOULD PROBABLY CHECK THAT RpLights HAVE A
    # SAFE RADIUS AROUND THEM OF THIS SIZE - DO A SPHERE INTERSECTION TO CHECK)
    if (distance >= rtLtMapGlobals.visCallBackCollisionScalar) or (rtLtMapGlobals.skyFlags & rtLTMAPSKYCOLLISION):
        # The default 'result' value is ok
        RWRETURN(True)

    RWRETURN(False)


#
# \ingroup rtltmap
# \ref RtLtMapSetVisCallBackCollisionScalar sets the collision scalar used by
# \ref RtLtMapDefaultVisCallBack to avoid self collision with area lights.
#
# The threshold is used to ignore polygons near the light position. Collisions
# that occur withing the threshold are ignored. This is used when performing
# area lighting to avoid shadows being cast by the area light geometry itself.
# 0.0f corresponds to all collisions being ignored, and 1.0f corresponds to no
# collisions being ignored.
#
# The default value is 0.95f.
#
# The lightmap plugin must be attached before using this function.
#
# \param  scalar The wanted value for the collision scalar.
#
# \see RtLtMapDefaultVisCallBack
# \see RtLtMapGetVisCallBackCollisionScalar
# \see RtLtMapIlluminate
#
void
def RtLtMapSetVisCallBackCollisionScalar(scalar):
    RWAPIFUNCTION(RWSTRING("RtLtMapSetVisCallBackCollisionScalar"))
    rtLtMapGlobals.visCallBackCollisionScalar = scalar
    RWRETURNVOID()

#
# \ingroup rtltmap
# \ref RtLtMapGetVisCallBackCollisionScalar returns the current value of the
# collision scalar.
#
# see \ref RtLtMapSetVisCallBackCollisionScalar for more information on the use
# of the collision scalar.
#
# The lightmap plugin must be attached before using this function.
#
# \return  The value of the collision scalar.
#
# \see RtLtMapSetVisCallBackCollisionScalar
# \see RtLtMapDefaultVisCallBack
# \see RtLtMapIlluminate
#
RwReal
def RtLtMapGetVisCallBackCollisionScalar():
    RWAPIFUNCTION(RWSTRING("RtLtMapGetVisCallBackCollisionScalar"))

    RWRETURN(rtLtMapGlobals.visCallBackCollisionScalar)
