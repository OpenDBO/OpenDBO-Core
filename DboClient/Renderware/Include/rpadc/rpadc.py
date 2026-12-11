# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpadc/rpadc.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpadc/rpadc.c` (1541 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# INDENT-OFF

#
#
# File: rwg/rwsdk/plugin/adc/rpadc.c
#
# Copyright (C) 2002 Criterion Technologies.
#
# Purpose: RenderWare ADC flag generation plugin
#

#
# \ingroup rpadc
# \page rpadcoverview RpADC Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpadc.h
# \li \b Libraries: rwcore, rpworld, rpapc.h
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach,
# \ref RpADCPluginAttach
#
# \subsection adcoverview Overview
# This plugin provides tools for triangle-strips degenerated vertices
# reduction on the PlayStation 2 platform.
#
# In order to build continuous triangle-strip structure suitable for
# rendering on platforms such as the PlayStation 2, degenerated vertices
# are inserted to create jumps from triangle to triangle through zero sized
# triangles. Even zero size triangles have no effect on the final scene
# rendering result, their vertices are as expensive to store and process
# as useful triangles vertices.
#
# The ADC plugin uses a PlayStation 2 platform ability to flag triangles as
# \e not to be drawn instead of degenerated vertices insertion, reducing the
# amount of memory, DMA upload, and Vector Unit processing cost.
#
# Triangle-strips indices are purged from degenerated vertex indices, and an
# extra array of information is used to store an ADC flag information for
# each index. The ADC information is instanced in the fourth field of the
# position cluster. To allow this instancing format, the CL_XYZW cluster
# is used in place of the usual CL_XYZ position cluster. This extra 32-bit
# word as a memory cost that is absorbed by the reduction of vertices to be
# instanced after degenerated vertices elimination. An ADC converted
# geometry or world sector can only be rendered through a rendering
# pipeline crafted to support the ADC flag information.
#
# Before any of the plugin functions are used, the plugin
# should be attached using \ref RpADCPluginAttach.
#
# \par Basic Usage
#
# The ADC plugin conversion tools can be used on any triangle stripped object.
# Geometries and world sectors can be converted respectively using
#
# \li \ref RpADCGeometryConvertIgnoreWinding
# \li \ref RpADCGeometryConvertPreserveWinding
#
# and
#
# \li \ref RpADCWorldSectorConvertIgnoreWinding
# \li \ref RpADCWorldSectorConvertPreserveWinding
#
# The PreserveWinding functions are suitable for objects that require facing
# information, for example, a world to be rendered with back face culling
# turned on. A few degenerated vertices are still used in order to preserve
# the strip structure from winding inversions.
#
# In order to query if a geometry or a world sector is formatted for ADC
# flag support, the two following functions can be invoked
#
# \li \ref RpADCGeometryGetADCSupport
# \li \ref RpADCWorldSectorGetADCSupport

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpcriter import *  # noqa: F403 (it is fine)

from rpadc import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================
@dataclass  # was a struct
class rpADCDegenerateRemovalStructureTag:
    self.numVertices: "RwUInt32" = None
    self.numOrigVertices: "RwUInt32" = None
    self.preserveWinding: "RwBool" = None
    self.adcBits: "RwInt8" = None

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================
ADCDEBUGx = True

RPADCGEOMETRYGETEXTDATA = lambda geometry: None
(((geometry) + _rpADCGeometryOffset))

RPADCGEOMETRYGETCONSTEXTDATA = lambda geometry: None
(((geometry) + _rpADCGeometryOffset))

RPADCSECTORGETEXTDATA = lambda sector: None
(((sector) + _rpADCSectorOffset))

RPADCSECTORGETCONSTEXTDATA = lambda sector: None
(((sector) + _rpADCSectorOffset))

ROUNDUP4 = lambda x: (((x) + 4 - 1) & ~(4 - 1))

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
_rpADCGeometryOffset = 0
_rpADCSectorOffset = 0
_rpADCMeshCallback = None

# #if (defined(ADCDEBUG)) /*-------------------**/  (preprocessor? i barely know her)
# 
_rpADCLocalIReminder = 0
/**/
_rpADCLocalICounter = 0
/**/
_rpADCLocalTCounter = 0
/**/
_rpADCLocalVCounter = 0
/**/
_rpADCLocalFCounter = 0
/**/
# 
# #endif /* (defined(ADCDEBUG)) ---------------**/

# #if (defined(RWDEBUG))
rpADCStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# ---------------------------------------------
# --   ADC flag geometry Index Pre-Counter   --
# ---------------------------------------------
static RpMesh *
_rpADCCountVerticesAfterRemoval( RpMesh *pMesh, RpMeshHeader *pMeshHeader __RWUNUSED__, void *pData )
    adcData = pData
    i: "RwUInt32" = None
    RWFUNCTION(RWSTRING("_rpADCCountVerticesAfterRemoval"))
    RWASSERT(None != pMesh)

    # -- Increment Count ----------------------------
    adcData.numOrigVertices += pMesh.numIndices

    # -- Check winding order flag -------------------
    if adcData.preserveWinding:
        # -- Num verts without ADC keeping winding --
        for i in range(0, pMesh.numIndices):
            # -- Join-strip degenerates -------------
            if (i > 1) and ((pMesh.indices[i]) == (pMesh.indices[i-1])):
                # -- Preserve winding order ---------
                if (pMesh.indices[i-1] == pMesh.indices[i-2]) or not ( (pMesh.indices[i-2] == pMesh.indices[i-3]) or (pMesh.indices[i+2] == pMesh.indices[i+1]) ):
                    # -- Normal vertex --------------
                    adcData.numVertices += 1
                else:
                    pass  # TODO(snake): port the rest of this
                    # -- ADC vertex -----------------
            else:
                # -- Normal vertex ------------------
                adcData.numVertices += 1
    else:
        # -- Num verts without ADC ------------------
        for i in range(0, pMesh.numIndices):
            # -- Join-strip degenerates -------------
            if (i > 0) and ((pMesh.indices[i]) == (pMesh.indices[i-1])):
                pass  # TODO(snake): port the rest of this
                # -- ADC vertex ---------------------
            else:
                # -- Normal vertex ------------------
                adcData.numVertices += 1
    RWRETURN(pMesh)

