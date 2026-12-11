# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpdmorph/dmphgeom.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpdmorph/dmphgeom.c` (1452 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# dmphgeom.c - delta morph geometry data and morph targets

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from dmorph import *  # noqa: F403 (it is fine)
from dmphgeom import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Types -----------------------------------------------------------------*
# ===========================================================================

# --- DMorphTargetBinary -------------------------------------------------
DMorphTargetBinary = struct DMorphTargetBinary
@dataclass  # was a struct
class DMorphTargetBinary:
    self.flags: "RwUInt32" = None
    /* Type RpGeometryFlag */
    self.lockFlags: "RwUInt32" = None
    /* Type RpGeometryLockMode */
    self.numCodeElements: "RwUInt32" = None
    self.numDataElements: "RwUInt32" = None

# ===========================================================================
# --- Global variables ------------------------------------------------------*
# ===========================================================================

rpDMorphGeometryDataOffset = 0

# ===========================================================================
# --- Macros             ----------------------------------------------------*
# ===========================================================================

RGBASubMacro = lambda _out, _a, _b: None
MACRO_START \
{ \
(_out).red = (_a).red - (_b).red; \
(_out).green = (_a).green - (_b).green; \
(_out).blue = (_a).blue - (_b).blue; \
(_out).alpha = (_a).alpha - (_b).alpha; \
\
MACRO_STOP

TexCoordsSubMacro = lambda _out, _a, _b: None
MACRO_START \
{ \
(_out).u = (_a).u - (_b).u; \
(_out).v = (_a).v - (_b).v; \
\
MACRO_STOP

#
# Delta Test macros to determine whether a particular
# vertex delta is significant enough to be included in
# a delta morph target.

POSITION_FTOL = 1e-5
NORMAL_TOL = 1e-4
TEXCOORD_TOL = 1e-4

PositionDeltaTestMacro = lambda _del, _rad: None
(RwV3dDotProduct(_del, _del) \ > (_rad)*(_rad)*(POSITION_FTOL*POSITION_FTOL))

NormalDeltaTestMacro = lambda _del: None
(RwV3dDotProduct(_del, _del) > NORMAL_TOL*NORMAL_TOL)

RGBADeltaTestMacro = lambda _del: None
(((_del).red != 0) or ((_del).green != 0) \ or ((_del).blue != 0) or ((_del).alpha != 0))

TexCoordDeltaTestMacro = lambda _del: None
( ((_del).u * (_del).u + (_del).v * (_del).v) \ > TEXCOORD_TOL * TEXCOORD_TOL )

PACKET_IS_UNKNOWN = -1
PACKET_IS_SKIP = 0
PACKET_IS_DELTA = 1

# ===========================================================================
# --- Internal functions ----------------------------------------------------*
# ===========================================================================

# --- DMorphGeometryCtor ---------------------------------------------------
static void *
def DMorphGeometryCtor(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("DMorphGeometryCtor"))
    RWASSERT(object)

    *RPDMORPHGEOMETRYGETDATA(object) = None

    RWRETURN(object)

# --- DMorphGeometryDtor ---------------------------------------------------
static void *
def DMorphGeometryDtor(object, __RWUNUSED__, __RWUNUSED__):
    geometryData: "rpDMorphGeometryData" = None

    RWFUNCTION(RWSTRING("DMorphGeometryDtor"))
    RWASSERT(object)

    geometryData = *RPDMORPHGEOMETRYGETDATA(object)
    if geometryData:
        # #if defined(PLATFORM_GEOM_DTOR)  (preprocessor? i barely know her)
        _rpDMorphGeometryDtor(geometryData)
        # #endif /* defined(PLATFORM_GEOM_DTOR) */

        if geometryData.numDMorphTargets > 0:
            RpDMorphGeometryDestroyDMorphTargets(object)

    *RPDMORPHGEOMETRYGETDATA(object) = None

    RWRETURN(object)

# --- DMorphGeometryCopy ---------------------------------------------------
static void *
def DMorphGeometryCopy(dstObject, __RWUNUSEDRELEASE__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("DMorphGeometryCopy"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    # A geometry can not be copied so leave this empty and there ain't
    # nothing to do anyway

    RWRETURN(dstObject)

# --- DMorphGeometryStreamRead ---------------------------------------------
static RwStream *
def DMorphGeometryStreamRead(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    geometryData: "rpDMorphGeometryData" = None
    geometry: "RpGeometry" = None
    numTargets: "RwUInt32" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("DMorphGeometryStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)

    # Grab the geometry and extension data...
    geometry = object

    # Read the number of delta morph targets
    if not RwStreamReadInt32(stream, (RwInt32 *)&numTargets, len(RwUInt32)):
        RWRETURN(None)

    # Create the extension
    RpDMorphGeometryCreateDMorphTargets(geometry, numTargets)
    geometryData = *RPDMORPHGEOMETRYGETDATA(geometry)
    RWASSERT(geometryData)

    # Read in the morph targets
    for i in range(0, geometryData.numDMorphTargets):
        target: "RpDMorphTarget" = None
        binary: "DMorphTargetBinary" = None
        length: "RwUInt32" = None
        size: "RwUInt32" = None
        memory: "RwUInt8" = None

        target = &(geometryData.dMorphTargets[i])

        # Read the name
        if not RwStreamReadInt32(stream, (RwInt32 *)&length, len(RwInt32)):
            RWRETURN(None)

        if length > 0:
            target.name = RwMalloc(length * len(RwChar), rwID_DMORPHPLUGIN | rwMEMHINTDUR_EVENT)

            if not target.name:
                RWERROR((E_RW_NOMEM, length * len(RwChar)))
                RWRETURN(None)

            if not RwStreamRead( stream, target.name, length):
                RWRETURN(None)
        else:
            target.name = None

        # Binary header
        if not RwStreamReadInt32(stream, (RwInt32 *)&binary, len(binary)):
            RWRETURN(None)

        # #if defined(D3D9_DRVMODEL_H)
        if True:  # scoped block (python does not have those, so here is an if)
            usageFlags: "RwUInt32" = None

            usageFlags = RpD3D9GeometryGetUsageFlags(geometry)

            usageFlags |= binary.lockFlags

            RpD3D9GeometrySetUsageFlags(geometry, usageFlags)
        # #endif

        target.flags = binary.flags
        target.lockFlags = binary.lockFlags
        target.rle.numCodeElements = binary.numCodeElements
        target.rle.numDataElements = binary.numDataElements

        # RLE code elements
        size = target.rle.numCodeElements * len(RwUInt8)
        target.rle.code = RwMalloc(size, rwID_DMORPHPLUGIN | rwMEMHINTDUR_EVENT)
        if not target.rle.code:
            RWERROR((E_RW_NOMEM, size))
            RWRETURN(None)

        if not RwStreamRead(stream, target.rle.code, size):
            RWRETURN(None)

        if target.rle.numDataElements == 0:
            target.rle.data = None
        else:
            # RLE data elements
            size = ((target.flags & rpGEOMETRYPOSITIONS) ? len(RwV3d) : 0)
            + ((target.flags & rpGEOMETRYNORMALS) ? len(RwV3d) : 0)
            + ((target.flags & rpGEOMETRYPRELIT) ? len(RwRGBA) : 0)
            + ((target.flags & rpGEOMETRYTEXTURED) ? len(RwTexCoords) : 0)
            size *= target.rle.numDataElements

            target.rle.data = RwMalloc(size, rwID_DMORPHPLUGIN | rwMEMHINTDUR_EVENT)
            if not target.rle.data:
                RWERROR((E_RW_NOMEM, size))
                RWRETURN(None)

            memory = target.rle.data

            if target.flags & rpGEOMETRYPOSITIONS:
                size = target.rle.numDataElements * len(RwV3d)
                if not RwStreamReadReal(stream, memory, size):
                    RWRETURN(None)
                target.vertices = memory
                memory += size

            if target.flags & rpGEOMETRYNORMALS:
                size = target.rle.numDataElements * len(RwV3d)
                if not RwStreamReadReal(stream, memory, size):
                    RWRETURN(None)
                target.normals = memory
                memory += size

            if target.flags & rpGEOMETRYPRELIT:
                size = target.rle.numDataElements * len(RwRGBA)
                if not RwStreamRead(stream, memory, size):
                    RWRETURN(None)
                target.preLightColors = memory
                memory += size

            if target.flags & rpGEOMETRYTEXTURED:
                size = target.rle.numDataElements * len(RwTexCoords)
                if not RwStreamReadReal(stream, memory, size):
                    RWRETURN(None)
                target.texCoords = memory

        # Bounding Sphere
        if not RwStreamReadReal(stream, (RwReal *)&target.boundingSphere, len(RwSphere)):
            RWRETURN(None)

        # Extra data
        target.geometry = geometry

    # OK, we're all done
    RWRETURN(stream)

# --- DMorphGeometryStreamWrite ---------------------------------------------
static RwStream *
def DMorphGeometryStreamWrite(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    geometryData: "rpDMorphGeometryData" = None
    geometry: "RpGeometry" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("DMorphGeometryStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)

    # Grab the geometry and extension data...
    geometry = object
    geometryData = *RPDMORPHGEOMETRYGETCONSTDATA(geometry)
    RWASSERT(geometryData)

    # Write number of morph targets
    if not RwStreamWriteInt32(stream, (const RwInt32 *)&(geometryData.numDMorphTargets), len(RwInt32)):
        RWRETURN(None)

    # Lets store the dmorphtarget data.
    for i in range(0, geometryData.numDMorphTargets):
        target: "RpDMorphTarget" = None
        binary: "DMorphTargetBinary" = None
        nameLength: "RwInt32" = None
        size: "RwUInt32" = None
        spherePtr: "RwReal" = None

        target = &(geometryData.dMorphTargets[i])

        # Target name
        nameLength = (target.name) ? (rwstrlen(target.name) + 1) : 0
        if not RwStreamWriteInt32(stream, nameLength, len(RwInt32)):
            RWRETURN(None)

        if target.name and not RwStreamWrite(stream, target.name, nameLength):
            RWRETURN(None)

        # Binary header
        binary.flags = target.flags
        binary.lockFlags = target.lockFlags
        binary.numCodeElements = target.rle.numCodeElements
        binary.numDataElements = target.rle.numDataElements

        if not RwStreamWriteInt32(stream, (binary), len(binary)):
            RWRETURN(None)

        # RLE code elements
        size = target.rle.numCodeElements * len(RwUInt8)
        if not RwStreamWrite(stream, (target.rle.code), size):
            RWRETURN(None)

        # RLE data elements
        if target.rle.numDataElements != 0:
            if target.flags & rpGEOMETRYPOSITIONS:
                size = target.rle.numDataElements * len(RwV3d)
                if not RwStreamWriteReal(stream, target.vertices, size):
                    RWRETURN(None)

            if target.flags & rpGEOMETRYNORMALS:
                size = target.rle.numDataElements * len(RwV3d)
                if not RwStreamWriteReal(stream, target.normals, size):
                    RWRETURN(None)

            if target.flags & rpGEOMETRYPRELIT:
                size = target.rle.numDataElements * len(RwRGBA)
                if not RwStreamWrite(stream, target.preLightColors, size):
                    RWRETURN(None)

            if target.flags & rpGEOMETRYTEXTURED:
                size = target.rle.numDataElements * len(RwTexCoords)
                if not RwStreamWriteReal(stream, target.texCoords, size):
                    RWRETURN(None)

        spherePtr = (target.boundingSphere)

        # Bounding Sphere
        if not RwStreamWriteReal( stream, spherePtr, len(RwSphere)):
            RWRETURN(None)

    # OK, we're all done
    RWRETURN(stream)

# --- DMorphGeometryStreamSize ---------------------------------------------
RwInt32: "static" = None
def DMorphGeometryStreamSize(object, __RWUNUSED__, __RWUNUSED__):
    geometryData: "rpDMorphGeometryData" = None

    geometry: "RpGeometry" = None

    size: "RwUInt32" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("DMorphGeometryStreamSize"))

    # Set the default size.
    size = 0

    # Grab the geometry and extension data...
    geometry = object
    geometryData = *RPDMORPHGEOMETRYGETCONSTDATA(geometry)

    # Does the geometry have any dmorphing data?
    if None != geometryData:
        # GeometryData: size
        size += len(RwUInt32)

        # DMorphTarget: size
        for i in range(0, geometryData.numDMorphTargets):
            dMorphTarget: "RpDMorphTarget" = None

            # RpGeometryFlag flags;
            flags: "RwUInt32" = None

            dMorphTarget = &(geometryData.dMorphTargets[i])
            flags = dMorphTarget.flags

            # DMorphTarget name length: size
            size += len(RwUInt32)

            if None != dMorphTarget.name:
                # DMorphTarget name: size
                size += rwstrlen(dMorphTarget.name) + 1

            # DMorphTarget binary: size
            size += len(DMorphTargetBinary)

            # DMorphTraget RLE codeElements: size
            size += dMorphTarget.rle.numCodeElements

            # DMorphTarget RLE dataElemeents: size
            size += ( ((flags & rpGEOMETRYPOSITIONS) ? len(RwV3d) : 0) + ((flags & rpGEOMETRYNORMALS) ? len(RwV3d) : 0) + ((flags & rpGEOMETRYPRELIT) ? len(RwRGBA) : 0) + ((flags & rpGEOMETRYTEXTURED) ? len(RwTexCoords) : 0))
            * dMorphTarget.rle.numDataElements

            # DMorphTarget BoundingSphere: size
            size += len(RwSphere)

        # #if defined(STREAM_STREAM)
        _rwDMorphGeometryNativeStreamSize(geometry)
        # #endif /* defined(STREAM_STREAM) */

    # OK, we're all done
    RWRETURN(size)

# --- DMorphTargetCalcBoundingSphere ---------------------------------------
# Copied from old morph system - dodgy in my opinion. (JA)
static RwSphere *
def DMorphTargetCalcBoundingSphere(boundingSphere, vertices, numVerts):
    i: "RwUInt32" = None
    sphere: "RwSphere" = None
    sphere_radius = (0)
    boundBox: "RwBBox" = None

    RWFUNCTION(RWSTRING("DMorphTargetCalcBoundingSphere"))
    RWASSERT(vertices)
    RWASSERT(boundingSphere)

    # Find the median (sort of) by doing a bounding box,
    # then using the center of the box.
    RwBBoxCalculate(boundBox, vertices, numVerts)
    RwV3dAdd(sphere.center, boundBox.inf, boundBox.sup)
    RwV3dScale(sphere.center, sphere.center, (0.5))

    # Find the radius (we do this in square space).
    for i in range(0, numVerts):
        nDist: "RwReal" = None
        vTmp: "RwV3d" = None

        RwV3dSub(vTmp, vertices[i], sphere.center)
        nDist = RwV3dDotProduct(vTmp, vTmp)

        if nDist > sphere_radius:
            sphere_radius = nDist

    # Now do the root
    if sphere_radius > (0):
        rwSqrt(&(sphere_radius), sphere_radius)

    # Add 0.1% for numerical inaccuracy
    sphere.radius = sphere_radius * ((1.001))

    # Save off result
    (*boundingSphere) = sphere

    # All done
    RWRETURN(boundingSphere)

# --- DMorphRLEGenerate ----------------------------------------------------
RwBool: "static" = None
def DMorphRLEGenerate(baseVertices, vertices, baseNormals, normals, basePreLights, preLights, baseTexCoords, texCoords, numVerts, flags, rle, boundingRadius):
    memSize: "RwUInt32" = None
    code: "RwUInt8" = None

    RwUInt32 numCodes, numDeltas

    iVert: "RwUInt32" = None

    RWFUNCTION(RWSTRING("DMorphRLEGenerate"))
    RWASSERT(not (flags & rpGEOMETRYPOSITIONS) or (baseVertices and vertices))
    RWASSERT(not (flags & rpGEOMETRYNORMALS) or (baseNormals and normals))
    RWASSERT(not (flags & rpGEOMETRYPRELIT) or (basePreLights and preLights))
    RWASSERT(not (flags & rpGEOMETRYTEXTURED) or (baseTexCoords and texCoords))
    RWASSERT(rle)

    # Malloc sufficent space for the worst case scenario
    memSize = len(RwUInt8) * numVerts
    code = RwMalloc(memSize, rwID_DMORPHPLUGIN | rwMEMHINTDUR_FUNCTION)
    if not code:
        RWERROR((E_RW_NOMEM, memSize))
        RWRETURN(False)

    # Search for blocks of delta vertices or non-delta vertices
    numCodes = 0
    numDeltas = 0

    while True:  # was: for(iVert=0; iVert < numVerts;)  TODO(snake): figure out what this loop does
        repeat: "RwBool" = None
        packetSize = 0
        vertIsDelta: "RwBool" = None
        packetIsDelta: "RwInt32" = None

        packetIsDelta = PACKET_IS_UNKNOWN

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            dV3d: "RwV3d" = None
            dRGBA: "RwRGBA" = None
            dTexCoords: "RwTexCoords" = None

            # Find out if this vertex has a significant delta
            vertIsDelta = False

            if flags & rpGEOMETRYPOSITIONS:
                RwV3dSub(dV3d, vertices[iVert], baseVertices[iVert])
                vertIsDelta = PositionDeltaTestMacro(dV3d, boundingRadius)

            if (flags & rpGEOMETRYNORMALS) and not vertIsDelta:
                RwV3dSub(dV3d, normals[iVert], baseNormals[iVert])
                vertIsDelta = NormalDeltaTestMacro(dV3d)

            if (flags & rpGEOMETRYPRELIT) and not vertIsDelta:
                RGBASubMacro(dRGBA, preLights[iVert], basePreLights[iVert])
                vertIsDelta = RGBADeltaTestMacro(dRGBA)

            if (flags & rpGEOMETRYTEXTURED) and not vertIsDelta:
                TexCoordsSubMacro(dTexCoords, texCoords[iVert], baseTexCoords[iVert])
                vertIsDelta = TexCoordDeltaTestMacro(dTexCoords)

            if PACKET_IS_UNKNOWN == packetIsDelta:
                if vertIsDelta:
                    packetIsDelta = PACKET_IS_DELTA
                else:
                    packetIsDelta = PACKET_IS_SKIP

            # Does the vertex match the current packet?
            if vertIsDelta == packetIsDelta:
                if vertIsDelta:
                    # Increase number of data elements.
                    numDeltas += 1

                iVert += 1
                packetSize += 1
                repeat = (iVert < numVerts) and
                (packetSize < rpDMORPHRLEMAXPACKETSIZE)
            else:
                # We've reached the end of this run. Leave the current
                # vertex for the next packet
                repeat = False
        while repeat:

            # Close the current packet, and start the new one
            code[numCodes += 1] = ((packetIsDelta) << 7) | packetSize

    # Copy the code to a new buffer of the reduced size, and free original
    memSize = len(RwUInt8) * numCodes
    rle.code = RwMalloc(memSize, rwID_DMORPHPLUGIN | rwMEMHINTDUR_EVENT)
    if not rle.code:
        RwFree(code)
        RWERROR((E_RW_NOMEM, memSize))
        RWRETURN(False)

    rle.numCodeElements = numCodes
    rle.numDataElements = numDeltas
    memcpy(rle.code, code, numCodes)
    RwFree(code)

    RWRETURN(True)

# ===========================================================================
# --- Plugin Internal Functions ---------------------------------------------*
# ===========================================================================

RwBool
_rpDMorphGeometryPluginAttach(void)
    offset: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpDMorphGeometryPluginAttach"))

    # Register the plugin with the geometry.
    rpDMorphGeometryDataOffset =
    RpGeometryRegisterPlugin( len(rpDMorphGeometryData *), rwID_DMORPHPLUGIN, DMorphGeometryCtor, DMorphGeometryDtor, DMorphGeometryCopy)

    if 0 > rpDMorphGeometryDataOffset:
        RWRETURN(False)

    # Register the plugin with the geometry streams.
    offset = RpGeometryRegisterPluginStream( rwID_DMORPHPLUGIN, DMorphGeometryStreamRead, DMorphGeometryStreamWrite, DMorphGeometryStreamSize )
    if 0 > offset:
        RWRETURN(False)

    RWRETURN(True)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

# --- DMorphGeometry DMorphTarget functions ---------------------------------

#
# \ingroup rpdmorph
# \ref RpDMorphGeometryCreateDMorphTargets is used to
# create space for a number of delta morph targets.
# Once the base geometry has been setup,
# \ref RpDMorphGeometryAddDMorphTarget should be used to
# add delta morph targets to the base.
# When the delta morph targets are finished with they can
# be removed with \ref RpDMorphGeometryRemoveDMorphTarget
# and emptied with
# \ref RpDMorphGeometryDestroyDMorphTargets.
# This function cannot be called again on a geometry
# without first calling
# \ref RpDMorphGeometryDestroyDMorphTargets to remove
# the old delta morph targets.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param geometry  Pointer to the base geometry.
# \param number    The number of delta morph targets to
# create.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the base geometry.
#
# \see RpDMorphGeometryDestroyDMorphTargets
# \see RpDMorphGeometryAddDMorphTarget
# \see RpDMorphGeometryRemoveDMorphTarget
RpGeometry *
def RpDMorphGeometryCreateDMorphTargets(geometry, number):
    dataExtension: "rpDMorphGeometryData" = None
    geometryData: "rpDMorphGeometryData" = None
    dMorphTargets: "RpDMorphTarget" = None

    size: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphGeometryCreateDMorphTargets"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(geometry)
    RWASSERT(0 < number)

    # Get our geometry extension data.
    dataExtension = RPDMORPHGEOMETRYGETDATA(geometry)
    RWASSERT(None == (*dataExtension))

    # Create rpDMorphGeometryData.
    size = len(rpDMorphGeometryData)
    geometryData = *dataExtension = RwMalloc(size, rwID_DMORPHPLUGIN | rwMEMHINTDUR_EVENT)
    if None == geometryData:
        RWRETURN(None)

    # Setup rpDMorphGeometryData.
    memset(geometryData, 0, size)
    geometryData.numDMorphTargets = number

    # Create DMorphTargets and morph value array
    size = (len(RwReal) + len(RpDMorphTarget)) * number
    dMorphTargets = RwMalloc(size, rwID_DMORPHPLUGIN | rwMEMHINTDUR_EVENT)
    if None == dMorphTargets:
        RwFree(geometryData)
        geometryData = None

        RWRETURN(None)

    # Setup the DMorphTargets and morph values
    memset(dMorphTargets, 0, size)
    geometryData.dMorphTargets = dMorphTargets
    geometryData.currValues = (dMorphTargets + number)

    RWRETURN(geometry)

#
# \ingroup rpdmorph
# \ref RpDMorphGeometryDestroyDMorphTargets is used to
# destroy the base geometry's delta morph targets. This
# should only be used after a call to
# \ref RpDMorphGeometryCreateDMorphTargets. Any delta
# morph targets that have not been removed will be
# automatically removed.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param geometry  Pointer to the base geometry.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the base geometry.
#
# \see RpDMorphGeometryCreateDMorphTargets
# \see RpDMorphGeometryAddDMorphTarget
# \see RpDMorphGeometryRemoveDMorphTarget
RpGeometry *
def RpDMorphGeometryDestroyDMorphTargets(geometry):
    # This destroys all the geometry extension data
    dataExtension: "rpDMorphGeometryData" = None
    geometryData: "rpDMorphGeometryData" = None

    i: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphGeometryDestroyDMorphTargets"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(geometry)

    # Get our geometry extension data.
    dataExtension = RPDMORPHGEOMETRYGETDATA(geometry)
    RWASSERT(dataExtension)

    geometryData = *dataExtension
    RWASSERT(geometryData)
    RWASSERT(geometryData.dMorphTargets)

    # Free up the DMorphTargets data.
    for i in range(0, geometryData.numDMorphTargets):
        RpDMorphGeometryRemoveDMorphTarget( geometry, i )

    # Free up the DMorphGeometry data (also morph value array)
    RwFree(geometryData.dMorphTargets)

    RwFree(geometryData)

    geometryData = None
    *dataExtension = geometryData

    RWRETURN(geometry)

#
# \ingroup rpdmorph
# \ref RpDMorphGeometryAddDMorphTarget is used to add
# a delta morph target to the base geometry at the
# specified index.
#
# The flags determine what geometry elements the delta
# morph target will contain. The adding process
# calculates the delta from the given data and the base.
# The delta is stored in a compressed format as much of
# the morph target will be identical to the base. Those
# vertices with a delta of zero (within a small
# tolerance) are stripped out.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param geometry        Pointer to the base geometry.
# \param index           Index where the delta should be
# created.
# \param vertices        Pointer to the delta's vertices
# or NULL if the delta is not
# morphing the positions.
# \param normals         Pointer to the delta's normals
# or NULL if the delta is not
# morphing the normals.
# \param preLightColors  Pointer to the delta's prelight
# colors or NULL if the delta is
# not morphing the prelight colors.
# \param texCoords       Pointer to the delta's texture
# coordinates or NULL if the delta
# is not morphing the texture
# coordinates.
# \param flags           One of
# \li rpGEOMETRYPOSITIONS
# \li rpGEOMETRYNORMALS
# \li rpGEOMETRYPRELIT or
# \li rpGEOMETRYTEXTURED
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the base geometry.
#
# \see RpDMorphGeometryRemoveDMorphTarget
# \see RpDMorphGeometryDestroyDMorphTargets
# \see RpDMorphGeometryCreateDMorphTargets
RpGeometry *
def RpDMorphGeometryAddDMorphTarget(geometry, index, vertices, normals, preLightColors, texCoords, flags):
    baseVertices: "RwV3d" = None
    baseNormals: "RwV3d" = None
    baseTexCoords: "RwTexCoords" = None
    basePreLightColors: "RwRGBA" = None

    geometryData: "rpDMorphGeometryData" = None
    dMorphTarget: "RpDMorphTarget" = None
    rle: "rpDMorphRLE" = None

    size: "RwUInt32" = None
    memory: "void" = None

    RwUInt32 iCode, iVert, iDelta, nextVerts

    RWAPIFUNCTION(RWSTRING("RpDMorphGeometryAddDMorphTarget"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(geometry)

    # Lets check we only morph something the base has.
    RWASSERT((flags & RpGeometryGetFlags(geometry)) == flags)

    # Lets get the base morph information.
    baseVertices = RPDMORPHGEOMETRYGETVERTICES(geometry)
    baseNormals = RPDMORPHGEOMETRYGETNORMALS(geometry)
    basePreLightColors = RPDMORPHGEOMETRYGETPRELIGHTCOLORS(geometry)
    baseTexCoords = RPDMORPHGEOMETRYGETTEXCOORDS(geometry)

    # Get our geometry extension data.
    geometryData = *RPDMORPHGEOMETRYGETDATA(geometry)
    RWASSERT(geometryData)
    RWASSERT(geometryData.numDMorphTargets > index)

    # Initialize dmorph target
    dMorphTarget = geometryData.dMorphTargets[index]
    rle = dMorphTarget.rle
    dMorphTarget.flags = flags
    dMorphTarget.geometry = geometry

    if flags & rpGEOMETRYPOSITIONS:
        # Calculate fully morphed bounding sphere.
        DMorphTargetCalcBoundingSphere(dMorphTarget.boundingSphere, vertices, geometry.numVertices)
    else:
        # Copy the geometry's bounding sphere.
        RwSphereAssign(dMorphTarget.boundingSphere, geometry.morphTarget.boundingSphere)

    # Lets generate the control block to remove the zero deltas.
    # Start the generator with the maximum number of elements.
    if not DMorphRLEGenerate(baseVertices, vertices, baseNormals, normals, basePreLightColors, preLightColors, baseTexCoords, texCoords, geometry.numVertices, flags, rle, dMorphTarget.boundingSphere.radius):
        RWRETURN(None)

    #
    # Set up memory for the RLE deltas.
    # Also set up lock flags.

    size = ((flags & rpGEOMETRYPOSITIONS) ? len(RwV3d) : 0)
    + ((flags & rpGEOMETRYNORMALS) ? len(RwV3d) : 0)
    + ((flags & rpGEOMETRYPRELIT) ? len(RwRGBA) : 0)
    + ((flags & rpGEOMETRYTEXTURED) ? len(RwTexCoords) : 0)

    size *= rle.numDataElements

    rle.data = RwMalloc(size, rwID_DMORPHPLUGIN | rwMEMHINTDUR_EVENT)
    if not rle.data:
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)

    memory = rle.data
    dMorphTarget.lockFlags = (RpGeometryLockMode)0
    if flags & rpGEOMETRYPOSITIONS:
        dMorphTarget.vertices = memory
        memory = memory + rle.numDataElements
        dMorphTarget.lockFlags |= rpGEOMETRYLOCKVERTICES
    if flags & rpGEOMETRYNORMALS:
        dMorphTarget.normals = memory
        memory = memory + rle.numDataElements
        dMorphTarget.lockFlags |= rpGEOMETRYLOCKNORMALS
    if flags & rpGEOMETRYPRELIT:
        dMorphTarget.preLightColors = memory
        memory = memory + rle.numDataElements
        dMorphTarget.lockFlags |= rpGEOMETRYLOCKPRELIGHT
    if flags & rpGEOMETRYTEXTURED:
        dMorphTarget.texCoords = memory
        dMorphTarget.lockFlags |= rpGEOMETRYLOCKTEXCOORDS

    # #if defined(D3D9_DRVMODEL_H)
    if True:  # scoped block (python does not have those, so here is an if)
        usageFlags: "RwUInt32" = None

        usageFlags = RpD3D9GeometryGetUsageFlags(geometry)

        usageFlags |= dMorphTarget.lockFlags

        RpD3D9GeometrySetUsageFlags(geometry, usageFlags)
    # #endif

    #
    # Iterate through the RLE data, and calculate vertex deltas

    iVert = 0
    iDelta = 0
    for iCode in range(0, rle.numCodeElements):
        nextVerts = iVert + (rle.code[iCode] & 0x7f)

        # Do we skip a block of vertices?
        if not (rle.code[iCode] & 0x80):
            iVert = nextVerts
        else:
            # Store deltas for the vertices
            while True:  # was: for(;iVert < nextVerts; iVert++, iDelta++)  TODO(snake): figure out what this loop does
                if flags & rpGEOMETRYPOSITIONS:
                    RwV3dSub(dMorphTarget.vertices[iDelta], vertices[iVert], baseVertices[iVert])
                if flags & rpGEOMETRYNORMALS:
                    RwV3dSub(dMorphTarget.normals[iDelta], normals[iVert], baseNormals[iVert])
                if flags & rpGEOMETRYPRELIT:
                    RGBASubMacro(dMorphTarget.preLightColors[iDelta], preLightColors[iVert], basePreLightColors[iVert])
                if flags & rpGEOMETRYTEXTURED:
                    TexCoordsSubMacro(dMorphTarget.texCoords[iDelta], texCoords[iVert], baseTexCoords[iVert])

    RWRETURN(geometry)

#
# \ingroup rpdmorph
# \ref RpDMorphGeometryRemoveDMorphTarget is used to
# remove the index delta morph target from the base
# geometry. Once removed the index is then available
# for a new delta morph target.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param geometry  Pointer to the base geometry.
# \param index     Index of the delta morph target.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the base geometry.
#
# \see RpDMorphGeometryDestroyDMorphTargets
# \see RpDMorphGeometryCreateDMorphTargets
# \see RpDMorphGeometryAddDMorphTarget
RpGeometry *
def RpDMorphGeometryRemoveDMorphTarget(geometry, index):
    geometryData: "rpDMorphGeometryData" = None
    dMorphTarget: "RpDMorphTarget" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphGeometryRemoveDMorphTarget"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(geometry)

    # Get our geometry extension data.
    geometryData = *RPDMORPHGEOMETRYGETDATA(geometry)
    RWASSERT(geometryData)
    RWASSERT(index < geometryData.numDMorphTargets)

    dMorphTarget = &(geometryData.dMorphTargets[index])

    # Free up the DMorphTargets data.
    if dMorphTarget.name:
        RwFree(dMorphTarget.name)

    if dMorphTarget.rle.code:
        RwFree(dMorphTarget.rle.code)

    if dMorphTarget.rle.data:
        # This automatically frees the vertices, normals, etc.
        RwFree(dMorphTarget.rle.data)

    # Clean the DMorphTarget.
    memset(dMorphTarget, 0, len(RpDMorphTarget))

    RWRETURN(geometry)

#
# \ingroup rpdmorph
# \ref RpDMorphGeometryGetDMorphTarget is used to
# get the indexed delta morph target of the base geometry.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param geometry  Pointer to the base geometry.
# \param index     Index of the delta morph target.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the delta morph target.
#
# \see RpDMorphGeometryCreateDMorphTargets
# \see RpDMorphGeometryGetNumDMorphTargets
RpDMorphTarget *
def RpDMorphGeometryGetDMorphTarget(geometry, index):
    geometryData: "rpDMorphGeometryData" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphGeometryGetDMorphTarget"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(geometry)

    # Get our geometry extension data.
    geometryData = *RPDMORPHGEOMETRYGETCONSTDATA(geometry)
    RWASSERT(geometryData)
    RWASSERT(index < geometryData.numDMorphTargets)

    # Offer up the DMorphTarget at index.
    RWRETURN(&(geometryData.dMorphTargets[index]))

#
# \ingroup rpdmorph
# \ref RpDMorphGeometryGetNumDMorphTargets is used to
# get the number of delta morph targets that were created
# by a call to \ref RpDMorphGeometryCreateDMorphTargets.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param geometry  Pointer to the base geometry.
#
# \return Returns the number of delta morph targets.
#
# \see RpDMorphGeometryCreateDMorphTargets
# \see RpDMorphGeometryGetDMorphTarget
RwUInt32
def RpDMorphGeometryGetNumDMorphTargets(geometry):
    geometryData: "rpDMorphGeometryData" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphGeometryGetNumDMorphTargets"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(geometry)

    # Get our geometry extension data.
    geometryData = *RPDMORPHGEOMETRYGETCONSTDATA(geometry)

    if None != geometryData:
        # Return the number of DMorphTargets.
        RWRETURN(geometryData.numDMorphTargets)
    else:
        # Return zero.
        RWRETURN(0)

#
# \ingroup rpdmorph
# \ref RpDMorphGeometryTransformDMorphTargets is used to
# apply the specified transformation matrix to the given
# geometry. The transformation is applied equally to all
# delta morph targets defined on the base geometry and for
# each delta morph target transforms both the vertex
# position deltas and vertex normal deltas.
#
# Note that the transformation modifies the delta morph
# target data and is permanent. It does not modify the
# base geometry, this should be done with
# \ref RpGeometryTransform.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param geometry Pointer to the base geometry.
# \param matrix   Pointer to the matrix describing the
# transformation.
#
# \return Returns pointer to the geometry if successfull
# or NULL if there is an error.
RpGeometry *
def RpDMorphGeometryTransformDMorphTargets(geometry, matrix):
    geometryData: "rpDMorphGeometryData" = None

    iDMorph: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpDMorphGeometryTransformDMorphTargets"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(None != geometry)
    RWASSERT(None != matrix)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    # Get our geometry extension data.
    geometryData = *RPDMORPHGEOMETRYGETDATA(geometry)

    for iDMorph in range(0, geometryData.numDMorphTargets):
        dMorphTarget: "RpDMorphTarget" = None

        dMorphTarget = &(geometryData.dMorphTargets[iDMorph])

        if 0 != (dMorphTarget.flags & rpGEOMETRYPOSITIONS):
            RwV3dTransformVectors( dMorphTarget.vertices, dMorphTarget.vertices, dMorphTarget.rle.numDataElements, matrix )

        if 0 != (dMorphTarget.flags & rpGEOMETRYNORMALS):
            RwV3dTransformVectors( dMorphTarget.normals, dMorphTarget.normals, dMorphTarget.rle.numDataElements, matrix )

    RWRETURN(geometry)

# --- DMorphTarget functions -----------------------------------------------

#
# \ingroup rpdmorph
# \ref RpDMorphTargetGetBoundingSphere is used to
# get the bounding sphere of the delta morph target.
# The bounding sphere returned is returned as if the
# delta morph had been fully applied.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param dMorphTarget  Pointer to the delta morph target.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the bounding sphere.
#
# \see RpDMorphGeometryAddDMorphTarget
const RwSphere *
def RpDMorphTargetGetBoundingSphere(dMorphTarget):
    RWAPIFUNCTION(RWSTRING("RpDMorphTargetGetBoundingSphere"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(dMorphTarget)

    # Offer up the DMorphTargets bounding sphere.
    RWRETURN(&(dMorphTarget.boundingSphere))

#
# \ingroup rpdmorph
# \ref RpDMorphTargetSetName is used to set the name
# of the delta morph target.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param dMorphTarget  Pointer to the delta morph target.
# \param name          Pointer to the given name of the delta morph target.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the delta morph target.
#
# \see RpDMorphTargetGetName
RpDMorphTarget *
def RpDMorphTargetSetName(dMorphTarget, name):
    RWAPIFUNCTION(RWSTRING("RpDMorphTargetSetName"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(dMorphTarget)
    RWASSERT(name)

    # Lets make a copy of the name for the DMorphTarget.
    rwstrdup(dMorphTarget.name, name )
    RWASSERT(dMorphTarget.name)

    RWRETURN(dMorphTarget)

#
# \ingroup rpdmorph
# \ref RpDMorphTargetGetName is used to get the name
# of the delta morph target.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param dMorphTarget  Pointer to the delta morph target.
#
# \return Returns NULL if there is an error, or otherwise
# a pointer to the name.
#
# \see RpDMorphTargetSetName
RwChar *
def RpDMorphTargetGetName(dMorphTarget):
    RWAPIFUNCTION(RWSTRING("RpDMorphTargetGetName"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(dMorphTarget)

    # Offer up the DMorphTargets name.
    RWRETURN(dMorphTarget.name)

#
# \ingroup rpdmorph
# \ref RpDMorphTargetGetFlags is used to get elements
# of geometry that the delta morph target contains.
#
# The world and delta morph plugins must be attached
# before using this function. The header file rpdmorph.h
# is required.
#
# \param dMorphTarget  Pointer to the delta morph target.
#
# \return Returns the geometry flags of the delta morph
# target.
#
# \see RpGeometryGetFlags
# \see RpDMorphGeometryAddDMorphTarget
RpGeometryFlag
def RpDMorphTargetGetFlags(dMorphTarget):
    RWAPIFUNCTION(RWSTRING("RpDMorphTargetGetFlags"))
    RWASSERT(rpDMorphModule.numInstances)
    RWASSERT(dMorphTarget)

    # Offer up the DMorphTargets flags.
    RWRETURN(dMorphTarget.flags)