# ---------------------------------------------
# -- Degenerates ADC replacement process     --
# ---------------------------------------------
static RpMesh *
_rpADCRemoveDegeneratesAndInsertADC( RpMesh *pMesh, RpMeshHeader *pMeshHeader, void *pData)
    adcData = pData
    pSourceIndex = None
    pDestIndex = pMesh.indices
    pDestWatcher = None
    pADCWatcher = None
    numIndices = 0
    i: "RwUInt32" = None
    RWFUNCTION(RWSTRING("_rpADCRemoveDegeneratesAndInsertADC"))

    # If there's a callback, call it and only return true.
    if (None != _rpADCMeshCallback) and (False == _rpADCMeshCallback(pMesh)):
        # Clear all ADC flags for this geometry and skip them
        memset(adcData.adcBits, 0, len(RwInt8)*pMesh.numIndices)
        adcData.adcBits += pMesh.numIndices
        RWRETURN(pMesh)

    # -- Cache indices ------------------------------
    pSourceIndex = RwMalloc( len(RwImVertexIndex) * pMesh.numIndices, rwID_ADCPLUGIN | rwMEMHINTDUR_FUNCTION)
    memcpy( pSourceIndex, pMesh.indices, len(RwImVertexIndex) * pMesh.numIndices )

    # -- Copy back and insert ADC bits --------------
    pDestIndex = pMesh.indices
    pDestWatcher = pDestIndex
    pADCWatcher = adcData.adcBits

    # -- Check winding order flag -------------------
    if adcData.preserveWinding:
        for i in range(0, pMesh.numIndices):
            # -- Join-strip degenerates -------------
            if (i > 1) and (pSourceIndex[i] == pSourceIndex[i-1]):
                # -- Preserve winding order ---------
                if (pSourceIndex[i-1] == pSourceIndex[i-2]) or not ( (pSourceIndex[i-2] == pSourceIndex[i-3]) or (pSourceIndex[i+2] == pSourceIndex[i+1]) ):
                    # Write the new index into the old and increment
                    # the vertex counter.
                    (*pDestIndex) = pSourceIndex[i]
                    numIndices += 1
                    # Point to the next dest vertex.
                    pDestIndex += 1
                    # Clear the ADC since we don't need it.
                    *adcData.adcBits = 0
                    # Increment ADC buffer.
                    adcData.adcBits += 1
                else:
                    # Flag this vertex for ADC support.
                    *adcData.adcBits = 1
            else:
                # Write the new index into the old and increment the
                # vertex counter.
                (*pDestIndex) = pSourceIndex[i]
                numIndices += 1
                # Point to the next dest vertex.
                pDestIndex += 1
                # Increment ADC buffer.
                adcData.adcBits += 1
        for i in range(0, numIndices):
            # -- ADC flag All zero size triangles ---
            if (i > 1) and ( ((pDestWatcher[i]) == (pDestWatcher[i-1])) or ((pDestWatcher[i]) == (pDestWatcher[i-2])) or ((pDestWatcher[i-1]) == (pDestWatcher[i-2])) ):
                pADCWatcher[i] = 1

        # #if (defined(ADCDEBUG)) /*-- Getting ADC flag counter -*/
        if True:  # scoped block (python does not have those, so here is an if)
            for i in range(0, numIndices):
                if pADCWatcher[i] == 1:
                    _rpADCLocalFCounter += 1
        # #endif                  /*-- Getting ADC flag counter -*/

    else:
        for i in range(0, pMesh.numIndices):
            # -- Join-strip degenerates -------------
            if (i > 0) and ((pSourceIndex[i]) == (pSourceIndex[i-1])):
                *adcData.adcBits = 1
            else:
                # Write the new index into the old and increment
                # the vertex counter.
                (*pDestIndex) = pSourceIndex[i]
                numIndices += 1
                # Point to the next dest vertex.
                pDestIndex += 1
                # Increment ADC buffer.
                adcData.adcBits += 1
        for i in range(0, numIndices):
            # -- ADC flag All zero size triangles ---
            if (i > 1) and ( ((pDestWatcher[i]) == (pDestWatcher[i-1])) or ((pDestWatcher[i]) == (pDestWatcher[i-2])) or ((pDestWatcher[i-1]) == (pDestWatcher[i-2])) ):
                pADCWatcher[i] = 1

        # #if (defined(ADCDEBUG)) /*-- Getting ADC flag counter -*/
        if True:  # scoped block (python does not have those, so here is an if)
            pADCWatcher = adcData.adcBits
            for i in range(0, numIndices):
                if pADCWatcher[i] == 1:
                    _rpADCLocalFCounter += 1
        # #endif                  /*-- Getting ADC flag counter -*/


    # -- Update Mesh Information --------------------
    # Decrease the mesh header for the indices we've removed.
    pMeshHeader.totalIndicesInMesh -= (pMesh.numIndices - numIndices)
    # Update this meshes number of indices.
    pMesh.numIndices = numIndices
    RwFree(pSourceIndex)
    RWRETURN(pMesh)

static RwStream *
_rpADCStreamWrite( RwStream *stream, const RpADCData *adcData, RwBool streamADCbits, RwInt32 binaryLength )
    streamSize: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpADCStreamWrite"))
    RWASSERT(None != stream)
    RWASSERT(None != adcData)

    # Set our total write size.
    streamSize = binaryLength - rwCHUNKHEADERSIZE

    # First write our internal header to store version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamWriteChunkHeader( stream, rwID_ADCPLUGIN, streamSize ):
        RwDebugSendMessage( rwDEBUGERROR, "_rpADCGeometryStreamWrite", "Could not write stream data header")
        RWRETURN(None)

    # We only stream the ADC bits if we're not preinstancing.
    if streamADCbits:
        bytes: "void" = None
        numBits: "RwInt32" = None
        numInts: "RwInt32" = None

        # Collect the data to write.
        bytes = adcData.adcBits
        RWASSERT(None != bytes)
        RWASSERT(adcData.adcFormatted)
        numBits = adcData.numBits

        # We need to write complete ints. Hence increase number of
        # bits to nearest mod 4.
        numInts = ROUNDUP4(numBits)

        # Write the number of bits, then the adc bits.
        stream = RwStreamWriteInt32(stream, numBits, len(RwInt32))
        RWASSERT(None != stream)
        stream = RwStreamWrite(stream, bytes, numInts)
        RWASSERT(None != stream)
    else:
        # Just write zero bits.
        numBits = 0

        # Write the number of bits, then the adc bits.
        stream = RwStreamWriteInt32(stream, numBits, len(RwInt32))
        RWASSERT(None != stream)

    RWRETURN(stream)

static RwStream *
_rpADCStreamRead( RwStream *stream, RpADCData *adcData, RwInt32 binaryLength __RWUNUSEDRELEASE__ )
    RwUInt32 subChunkSize, version

    RWFUNCTION(RWSTRING("_rpADCStreamRead"))
    RWASSERT(None != stream)
    RWASSERT(None != adcData)

    # First read our internal header to get version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamFindChunk( stream, rwID_ADCPLUGIN, subChunkSize, version ):
        RwDebugSendMessage( rwDEBUGERROR, "_rpADCStreamRead", "Could not read stream data header" )
        RWRETURN(None)

    RWASSERT(binaryLength == (subChunkSize + rwCHUNKHEADERSIZE))

    # Once there are multiple plugin data file versions,
    # test 'version' here
    if True:  # scoped block (python does not have those, so here is an if)
        numBits: "RwInt32" = None
        numInts: "RwInt32" = None
        bytes: "void" = None

        # Read the number of adc bits.
        stream = RwStreamReadInt32(stream, numBits, len(RwInt32))
        RWASSERT(None != stream)

        # Test to see if we actually have ADC bits,
        # a preinstance geometry will have ADC plugin data but
        # no ADC bits.
        if 0 != numBits:
            # We have bits, now read them in.
            numInts = ROUNDUP4(numBits)
            # Malloc space for the stream read.
            bytes = RwMalloc(len(RwInt8) * numInts, rwID_ADCPLUGIN | rwMEMHINTDUR_EVENT)
            RWASSERT(None != bytes)
            # Read the atomic plugin data
            stream = RwStreamReadInt32(stream, bytes, numInts)
            RWASSERT(None != stream)
        else:
            bytes = None

        adcData.adcFormatted = True
        adcData.adcBits = bytes
        # Whilst we've loaded in numInts we store numBits.
        adcData.numBits = numBits

    RWRETURN(stream)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ---------------------------------------------
# --       Engine Data Constructor           --
# ---------------------------------------------
static void *
_rpADCEngineDataConstructor( void *instance, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rpADCEngineDataConstructor"))
    RWASSERT(None != instance)
    RWRETURN(instance)

# ---------------------------------------------
# --       Global Data Destructor            --
# ---------------------------------------------
static void *
_rpADCEngineDataDestructor( void *instance, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rpADCEngineDataDestructor"))
    RWASSERT(None != instance)
    _rpADCGeometryOffset = 0
    _rpADCSectorOffset = 0
    RWRETURN(instance)

# ---------------------------------------------
# --       Local Data Constructor            --
# ---------------------------------------------
static void *
_rpADCGeometryDataConstructor( void *object, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rpADCGeometryDataConstructor"))
    RWASSERT(None != object)
    RPADCGEOMETRYGETEXTDATA(object).adcFormatted = False
    RPADCGEOMETRYGETEXTDATA(object).adcBits = None
    RPADCGEOMETRYGETEXTDATA(object).numBits = 0
    RWRETURN(object)

# ---------------------------------------------
# --       Local Data Destructor             --
# ---------------------------------------------
static void *
_rpADCGeometryDataDestructor( void *object, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rpADCGeometryDataDestructor"))
    RWASSERT(None != object)
    if (RPADCGEOMETRYGETEXTDATA(object).adcBits) and ((object).refCount == 1):
        RwFree(RPADCGEOMETRYGETEXTDATA(object).adcBits)
        RPADCGEOMETRYGETEXTDATA(object).adcBits = None
        RPADCGEOMETRYGETEXTDATA(object).adcFormatted = False
        RPADCGEOMETRYGETEXTDATA(object).numBits = 0
    RWRETURN(object)

# ---------------------------------------------
# --       Local Data Cloning                --
# ---------------------------------------------
static void *
_rpADCGeometryDataCopier( void *dstObject __RWUNUSEDRELEASE__, const void *srcObject __RWUNUSEDRELEASE__, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rpADCGeometryDataCopier"))
    RWASSERT(None != srcObject)
    RWASSERT(None != dstObject)
    # Illegal operation on a geometry.
    RWRETURN(dstObject)

# ---------------------------------------------
# --   Local Sector Data Constructor         --
# ---------------------------------------------
static void *
_rpADCSectorDataConstructor( void *object, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rpADCSectorDataConstructor"))
    RWASSERT(None != object)
    RPADCSECTORGETEXTDATA(object).adcFormatted = False
    RPADCSECTORGETEXTDATA(object).adcBits = None
    RPADCSECTORGETEXTDATA(object).numBits = 0
    RWRETURN(object)

# ---------------------------------------------
# --   Local Sector Data Destructor          --
# ---------------------------------------------
static void *
_rpADCSectorDataDestructor( void *object, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rpADCSectorDataDestructor"))
    RWASSERT(None != object)
    if RPADCSECTORGETEXTDATA(object).adcBits:
        RwFree(RPADCSECTORGETEXTDATA(object).adcBits)
        RPADCSECTORGETEXTDATA(object).adcBits = None
        RPADCSECTORGETEXTDATA(object).adcFormatted = False
        RPADCSECTORGETEXTDATA(object).numBits = 0
    RWRETURN(object)

# ---------------------------------------------
# --   Local Sector Data Cloning             --
# ---------------------------------------------
static void *
_rpADCSectorDataCopier( void *dstObject __RWUNUSEDRELEASE__, const void *srcObject __RWUNUSEDRELEASE__, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rpADCSectorDataCopier"))
    RWASSERT(None != srcObject)
    RWASSERT(None != dstObject)
    # Illegal operation on a sector.
    RWRETURN(dstObject)

# ---------------------------------------------
# --   Geometry and Sector Streaming         --
# ---------------------------------------------
static RwStream *
_rpADCGeometryStreamWrite( RwStream *stream, RwInt32 binaryLength, const void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    geometry: "RpGeometry" = None
    adcData: "RpADCData" = None
    streamADCBits: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpADCGeometryStreamWrite"))
    RWASSERT(None != stream)
    geometry = object
    RWASSERT(None != geometry)
    adcData = RPADCGEOMETRYGETCONSTEXTDATA(geometry)
    RWASSERT(None != adcData)

    # Only steam ADC bits if we're *not* native.
    streamADCBits = (0 == (RpGeometryGetFlags(geometry) & rpGEOMETRYNATIVE))

    RWRETURN(_rpADCStreamWrite(stream, adcData, streamADCBits, binaryLength))

static RwStream *
_rpADCGeometryStreamRead( RwStream *stream, RwInt32 binaryLength, void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    geometry: "RpGeometry" = None
    adcData: "RpADCData" = None

    RWFUNCTION(RWSTRING("_rpADCGeometryStreamRead"))
    RWASSERT(None != stream)
    geometry = object
    RWASSERT(None != geometry)
    adcData = RPADCGEOMETRYGETEXTDATA(geometry)
    RWASSERT(None != adcData)

    RWRETURN(_rpADCStreamRead(stream, adcData, binaryLength))

RwInt32: "static" = None
_rpADCGeometryStreamGetSize( const void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    geometry: "RpGeometry" = None
    adcData: "RpADCData" = None

    size: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpADCGeometryStreamGetSize"))
    RWASSERT(None != object)
    geometry = object
    RWASSERT(None != geometry)
    adcData = RPADCGEOMETRYGETCONSTEXTDATA(geometry)
    RWASSERT(None != adcData)

    # Init size to 0 incase the geometry has no adc.
    size = 0

    if adcData.adcFormatted:
        # At the moment the number of bits = the number of bytes.
        size = rwCHUNKHEADERSIZE /* Version chunk. */
        + len(RwInt32); /* Number of bits. */

        # If we're not preinstancing we store the adc bits.
        if 0 == (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
            size += ROUNDUP4(adcData.numBits); /* ADC bits. */

    RWRETURN(size)

static RwStream *
_rpADCSectorStreamWrite( RwStream *stream, RwInt32 binaryLength, const void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    sector: "RpWorldSector" = None
    adcData: "RpADCData" = None

    world: "RpWorld" = None
    streamADCBits: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpADCSectorStreamWrite"))
    RWASSERT(None != stream)
    sector = object
    RWASSERT(None != sector)
    adcData = RPADCSECTORGETCONSTEXTDATA(sector)
    RWASSERT(None != adcData)

    world = RpWorldSectorGetWorld(sector)
    RWASSERT(None != world)

    # Only steam ADC bits if we're *not* native.
    streamADCBits = (0 == (RpWorldGetFlags(world) & rpWORLDNATIVE))

    RWRETURN(_rpADCStreamWrite(stream, adcData, streamADCBits, binaryLength))

static RwStream *
_rpADCSectorStreamRead( RwStream *stream, RwInt32 binaryLength, void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    sector: "RpWorldSector" = None
    adcData: "RpADCData" = None

    RWFUNCTION(RWSTRING("_rpADCSectorStreamRead"))
    RWASSERT(None != stream)
    sector = object
    RWASSERT(None != sector)
    adcData = RPADCSECTORGETEXTDATA(sector)
    RWASSERT(None != adcData)

    RWRETURN(_rpADCStreamRead(stream, adcData, binaryLength))

RwInt32: "static" = None
_rpADCSectorStreamGetSize( const void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    sector: "RpWorldSector" = None
    adcData: "RpADCData" = None

    size: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpADCSectorStreamGetSize"))
    RWASSERT(None != object)
    sector = object
    RWASSERT(None != sector)
    adcData = RPADCSECTORGETCONSTEXTDATA(sector)
    RWASSERT(None != adcData)

    # Init size to 0 incase the geometry has no adc.
    size = 0

    if adcData.adcFormatted:
        world: "RpWorld" = None

        # At the moment the number of bits = the number of bytes.
        size = rwCHUNKHEADERSIZE /* Version chunk. */
        + len(RwInt32); /* Number of bits. */

        # Grab the sectors world so we can test the instance flags.
        world = RpWorldSectorGetWorld(sector)
        RWASSERT(None != world)

        # If we're not preinstancing we store the adc bits.
        if 0 == (rpWORLDNATIVE & RpWorldGetFlags(world)):
            size += ROUNDUP4(adcData.numBits); /* ADC bits. */

    RWRETURN(size)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

# ---------------------------------------------
# --       Plugin Registration               --
# ---------------------------------------------

#
# \ingroup rpadc
# \ref RpADCPluginAttach is used to attach the ADC plugin to the
# RenderWare system. The plugin must be attached between initializing the
# system with \ref RwEngineInit and opening it with \ref RwEngineOpen.
#
# Note that the include file rpadc.h is required and must be included by
# an application wishing to use this facility. The ADC library is
# contained in the file rpadc.lib.
#
# \return Returns TRUE if successful, FALSE otherwise
# an error.
#
RwBool
def RpADCPluginAttach():
    offset: "RwInt32" = None
    RWAPIFUNCTION(RWSTRING("RpADCPluginAttach"))
    # -- Pluging registration --------------------
    offset = RwEngineRegisterPlugin( 0, rwID_ADCPLUGIN, _rpADCEngineDataConstructor, _rpADCEngineDataDestructor )
    RWASSERT(0 <= offset)

    # -- Geometry extension to ADC flag support --
    _rpADCGeometryOffset =
    RpGeometryRegisterPlugin( len(RpADCData), rwID_ADCPLUGIN, _rpADCGeometryDataConstructor, _rpADCGeometryDataDestructor, _rpADCGeometryDataCopier )
    RWASSERT(0 < _rpADCGeometryOffset)


    # -- WSector extension to ADC flag support  --
    _rpADCSectorOffset =
    RpWorldSectorRegisterPlugin( len(RpADCData), rwID_ADCPLUGIN, _rpADCSectorDataConstructor, _rpADCSectorDataDestructor, _rpADCSectorDataCopier )
    RWASSERT(0 < _rpADCSectorOffset)

    # Register the geometry and world sector apc streaming functions.
    offset = RpGeometryRegisterPluginStream( rwID_ADCPLUGIN, _rpADCGeometryStreamRead, _rpADCGeometryStreamWrite, _rpADCGeometryStreamGetSize )
    RWASSERT(0 < offset)

    offset = RpWorldSectorRegisterPluginStream( rwID_ADCPLUGIN, _rpADCSectorStreamRead, _rpADCSectorStreamWrite, _rpADCSectorStreamGetSize )
    RWASSERT(0 < offset)

    # Set the mesh callback to nothing
    _rpADCMeshCallback = None

    RWRETURN(True)

#
# \ingroup rpadc
# \ref RpADCGeometryConvertIgnoreWinding is used to convert a geometry
# into an ADC support geometry while ignoring the triangle strip
# winding order.
#
# \param geometry A pointer to the geometry
#
# \return TRUE on success, FALSE otherwise.
#
# \see RpADCGeometryConvertPreserveWinding
# \see RpADCGeometryGetADCSupport
RwBool
def RpADCGeometryConvertIgnoreWinding(geometry):
    adcData = RPADCGEOMETRYGETEXTDATA(geometry)
    adcRemoval: "rpADCRemovalStructure" = None
    RWAPIFUNCTION(RWSTRING("RpADCGeometryConvertIgnoreWinding"))
    RWASSERT(None != geometry)

    # -- Test for Geometry convertion -----------------
    if adcData.adcFormatted == True:
        RWRETURN(True)
    # -- Clear struct and setup -----------------------
    adcRemoval.numVertices = 0
    adcRemoval.numOrigVertices = 0
    adcRemoval.preserveWinding = False

    # -- Number of indices AFTER degenerates removal --
    RpGeometryForAllMeshes( geometry, _rpADCCountVerticesAfterRemoval, adcRemoval )

    # -- ADC flag memory allocation -------------------
    adcData.adcBits = RwMalloc( len(RwInt8) * adcRemoval.numVertices, rwID_ADCPLUGIN | rwMEMHINTDUR_EVENT )
    RWASSERT(None != adcData.adcBits)

    # -- Clear ADC flag memory bloc to 0 --------------
    memset(adcData.adcBits, 0, len(RwInt8) * adcRemoval.numVertices)

    # #if (defined(ADCDEBUG)) /*-- Saving Ratio Information -*/
    if True:  # scoped block (python does not have those, so here is an if)
        nvtx = RpGeometryGetNumVertices(geometry)
        ntrig = RpGeometryGetNumTriangles(geometry)

        _rpADCLocalIReminder += adcRemoval.numOrigVertices
        _rpADCLocalICounter += adcRemoval.numVertices
        _rpADCLocalTCounter += ntrig
        _rpADCLocalVCounter += nvtx

        print("Num vertices  %d\n", nvtx)
        print("Num triangles %d\n", ntrig)
        print("Old to new indices is %d to %d, or %.2f percent\n", adcRemoval.numOrigVertices, adcRemoval.numVertices, ( 100.0 * ( adcRemoval.numOrigVertices / adcRemoval.numVertices) ) - 100.0 )
        print("Amount of duplication %.2f\n", (adcRemoval.numVertices / nvtx) )
    # #endif /* (defined(ADCDEBUG)) -------------------------*/

    # -- Degenerates removal and AADC bit setup -------
    adcRemoval.adcBits = adcData.adcBits
    RpGeometryForAllMeshes( geometry, _rpADCRemoveDegeneratesAndInsertADC, adcRemoval )

    # -- ADC flag process Terminated ------------------
    adcData.adcFormatted = True
    adcData.numBits = adcRemoval.numVertices
    RWRETURN(True)

#
# \ingroup rpadc
# \ref RpADCGeometryConvertPreserveWinding is used to convert a geometry
# into an ADC support geometry while preserving the triangle strip
# winding order.
#
# \param geometry A pointer to the geometry
#
# \return TRUE on success, FALSE otherwise.
#
# \see RpADCGeometryConvertIgnoreWinding
# \see RpADCGeometryGetADCSupport
RwBool
def RpADCGeometryConvertPreserveWinding(geometry):
    adcData = RPADCGEOMETRYGETEXTDATA(geometry)
    adcRemoval: "rpADCRemovalStructure" = None
    RWAPIFUNCTION(RWSTRING("RpADCGeometryConvertPreserveWinding"))
    RWASSERT(None != geometry)

    # -- Test for Geometry convertion -----------------
    if adcData.adcFormatted == True:
        RWRETURN(True)
    # -- Clear struct and setup -----------------------
    adcRemoval.numVertices = 0
    adcRemoval.numOrigVertices = 0
    adcRemoval.preserveWinding = True

    # -- Number of indices AFTER degenerates removal --
    RpGeometryForAllMeshes( geometry, _rpADCCountVerticesAfterRemoval, adcRemoval )

    # -- ADC flag memory allocation -------------------
    adcData.adcBits = RwMalloc( len(RwInt8) * adcRemoval.numVertices, rwID_ADCPLUGIN | rwMEMHINTDUR_EVENT )
    RWASSERT(None != adcData.adcBits)

    # -- Clear ADC flag memory bloc to 0 --------------
    memset(adcData.adcBits, 0, len(RwInt8) *adcRemoval.numVertices)

    # #if (defined(ADCDEBUG)) /*-- Saving Ratio Information -*/
    if True:  # scoped block (python does not have those, so here is an if)
        nvtx = RpGeometryGetNumVertices(geometry)
        ntrig = RpGeometryGetNumTriangles(geometry)

        _rpADCLocalIReminder += adcRemoval.numOrigVertices
        _rpADCLocalICounter += adcRemoval.numVertices
        _rpADCLocalTCounter += ntrig
        _rpADCLocalVCounter += nvtx

        print("Num vertices  %d\n", nvtx)
        print("Num triangles %d\n", ntrig)
        print("Old to new indices is %d to %d, or %.2f percent\n", adcRemoval.numOrigVertices, adcRemoval.numVertices, ( 100.0 * ( adcRemoval.numOrigVertices / adcRemoval.numVertices) ) - 100.0 )
        print("Amount of duplication %.2f\n", (adcRemoval.numVertices / nvtx) )
    # #endif /* (defined(ADCDEBUG)) -------------------------*/

    # -- Degenerates removal and AADC bit setup -------
    adcRemoval.adcBits = adcData.adcBits
    RpGeometryForAllMeshes( geometry, _rpADCRemoveDegeneratesAndInsertADC, adcRemoval )

    # -- ADC flag process Terminated ------------------
    adcData.adcFormatted = True
    adcData.numBits = adcRemoval.numVertices
    RWRETURN(True)

#
# \ingroup rpadc
# \ref RpADCWorldSectorConvertIgnoreWinding is used to convert a sector
# into an ADC support sector while ignoring the triangle strips
# winding order.
#
# \param sector A pointer to the sector
#
# \return TRUE on success, FALSE otherwise.
#
# \see RpADCWorldSectorConvertPreserveWinding
# \see RpADCWorldSectorGetADCSupport
RwBool
def RpADCWorldSectorConvertIgnoreWinding(sector):
    adcData = RPADCSECTORGETEXTDATA(sector)
    adcRemoval: "rpADCRemovalStructure" = None
    RWAPIFUNCTION(RWSTRING("RpADCWorldSectorConvertIgnoreWinding"))
    RWASSERT(None != sector)

    # -- Test for Geometry convertion -----------------
    if adcData.adcFormatted == True:
        RWRETURN(True)
    # -- Clear struct and setup -----------------------
    adcRemoval.numVertices = 0
    adcRemoval.numOrigVertices = 0
    adcRemoval.preserveWinding = False

    # -- Number of indices AFTER degenerates removal --
    RpWorldSectorForAllMeshes( sector, _rpADCCountVerticesAfterRemoval, adcRemoval )

    # -- ADC flag memory allocation -------------------
    adcData.adcBits = RwMalloc( len(RwInt8) * adcRemoval.numVertices, rwID_ADCPLUGIN | rwMEMHINTDUR_EVENT )
    RWASSERT(None != adcData.adcBits)

    # -- Clear ADC flag memory bloc to 0 --------------
    memset(adcData.adcBits, 0, len(RwInt8) * adcRemoval.numVertices)

    # #if (defined(ADCDEBUG)) /*-- Saving Ratio Information -*/
    if True:  # scoped block (python does not have those, so here is an if)
        nvtx = RpWorldSectorGetNumVertices(sector)
        ntrig = RpWorldSectorGetNumTriangles(sector)

        _rpADCLocalIReminder += adcRemoval.numOrigVertices
        _rpADCLocalICounter += adcRemoval.numVertices
        _rpADCLocalTCounter += ntrig
        _rpADCLocalVCounter += nvtx

        print("Num vertices  %d\n", nvtx)
        print("Num triangles %d\n", ntrig)
        print("Old to new indices is %d to %d, or %.2f percent\n", adcRemoval.numOrigVertices, adcRemoval.numVertices, ( 100.0 * ( adcRemoval.numOrigVertices / adcRemoval.numVertices) ) - 100.0 )
        print("Amount of duplication %.2f\n", (adcRemoval.numVertices / nvtx) )
    # #endif /* (defined(ADCDEBUG)) -------------------------*/

    # -- Degenerates removal and AADC bit setup -------
    adcRemoval.adcBits = adcData.adcBits
    RpWorldSectorForAllMeshes( sector, _rpADCRemoveDegeneratesAndInsertADC, adcRemoval )

    # -- ADC flag process Terminated ------------------
    adcData.adcFormatted = True
    adcData.numBits = adcRemoval.numVertices
    RWRETURN(True)

#
# \ingroup rpadc
# \ref RpADCWorldSectorConvertPreserveWinding is used to convert a sector
# into an ADC support sector while preserving the triangle strips
# winding order.
#
# \param sector A pointer to the sector
#
# \return TRUE on success, FALSE otherwise.
#
# \see RpADCWorldSectorConvertIgnoreWinding
# \see RpADCWorldSectorGetADCSupport
RwBool
def RpADCWorldSectorConvertPreserveWinding(sector):
    adcData = RPADCSECTORGETEXTDATA(sector)
    adcRemoval: "rpADCRemovalStructure" = None
    RWAPIFUNCTION(RWSTRING("RpADCWorldSectorConvertPreserveWinding"))
    RWASSERT(None != sector)

    # -- Test for Geometry convertion -----------------
    if adcData.adcFormatted == True:
        RWRETURN(True)
    # -- Clear struct and setup -----------------------
    adcRemoval.numVertices = 0
    adcRemoval.numOrigVertices = 0
    adcRemoval.preserveWinding = True

    # -- Number of indices AFTER degenerates removal --
    RpWorldSectorForAllMeshes( sector, _rpADCCountVerticesAfterRemoval, adcRemoval )

    # -- ADC flag memory allocation -------------------
    adcData.adcBits = RwMalloc( len(RwInt8) * adcRemoval.numVertices, rwID_ADCPLUGIN | rwMEMHINTDUR_EVENT )
    RWASSERT(None != adcData.adcBits)

    # -- Clear ADC flag memory bloc to 0 --------------
    memset(adcData.adcBits, 0, len(RwInt8) * adcRemoval.numVertices)

    # #if (defined(ADCDEBUG)) /*-- Saving Ratio Information -*/
    if True:  # scoped block (python does not have those, so here is an if)
        nvtx = RpWorldSectorGetNumVertices(sector)
        ntrig = RpWorldSectorGetNumTriangles(sector)

        _rpADCLocalIReminder += adcRemoval.numOrigVertices
        _rpADCLocalICounter += adcRemoval.numVertices
        _rpADCLocalTCounter += ntrig
        _rpADCLocalVCounter += nvtx

        print("Num vertices  %d\n", nvtx)
        print("Num triangles %d\n", ntrig)
        print("Old to new indices is %d to %d, or %.2f percent\n", adcRemoval.numOrigVertices, adcRemoval.numVertices, ( 100.0 * ( adcRemoval.numOrigVertices / adcRemoval.numVertices) ) - 100.0 )
        print("Amount of duplication %.2f\n", (adcRemoval.numVertices / nvtx) )
    # #endif /* (defined(ADCDEBUG)) -------------------------*/

    # -- Degenerates removal and AADC bit setup -------
    adcRemoval.adcBits = adcData.adcBits
    RpWorldSectorForAllMeshes( sector, _rpADCRemoveDegeneratesAndInsertADC, adcRemoval )

    # -- ADC flag process Terminated ------------------
    adcData.adcFormatted = True
    adcData.numBits = adcRemoval.numVertices
    RWRETURN(True)

#
# \ingroup rpadc
# \ref RpADCGeometryGetADCSupport is used to test if a geometry
# is formated as an ADC flagged geometry.
#
# \param pGeom A pointer to the geometry
#
# \return A pointer to the ADC flag array if successfull. NULL otherwise
#
# \see RpADCGeometryConvertPreserveWinding
# \see RpADCGeometryConvertIgnoreWinding
RwInt8 *
def RpADCGeometryGetADCSupport(pGeom):
    bDone = (RPADCGEOMETRYGETEXTDATA(pGeom).adcFormatted)
    RWAPIFUNCTION(RWSTRING("RpADCGeometryGetADCSupport"))
    RWASSERT(None != pGeom)
    if bDone:
        RWRETURN(RPADCGEOMETRYGETEXTDATA(pGeom).adcBits)
    else:
        RWRETURN(None)

#
# \ingroup rpadc
# \ref RpADCWorldSectorGetADCSupport is used to test if a sector
# is formated as an ADC flagged sector.
#
# \param sector A pointer to the sector
#
# \return A pointer to the ADC flag array if successfull. NULL otherwise
#
# \see RpADCWorldSectorConvertPreserveWinding
# \see RpADCWorldSectorConvertIgnoreWinding
RwInt8 *
def RpADCWorldSectorGetADCSupport(sector):
    bDone = (RPADCSECTORGETEXTDATA(sector).adcFormatted)
    RWAPIFUNCTION(RWSTRING("RpADCWorldSectorGetADCSupport"))
    RWASSERT(None != sector)
    if bDone:
        RWRETURN(RPADCSECTORGETEXTDATA(sector).adcBits)
    else:
        RWRETURN(None)

#
# \ingroup rpadc
# \ref RpADCGetMeshCallback is used to get the callback the
# plugin calls on each mesh during the ADC converison process.
#
# \return A pointer to the per-mesh callback if it exists, NULL otherwise
#
# \see RpADCSetMeshCallback
# \see RpADCGeometryConvertPreserveWinding
# \see RpADCGeometryConvertIgnoreWinding
# \see RpADCWorldSectorConvertPreserveWinding
# \see RpADCWorldSectorConvertIgnoreWinding
RpADCMeshCallback
def RpADCGetMeshCallback():
    RWAPIFUNCTION(RWSTRING("RpADCGetMeshCallback"))
    RWRETURN(_rpADCMeshCallback)

#
# \ingroup rpadc
# \ref RpADCSetMeshCallback is used to set the callback the
# plugin calls on each mesh during the ADC converison process.
#
# \param callback A pointer to the callback
#
# \see RpADCGetMeshCallback
# \see RpADCGeometryConvertPreserveWinding
# \see RpADCGeometryConvertIgnoreWinding
# \see RpADCWorldSectorConvertPreserveWinding
# \see RpADCWorldSectorConvertIgnoreWinding
void
def RpADCSetMeshCallback(callback):
    RWAPIFUNCTION(RWSTRING("RpADCSetMeshCallback"))
    _rpADCMeshCallback = callback
    RWRETURNVOID()




# The following functions can be used for mass reconditioning.
# They will also generation some debugging output data about
# the quality of reconditioning.

# #if(defined(ADCDEBUG))

# ---------------------------------------------
# -- Clump for all Atomic Convertion CallBack -
# ---------------------------------------------
static RpAtomic *
_rpADCAtomicProcess(RpAtomic *pAtomic, void *pData)
    bWinding = pData
    geom = None

    RWFUNCTION(RWSTRING("_rpADCAtomicProcess"))
    RWASSERT(None != pAtomic)
    RWASSERT(None != pData)

    geom = RpAtomicGetGeometry(pAtomic)
    if bWinding:
        /*Preserve -= 1 winding order -= 1*/
        RpADCGeometryConvertPreserveWinding(geom)
    else:
        /*Ignore -= 1 winding order ----*/
        RpADCGeometryConvertIgnoreWinding(geom)
    RWRETURN(pAtomic)

# ---------------------------------------------
# -- World for all Sector Convertion CallBack -
# ---------------------------------------------
static RpWorldSector *
_rpADCWorldSectorProcess(RpWorldSector *sector, void *pData)
    bWinding = pData

    RWFUNCTION(RWSTRING("_rpADCWorldSectorProcess"))
    RWASSERT(None != sector)
    RWASSERT(None != pData)
    if RpWorldSectorGetNumTriangles(sector) != 0:
        if bWinding:
            /*Preserve -= 1 winding order -= 1*/
            RpADCWorldSectorConvertPreserveWinding(sector)
        else:
            /*Ignore -= 1 winding order ----*/
            RpADCWorldSectorConvertPreserveWinding(sector)
    RWRETURN(sector)

# ---------------------------------------------
# --  Clump ADC flag without winding order   --
# ---------------------------------------------
RwBool
_rpADCClumpConvertIgnoreWinding(RpClump *pClump)
    RWFUNCTION(RWSTRING("_rpADCClumpConvertIgnoreWinding"))
    RWASSERT(None != pClump)

    # #if (defined(ADCDEBUG))
    _rpADCLocalIReminder = 0
    _rpADCLocalICounter = 0
    _rpADCLocalTCounter = 0
    _rpADCLocalVCounter = 0
    _rpADCLocalFCounter = 0
    # #endif /* (defined(ADCDEBUG)) */

    RpClumpForAllAtomics(pClump, _rpADCAtomicProcess, False)

    # #if (defined(ADCDEBUG))
    print("-------------------------------\n")
    print("-    Clump Global Counters    -\n")
    print("-------------------------------\n")
    print("Num triangles %d\n", _rpADCLocalTCounter)
    print("Num Vertices %d\n", _rpADCLocalVCounter)
    print("Old Num Indices %d\n", _rpADCLocalIReminder)
    print("New Num Indices %d\n", _rpADCLocalICounter)
    print("Num ADC Indices %d\n", _rpADCLocalFCounter)
    print("Removal ratio %.2f percent\n", ( 100.0 * ( _rpADCLocalIReminder / _rpADCLocalICounter) ) - 100.0 )
    print("Amount of duplication %.2f\n", ( _rpADCLocalICounter / _rpADCLocalVCounter) )
    # #endif /* (defined(ADCDEBUG)) */

    RWRETURN(True)

# ---------------------------------------------
# --  Clump ADC flag with winding order      --
# ---------------------------------------------
RwBool
_rpADCClumpConvertPreserveWinding(RpClump *pClump)
    RWFUNCTION(RWSTRING("_rpADCClumpConvertPreserveWinding"))
    RWASSERT(None != pClump)

    # #if (defined(ADCDEBUG))
    _rpADCLocalIReminder = 0
    _rpADCLocalICounter = 0
    _rpADCLocalTCounter = 0
    _rpADCLocalVCounter = 0
    _rpADCLocalFCounter = 0
    # #endif /* (defined(ADCDEBUG)) */

    RpClumpForAllAtomics(pClump, _rpADCAtomicProcess, True)

    # #if (defined(ADCDEBUG))
    print("-------------------------------\n")
    print("-    Clump Global Counters    -\n")
    print("-------------------------------\n")
    print("Num triangles %d\n", _rpADCLocalTCounter)
    print("Num Vertices %d\n", _rpADCLocalVCounter)
    print("Old Num Indices %d\n", _rpADCLocalIReminder)
    print("New Num Indices %d\n", _rpADCLocalICounter)
    print("Num ADC Indices %d\n", _rpADCLocalFCounter)
    print("Removal ratio %.2f percent\n", ( 100.0 * ( _rpADCLocalIReminder / _rpADCLocalICounter) ) - 100.0 )
    print("Amount of duplication %.2f\n", ( _rpADCLocalICounter / _rpADCLocalVCounter) )
    # #endif /* (defined(ADCDEBUG)) */

    RWRETURN(True)

# ---------------------------------------------
# --  World ADC flag without winding order   --
# ---------------------------------------------
RwBool
_rpADCWorldConvertIgnoreWinding(RpWorld *pWorld)
    RWFUNCTION(RWSTRING("_rpADCWorldConvertIgnoreWinding"))
    RWASSERT(None != pWorld)

    # #if (defined(ADCDEBUG))
    _rpADCLocalIReminder = 0
    _rpADCLocalICounter = 0
    _rpADCLocalTCounter = 0
    _rpADCLocalVCounter = 0
    _rpADCLocalFCounter = 0
    # #endif /* (defined(ADCDEBUG)) */

    RpWorldForAllWorldSectors(pWorld, _rpADCWorldSectorProcess, False)

    # #if (defined(ADCDEBUG))
    print("-------------------------------\n")
    print("-    World Global Counters    -\n")
    print("-------------------------------\n")
    print("Num triangles %d\n", _rpADCLocalTCounter)
    print("Num Vertices %d\n", _rpADCLocalVCounter)
    print("Old Num Indices %d\n", _rpADCLocalIReminder)
    print("New Num Indices %d\n", _rpADCLocalICounter)
    print("Num ADC Indices %d\n", _rpADCLocalFCounter)
    print("Removal ratio %.2f percent\n", ( 100.0 * ( _rpADCLocalIReminder / _rpADCLocalICounter) ) - 100.0 )
    print("Amount of duplication %.2f\n", ( _rpADCLocalICounter / _rpADCLocalVCounter) )
    # #endif /* (defined(ADCDEBUG)) */

    RWRETURN(True)

# ---------------------------------------------
# --  World ADC flag with winding order      --
# ---------------------------------------------
RwBool
_rpADCWorldConvertPreserveWinding(RpWorld *pWorld)
    RWFUNCTION(RWSTRING("_rpADCWorldConvertPreserveWinding"))
    RWASSERT(None != pWorld)

    # #if (defined(ADCDEBUG))
    _rpADCLocalIReminder = 0
    _rpADCLocalICounter = 0
    _rpADCLocalTCounter = 0
    _rpADCLocalVCounter = 0
    _rpADCLocalFCounter = 0
    # #endif /* (defined(ADCDEBUG)) */

    RpWorldForAllWorldSectors(pWorld, _rpADCWorldSectorProcess, True)

    # #if (defined(ADCDEBUG))
    print("-------------------------------\n")
    print("-    World Global Counters    -\n")
    print("-------------------------------\n")
    print("Num triangles %d\n", _rpADCLocalTCounter)
    print("Num Vertices %d\n", _rpADCLocalVCounter)
    print("Old Num Indices %d\n", _rpADCLocalIReminder)
    print("New Num Indices %d\n", _rpADCLocalICounter)
    print("Num ADC Indices %d\n", _rpADCLocalFCounter)
    print("Removal ratio %.2f percent\n", ( 100.0 * ( _rpADCLocalIReminder / _rpADCLocalICounter) ) - 100.0 )
    print("Amount of duplication %.2f\n", ( _rpADCLocalICounter / _rpADCLocalVCounter) )
    # #endif /* (defined(ADCDEBUG)) */

    RWRETURN(True)

# #endif /* (defined(ADCDEBUG)) */

# INDENT-ON
