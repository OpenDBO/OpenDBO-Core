# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/babinwor.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/babinwor.c` (1993 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI

from basector import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)
from bamateri import *  # noqa: F403 (it is fine)
from bamatlst import *  # noqa: F403 (it is fine)
from babinwor import *  # noqa: F403 (it is fine)

#
# Local Types
# #if !(rwLIBRARYVERSION36002 < rwLIBRARYBASEVERSION)  (preprocessor? i barely know her)
rpPolygon = struct rpPolygon
@dataclass  # was a struct
class rpPolygon:
    self.matIndex: "RwUInt16" = None
    self.vertIndex = [None] * 3  # was RwUInt16[3]
# #endif /* !(rwLIBRARYVERSION36002 < rwLIBRARYBASEVERSION) */

#
# Local (Static) Prototypes

#
# Local Defines

RWSTREAMTYPE = lambda _type: None
( ( rwNASTREAM == (_type) ) ? "rwNASTREAM" : \ ( ( rwSTREAMFILE == (_type) ) ? "rwSTREAMFILE" : \ ( ( rwSTREAMFILENAME == (_type) ) ? "rwSTREAMFILENAME" : \ ( ( rwSTREAMMEMORY == (_type) ) ? "rwSTREAMMEMORY" : "Unknown" ) \ ) ) )

#
# World format (as stored in the binary stream):-
# 0xg000nngg, nn = num tex coords, gg = flags
# See also baworld.h: rpWORLDTEXCOORDSETS(_num)
#
# To determine number of texture coordinate sets, the 'num tex coords'
# field takes precedence, but if zero, we use the backward compatibility
# flags.
WorldFormatGetNumTexCoordSetsMacro = lambda _fmt: None
(((_fmt) & 0xff0000) ? (((_fmt) & 0xff0000)>>16) : \ (((_fmt) & rpGEOMETRYTEXTURED2) ? 2 : \ (((_fmt) & rpGEOMETRYTEXTURED) ? 1 : 0)))

WorldFormatGetFlagsMacro = lambda _fmt: ((_fmt) & 0xff

#
# Globals (across program)

#
# Local (static) Globals

binWorldModule: "RwModuleInfo" = None


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Rights support
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

lastSeenWorldRightsPluginId: "RwUInt32" = None
lastSeenWorldExtraData: "RwUInt32" = None

RwStream*
_rpReadWorldRights(RwStream *s, RwInt32 len, void *obj __RWUNUSED__, RwInt32 off __RWUNUSED__, RwInt32 size __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rpReadWorldRights"))

    RWASSERT((len == 4) or (len == 8))

    if not RwStreamReadInt32(s, (RwInt32*)&(lastSeenWorldRightsPluginId), len(RwInt32)):
        RWRETURN(None)
    if len == 8:
        if not RwStreamReadInt32(s, (RwInt32*)&(lastSeenWorldExtraData), len(RwInt32)):
            RWRETURN(None)
    RWRETURN(s)

RwStream*
_rpWriteWorldRights(RwStream *s, RwInt32 len __RWUNUSED__, const void *obj, RwInt32 off __RWUNUSED__, RwInt32 size __RWUNUSED__)
    wrl: "RpWorld" = None

    RWFUNCTION(RWSTRING("_rpWriteWorldRights"))
    RWASSERT(obj)

    wrl = obj
    RWASSERT(wrl.pipeline)
    RWASSERT(wrl.pipeline.pluginId)

    if not RwStreamWriteInt32(s, (RwInt32*)&(wrl.pipeline.pluginId), len(RwInt32)):
        RWRETURN(None)
    if not RwStreamWriteInt32(s, (RwInt32*)&(wrl.pipeline.pluginData), len(RwInt32)):
        RWRETURN(None)

    RWRETURN(s)

RwInt32
_rpSizeWorldRights(const void *obj, RwInt32 off __RWUNUSED__, RwInt32 size __RWUNUSED__)
    wrl: "RpWorld" = None

    RWFUNCTION(RWSTRING("_rpSizeWorldRights"))
    RWASSERT(obj)

    wrl = obj
    if (wrl.pipeline) and (wrl.pipeline.pluginId):
        RWRETURN(len(RwUInt32) * 2)
    else:
        RWRETURN(0)

lastSeenSectRightsPluginId: "RwUInt32" = None
lastSeenSectExtraData: "RwUInt32" = None

RwStream*
_rpReadSectRights(RwStream *s, RwInt32 len, void *obj __RWUNUSED__, RwInt32 off __RWUNUSED__, RwInt32 size __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rpReadSectRights"))

    RWASSERT((len == 4) or (len == 8))

    if not RwStreamReadInt32(s, (RwInt32*)&(lastSeenSectRightsPluginId), len(RwInt32)):
        RWRETURN(None)
    if len == 8:
        if not RwStreamReadInt32(s, (RwInt32*)&(lastSeenSectExtraData), len(RwInt32)):
            RWRETURN(None)
    RWRETURN(s)

RwStream*
_rpWriteSectRights(RwStream *s, RwInt32 len __RWUNUSED__, const void *obj, RwInt32 off __RWUNUSED__, RwInt32 size __RWUNUSED__)
    sect: "RpWorldSector" = None

    RWFUNCTION(RWSTRING("_rpWriteSectRights"))
    RWASSERT(obj)

    sect = obj
    RWASSERT(sect.pipeline)
    RWASSERT(sect.pipeline.pluginId)

    if not RwStreamWriteInt32(s, (RwInt32*)&(sect.pipeline.pluginId), len(RwInt32)):
        RWRETURN(None)
    if not RwStreamWriteInt32(s, (RwInt32*)&(sect.pipeline.pluginData), len(RwInt32)):
        RWRETURN(None)

    RWRETURN(s)

RwInt32
_rpSizeSectRights(const void *obj, RwInt32 off __RWUNUSED__, RwInt32 size __RWUNUSED__)
    sect: "RpWorldSector" = None

    RWFUNCTION(RWSTRING("_rpSizeSectRights"))
    RWASSERT(obj)

    sect = obj
    if (sect.pipeline) and (sect.pipeline.pluginId):
        RWRETURN(len(RwUInt32) * 2)
    else:
        RWRETURN(0)

#
# Functions

#
# WorldSectorStreamGetSizeActual
#
# On entry   : world sector
# On exit    : size of world sector actual (without extension chunks)

RwUInt32: "static" = None
def WorldSectorStreamGetSizeActual(worldSector, world, flags):
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("WorldSectorStreamGetSizeActual"))
    RWASSERT(worldSector)

    # Structure header
    size = len(_rpWorldSector)

    if not (rpWORLDNATIVE & RpWorldGetFlags(world)):
        # Vertices
        size += len(RwV3d) * worldSector.numVertices

        # Normals
        if flags & rpWORLDNORMALS:
            size += len(RpVertexNormal) * worldSector.numVertices

        # PreLitLums
        if flags & rpWORLDPRELIT:
            size += len(RwRGBA) * worldSector.numVertices

        # Texture coordinates  - written as floats
        size += len(RwTexCoords) * worldSector.numVertices
        * world.numTexCoordSets

        # Polygons
        size += len(RpTriangle) * worldSector.numTriangles

    RWRETURN(size)

#
# WorldSectorStreamGetSize
#
# On entry   :
# On exit    : Size of Binary worldSector

RwUInt32: "static" = None
def WorldSectorStreamGetSize(worldSector, world, flags):
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("WorldSectorStreamGetSize"))
    RWASSERT(worldSector)

    size = WorldSectorStreamGetSizeActual(worldSector, world, flags) + rwCHUNKHEADERSIZE

    # Plugin data size
    size +=
    rwPluginRegistryGetSize(sectorTKList, worldSector) + rwCHUNKHEADERSIZE

    RWRETURN(size)

#
# WorldSectorStreamWrite
#
# On entry   : Stream to write to
# On exit    :

static const RpWorldSector *
def WorldSectorStreamWrite(worldSector, stream, world, flags):
    as: "_rpWorldSector" = None

    RWFUNCTION(RWSTRING("WorldSectorStreamWrite"))
    RWASSERT(worldSector)
    RWASSERT(stream)

    # 2005.1.28	gemani
    memset(as, 0, len(_rpWorldSector))

    if not RwStreamWriteChunkHeader(stream, rwID_ATOMICSECT, WorldSectorStreamGetSize (worldSector, world, flags)):
        RWRETURN(None)

    # wrap structured data
    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, WorldSectorStreamGetSizeActual (worldSector, world, flags)):
        RWRETURN(None)

    # Fill it - don't forget fancy way of assigning floats
    as.matListWindowBase = worldSector.matListWindowBase
    as.numTriangles = worldSector.numTriangles
    as.numVertices = worldSector.numVertices
    RwV3dAssign(as.inf, worldSector.tightBoundingBox.inf)
    RwV3dAssign(as.sup, worldSector.tightBoundingBox.sup)

    # 'Loose' bounding boxes not saved. They are dynamically generated
    # on load.

    as.unused = False

    # Convert it
    RwMemRealToFloat32(as.inf, len(as.inf))
    RwMemRealToFloat32(as.sup, len(as.sup))
    RwMemLittleEndian32(as, len(as))

    # Write it
    if not RwStreamWrite(stream, as, len(as)):
        RWRETURN(None)

    if not (rpWORLDNATIVE & RpWorldGetFlags(world)):
        if worldSector.numVertices:
            vertexSize = len(RwV3d) * worldSector.numVertices

            # Write off vertices - we always have these
            # Don't forget they are reals - they need converting
            if not RwStreamWriteReal(stream, worldSector.vertices, vertexSize):
                RWRETURN(None)

            # Write off normals - conditional on whether the world has these
            if flags & rpWORLDNORMALS:
                normalSize = len(RpVertexNormal) *
                worldSector.numVertices

                # These are made of chars - don't need converting
                if not RwStreamWrite(stream, worldSector.normals, normalSize):
                    RWRETURN(None)

            # Write off prelighting info -
            # conditional on whether the world has these
            if flags & rpWORLDPRELIT:
                preLitLumSize = len(RwRGBA) *
                worldSector.numVertices

                # Effectively RwUint8 []
                if not RwStreamWrite(stream, worldSector.preLitLum, preLitLumSize):
                    RWRETURN(None)

            # Write off vertex texture coordinates
            # - conditional on whether the world has these
            if world.numTexCoordSets > 0:
                i: "RwInt32" = None
                vertexTexCoordSize: "RwInt32" = None

                vertexTexCoordSize = len(RwTexCoords) *
                worldSector.numVertices

                for i in range(0, world.numTexCoordSets):
                    RWASSERT(worldSector.texCoords[i])

                    if not RwStreamWriteReal(stream, worldSector.texCoords[i], vertexTexCoordSize):
                        RWRETURN(None)

        # Write off triangles
        if worldSector.numTriangles:
            triangleSize = len(RpTriangle) * worldSector.numTriangles

            # Write off triangles - we always have these
            # RpTriangle's consist of an array of 3 RwUInt16's and a RwUInt16
            if not RwStreamWriteInt16(stream, worldSector.triangles, triangleSize):
                RWRETURN(None)

    # write out the plugin info
    if not rwPluginRegistryWriteDataChunks(sectorTKList, stream, worldSector):
        # Failed to read extension data
        RWRETURN(None)

    RWRETURN(worldSector)

#
# BinaryWorldMalloc
#
# This selects whether to draw memory form a malloc pool,
# or to RwMalloc some memory
#
# On entry   : Address binary world memory pointer, size of memory to allocate
# On exit    : Pointer to memory allocated

static void *
def BinaryWorldMalloc(binaryWorldMallocAddr, size):
    pMemory: "void" = None

    RWFUNCTION(RWSTRING("BinaryWorldMalloc"))

    # We should allocate from the pool of pre-allocated memory
    pMemory = (*binaryWorldMallocAddr)
    *binaryWorldMallocAddr += size

    RWRETURN(pMemory)

# #ifdef RWDEBUG

static const RpWorldSector *
def WorldSectorIsCorrectlySorted(sector, result):
    # For PowerPipe, we need to check that the data is in a valid arrangement.
    # A valid arrangement is such that for each mesh (group of triangles
    # referencing the same material) in the object, the vertices that its
    # triangles reference are in a contiguous block, disjoint with all such
    # blocks for other meshes in the object.
    # This test calculates the min/max indices for each mesh and then sums up
    # (1 + maxIndex - minIndex) for all meshes. This should be equal to
    # the total number of vertices if the data is arranged correctly.
    RWFUNCTION(RWSTRING("WorldSectorIsCorrectlySorted"))
    RWASSERT(sector != None)

    if sector != None:
        @dataclass  # was a struct
        class MatIndexBounds:
            self.minIndex: "RwUInt16" = None
            self.maxIndex: "RwUInt16" = None
        struct MatIndexBounds *matIndexBounds
        sumOfMeshVertIndexRanges: "RwInt32" = None
        vertIndex: "RwUInt16" = None
        matIndex: "RwInt16" = None
        RwInt32 i, j
        bytes: "RwUInt32" = None
        numMaterials: "RwInt32" = None
        world: "RpWorld" = None

        world = RpWorldSectorGetWorld(sector)
        RWASSERT(world)

        numMaterials = RpWorldGetNumMaterials(world)
        if numMaterials <= 1:
            *result = True
            RWRETURN(sector)

        bytes = numMaterials * len(struct MatIndexBounds)

        matIndexBounds = (struct MatIndexBounds *) RwMalloc(bytes, rwMEMHINTDUR_FUNCTION | rwID_BINWORLDMODULE)

        if None == matIndexBounds:
            RWERROR((E_RW_NOMEM, (bytes)))
            RWRETURN(None)

        for i in range(0, numMaterials):
            matIndexBounds[i].minIndex = 65535
            matIndexBounds[i].maxIndex = 0

        for i in range(0, sector.numTriangles):
            matIndex = (sector.triangles)[i].matIndex
            RWASSERT(matIndex < numMaterials)
            for j in range(0, 3):
                vertIndex = (sector.triangles)[i].vertIndex[j]
                if vertIndex > matIndexBounds[matIndex].maxIndex:
                    matIndexBounds[matIndex].maxIndex = vertIndex
                if vertIndex < matIndexBounds[matIndex].minIndex:
                    matIndexBounds[matIndex].minIndex = vertIndex

        # Is this geometry arranged ok?
        sumOfMeshVertIndexRanges = 0
        for i in range(0, numMaterials):
            sumOfMeshVertIndexRanges += 1 + matIndexBounds[i].maxIndex -
            matIndexBounds[i].minIndex

        RwFree(matIndexBounds)

        if sumOfMeshVertIndexRanges > sector.numVertices:
            # Some meshes' ranges must overlap
            *result = False
            RWRETURN(sector)
        else:
            # This geometry is correctly sorted for rendering by PowerPipe
            *result = True
            RWRETURN(sector)
    else:
        RWRETURN(None)

# #endif /* RWDEBUG */


#
# WorldSectorStreamRead
#
# On entry   : Stream to read from
# On exit    : worldSector created
static RpWorldSector *
def WorldSectorStreamRead(stream, binaryWorldMallocAddr, world, flags):
    worldSector: "RpWorldSector" = None
    as: "_rpWorldSector" = None
    version: "RwUInt32" = None
    i: "RwInt32" = None
    result: "RwBool" = None

    RWFUNCTION(RWSTRING("WorldSectorStreamRead"))
    RWASSERT(stream)

    result = True

    if not RwStreamFindChunk(stream, rwID_STRUCT, None, version):
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    # Read it
    if RwStreamRead(stream, as, len(as)) != len(as):
        RWRETURN(None)

    # Convert it
    RwMemNative32(as, len(as))
    RwMemFloat32ToReal(as.inf, len(as.inf))
    RwMemFloat32ToReal(as.sup, len(as.sup))

    # Grab some memory
    worldSector = (RpWorldSector *)
    BinaryWorldMalloc(binaryWorldMallocAddr, sectorTKList.sizeOfStruct)
    if not worldSector:
        RWERROR((E_RW_NOMEM, (sectorTKList.sizeOfStruct)))
        RWRETURN(None)

    # Copy over values
    worldSector.type = rwSECTORATOMIC
    worldSector.tightBoundingBox.inf = as.inf
    worldSector.tightBoundingBox.sup = as.sup

    # The 'Loose' bounding boxes are dynamically generated
    # from the BSP planes at a later stage.

    worldSector.matListWindowBase = as.matListWindowBase
    worldSector.numTriangles = as.numTriangles
    worldSector.numVertices = as.numVertices
    worldSector.triangles = None
    worldSector.vertices = None
    worldSector.preLitLum = None
    worldSector.normals = None
    memset(worldSector.texCoords, 0, len(RwTexCoords *) * rwMAXTEXTURECOORDS)
    worldSector.pipeline = None

    # Not instanced !!!
    worldSector.repEntry = None
    worldSector.mesh = None

    # Set so it contains nothing
    rwLinkListInitialize(worldSector.collAtomicsInWorldSector)
    rwLinkListInitialize(worldSector.lightsInWorldSector)

    if not (rpWORLDNATIVE & RpWorldGetFlags(world)):
        if as.numVertices:
            vertexSize = len(RwV3d) * as.numVertices

            # Memory allocation draws from the pre-allocated pool, or RwMallocs
            # a separate buffer as necessary
            worldSector.vertices = (RwV3d *)
            BinaryWorldMalloc(binaryWorldMallocAddr, vertexSize)
            if not worldSector.vertices:
                # Deallocation is performed in one block when we return
                RWERROR((E_RW_NOMEM, vertexSize))
                result = False

            # Read off vertices
            # Don't forget they are reals, so need converting
            if result and (not RwStreamReadReal(stream, worldSector.vertices, vertexSize)):
                # Deallocation is performed in one block when we return
                result = False

            if result and (flags & rpWORLDNORMALS):
                RwInt32 normalSize =

                len(RpVertexNormal) * as.numVertices

                worldSector.normals = (RpVertexNormal *)
                BinaryWorldMalloc(binaryWorldMallocAddr, normalSize)
                if not worldSector.normals:
                    # Deallocation is performed in one block when we return
                    RWERROR((E_RW_NOMEM, normalSize))
                    result = False

                # These are made of chars - don't need converting
                if result and (RwStreamRead(stream, worldSector.normals, normalSize) != normalSize):
                    # Deallocation is performed in one block when we return
                    result = False

            # Read off Prelighting info
            # - conditional on whether the world has these
            if result and (flags & rpWORLDPRELIT):
                RwInt32 preLitLumSize =

                len(RwRGBA) * as.numVertices

                worldSector.preLitLum = (RwRGBA *)
                BinaryWorldMalloc(binaryWorldMallocAddr, preLitLumSize)
                if not worldSector.preLitLum:
                    # Deallocation is performed in one block when we return
                    RWERROR((E_RW_NOMEM, preLitLumSize))
                    result = False

                if result and (not RwStreamRead (stream, worldSector.preLitLum, preLitLumSize)):
                    # Deallocation is performed in one block when we return
                    result = False

            # Read off vertex texture cooords
            # - conditional on whether the world has these
            if result and (world.numTexCoordSets > 0):
                texCoordSize: "RwInt32" = None

                texCoordSize = len(RwTexCoords) * worldSector.numVertices

                for i in range(0, world.numTexCoordSets):
                    worldSector.texCoords[i] = (RwTexCoords *)
                    BinaryWorldMalloc(binaryWorldMallocAddr, texCoordSize)
                    if result and (not worldSector.texCoords[i]):
                        # Deallocation is performed in one block when we return
                        RWERROR((E_RW_NOMEM, texCoordSize))
                        result = False
                        break

                    if result and (not RwStreamReadReal(stream, worldSector.texCoords[i], texCoordSize)):
                        # Deallocation is performed in one block when we return
                        result = False
                        break

        if result and as.numTriangles:
            triangleSize = len(RpTriangle) * as.numTriangles

            # Allocate all the memory first
            worldSector.triangles = (RpTriangle *)
            BinaryWorldMalloc(binaryWorldMallocAddr, triangleSize)
            if not worldSector.triangles:
                # Deallocation is performed in one block when we return
                RWERROR((E_RW_NOMEM, triangleSize))
                result = False

            # Read off triangles
            if result and (not RwStreamReadInt16(stream, worldSector.triangles, triangleSize)):
                # Deallocation is performed in one block when we return
                result = False

            if result and (version < rwLIBRARYVERSION36002):
                for i in range(0, as.numTriangles):
                    poly: "rpPolygon" = None

                    poly = *((rpPolygon *)&worldSector.triangles[i])

                    worldSector.triangles[i].vertIndex[0] = poly.vertIndex[0]
                    worldSector.triangles[i].vertIndex[1] = poly.vertIndex[1]
                    worldSector.triangles[i].vertIndex[2] = poly.vertIndex[2]
                    worldSector.triangles[i].matIndex = poly.matIndex

            # #ifdef RWDEBUG
            #
            # For PowerPipe we have to do more work. We need to get vertices
            # sorted by material and duplicated at material boundaries.
            # Inform the app if this has not been done.
            if result:
                b: "RwBool" = None

                if WorldSectorIsCorrectlySorted(worldSector, b) == None:
                    # Out of memory most probably

                    result = False

                if result and (b == False):
                    RWMESSAGE((RWSTRING ("Warning: World sector is in an invalid format for ") RWSTRING("RxPipeline rendering. There may be visible artifacts ") RWSTRING("and/or decreased performance.")))
            # #endif /* RWDEBUG */

    # Call the constructor as late as we can
    if result:
        rwPluginRegistryInitObject(sectorTKList, worldSector)

        lastSeenSectRightsPluginId = 0
        lastSeenSectExtraData = 0

        # Read in the plugin info
        if result and (not rwPluginRegistryReadDataChunks(sectorTKList, stream, worldSector)):
            # Failed to read extension data
            result = False

        if result and (lastSeenSectRightsPluginId):
            # Silently ignore errors if any
            _rwPluginRegistryInvokeRights(sectorTKList, lastSeenSectRightsPluginId, worldSector, lastSeenSectExtraData)

    # Was there an error ?
    if result == False:
        # #ifdef RWDEBUG
        # Place validation code to avoid incorrect assertions during plugin destroy.
        _rwPluginRegistryPlaceValidationCodes(sectorTKList, worldSector)
        # #endif

        if rwObjectTestPrivateFlags(world, rpWORLDSINGLEMALLOC):
            _rpWorldSectorDeinstanceAll(worldSector)
        else:
            _rpWorldSectorDestroyRecurse(worldSector)

        RWRETURN(None)

    RWRETURN(worldSector)

#
# PlaneSectorStreamGetSize
#
# On entry   :
# On exit    : Size of Binary PlaneSector

RwUInt32: "static" = None
def PlaneSectorStreamGetSize(planeSector, world, flags):
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("PlaneSectorStreamGetSize"))
    RWASSERT(planeSector)

    size = len(_rpPlaneSector) + rwCHUNKHEADERSIZE

    # Left side first
    if planeSector.leftSubTree.type < 0:
        # Atomic sector
        size += WorldSectorStreamGetSize(planeSector.leftSubTree, world, flags) + rwCHUNKHEADERSIZE
    else:
        # Plane sector - recurse
        size += PlaneSectorStreamGetSize(planeSector.leftSubTree, world, flags) + rwCHUNKHEADERSIZE

    # Right side next
    if planeSector.rightSubTree.type < 0:
        # Atomic sector
        size += WorldSectorStreamGetSize(planeSector.rightSubTree, world, flags) + rwCHUNKHEADERSIZE
    else:
        # Plane sector - recurse
        size += PlaneSectorStreamGetSize(planeSector.rightSubTree, world, flags) + rwCHUNKHEADERSIZE
    RWRETURN(size)

#
# PlaneSectorStreamWrite
#
# On entry   : Stream to write to
# On exit    :
static const RpPlaneSector *
def PlaneSectorStreamWrite(planeSector, stream, world, flags):
    ps: "_rpPlaneSector" = None

    RWFUNCTION(RWSTRING("PlaneSectorStreamWrite"))
    RWASSERT(planeSector)
    RWASSERT(stream)

    if not RwStreamWriteChunkHeader(stream, rwID_PLANESECT, PlaneSectorStreamGetSize (planeSector, world, flags)):
        RWRETURN(None)

    # wrap structured data
    if not RwStreamWriteChunkHeader (stream, rwID_STRUCT, len(_rpPlaneSector)):
        RWRETURN(None)

    # Fill it in
    ps.type = planeSector.type
    ps.value = planeSector.value
    ps.leftIsWorldSector = ((planeSector.leftSubTree).type < 0)
    ps.rightIsWorldSector = ((planeSector.rightSubTree).type < 0)
    ps.leftValue = planeSector.leftValue
    ps.rightValue = planeSector.rightValue

    # Convert it
    RwMemRealToFloat32(ps.value, len(ps.value))
    RwMemRealToFloat32(ps.leftValue, len(ps.leftValue))
    RwMemRealToFloat32(ps.rightValue, len(ps.rightValue))
    RwMemLittleEndian32(ps, len(ps))

    # And write it
    if not RwStreamWrite(stream, ps, len(ps)):
        RWRETURN(None)

    # Left first
    if planeSector.leftSubTree.type < 0:
        # Atomic
        if not WorldSectorStreamWrite(planeSector.leftSubTree, stream, world, flags):
            RWRETURN(None)
    else:
        # Plane
        if not PlaneSectorStreamWrite(planeSector.leftSubTree, stream, world, flags):
            RWRETURN(None)

    # Right second
    if planeSector.rightSubTree.type < 0:
        # Atomic

        if not WorldSectorStreamWrite(planeSector.rightSubTree, stream, world, flags):
            RWRETURN(None)
    else:
        # Plane
        if not PlaneSectorStreamWrite(planeSector.rightSubTree, stream, world, flags):
            RWRETURN(None)

    RWRETURN(planeSector)

#
# PlaneSectorStreamRead
#
# On entry   : Stream to read from
# On exit    : PlaneSector created
static RpPlaneSector *
def PlaneSectorStreamRead(stream, binaryWorldMallocAddr, world, flags):
    planeSector: "RpPlaneSector" = None
    ps: "_rpPlaneSector" = None
    RwUInt32 size, version
    result: "RwBool" = None

    RWFUNCTION(RWSTRING("PlaneSectorStreamRead"))
    RWASSERT(stream)

    result = True

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    # The size read from the stream is the size stored,
    # no question about it

    # Read it
    RWASSERT(size <= len(ps))
    memset(ps, 0, len(ps))
    if RwStreamRead(stream, ps, size) != size:
        RWRETURN(None)

    # Convert it
    RwMemNative32(ps, len(ps))
    RwMemFloat32ToReal(ps.value, len(ps.value))
    RwMemFloat32ToReal(ps.leftValue, len(ps.leftValue))
    RwMemFloat32ToReal(ps.rightValue, len(ps.rightValue))

    planeSector = (RpPlaneSector *)
    BinaryWorldMalloc(binaryWorldMallocAddr, len(RpPlaneSector))
    if not planeSector:
        RWERROR((E_RW_NOMEM, (len(RpPlaneSector))))
        RWRETURN(None)

    # Use contents
    planeSector.type = ps.type
    planeSector.value = ps.value
    if flags & rpWORLDSECTORSOVERLAP:
        planeSector.leftValue = ps.leftValue
        planeSector.rightValue = ps.rightValue
    else:
        planeSector.leftValue = ps.value
        planeSector.rightValue = ps.value

    # Left
    if ps.leftIsWorldSector:
        if not RwStreamFindChunk(stream, rwID_ATOMICSECT, None, version):
            # Deallocation is performed in one block when we return
            result = False

        if result and ((version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION)):
            RWERROR((E_RW_BADVERSION))
            result = False

        if result and (not (planeSector.leftSubTree = WorldSectorStreamRead(stream, binaryWorldMallocAddr, world, flags))):
            # Deallocation is performed in one block when we return
            result = False
    else:
        if not RwStreamFindChunk(stream, rwID_PLANESECT, None, version):
            # Deallocation is performed in one block when we return
            result = False

        if result and ((version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION)):
            RWERROR((E_RW_BADVERSION))
            result = False

        if result and (not (planeSector.leftSubTree = PlaneSectorStreamRead(stream, binaryWorldMallocAddr, world, flags))):
            # Deallocation is performed in one block when we return
            result = False

    # Right
    if result:
        if ps.rightIsWorldSector:
            if not RwStreamFindChunk(stream, rwID_ATOMICSECT, None, version):
                # Deallocation is performed in one block when we return
                result = False

            if result and ((version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION)):
                RWERROR((E_RW_BADVERSION))
                result = False

            if result and (not (planeSector.rightSubTree = WorldSectorStreamRead(stream, binaryWorldMallocAddr, world, flags))):
                # Deallocation is performed in one block when we return
                result = False
        else:
            if not RwStreamFindChunk(stream, rwID_PLANESECT, None, version):
                # Deallocation is performed in one block when we return
                result = False

            if result and ((version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION)):
                RWERROR((E_RW_BADVERSION))
                result = False

            if result and (not (planeSector.rightSubTree = PlaneSectorStreamRead(stream, binaryWorldMallocAddr, world, flags))):
                # Deallocation is performed in one block when we return
                result = False

    # Was there an error ?
    if result == False:
        if planeSector.leftSubTree:
            if rwObjectTestPrivateFlags(world, rpWORLDSINGLEMALLOC):
                _rpWorldSectorDeinstanceAll(planeSector.leftSubTree)
            else:
                _rpWorldSectorDestroyRecurse(planeSector.leftSubTree)

            planeSector.leftSubTree = None

        RWRETURN(None)

    RWRETURN(planeSector)


#
# WorldFindSize
#
# Finds the block size to hold the whole world
#
# On entry   : World, pointer to numbers to receive various stats
# On exit    : Size of the world in bytes

void: "static" = None
def WorldFindSize(world, numTriangles, numVertices, numPlaneSectors, numWorldSectors):
    nStack = 0
    spaStack = [None] * rpWORLDMAXBSPDEPTH  # was RpSector[rpWORLDMAXBSPDEPTH]
    spSect = world.rootSector

    RWFUNCTION(RWSTRING("WorldFindSize"))
    RWASSERT(world)
    RWASSERTISTYPE(world, rpWORLD)

    *numTriangles = 0
    *numVertices = 0
    *numPlaneSectors = 0
    *numWorldSectors = 0

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if spSect.type < 0:
            # Atomic sector
            worldSector = spSect

            # One more world sector
            ++(*numWorldSectors)

            # Add on the vertices and triangles
            (*numTriangles) += worldSector.numTriangles
            (*numVertices) += worldSector.numVertices

            # Try next
            spSect = spaStack[nStack -= 1]
        else:
            pspPlane = spSect

            # One more plane sector
            ++(*numPlaneSectors)

            # Go left, stack right
            spSect = pspPlane.leftSubTree
            spaStack[nStack += 1] = pspPlane.rightSubTree
    while nStack >= 0:

        RWRETURNVOID()

#
# \ingroup rpworldsub
# \ref RpWorldStreamGetSize is used to  determine the size in bytes
# of the binary representation of the given world. Only static objects in
# the world are included. This is used in
# the binary chunk header to indicate the size of the chunk. The size does
# not include the size of the chunk header.
#
# The world plugin must be attached before using this function.
#
# \param world  Pointer to the world.
#
# \return Returns a RwUInt32 value equal to the chunk size of
# the specified world in bytes if successful or zero if there is an error.
#
# \see RpWorldStreamRead
# \see RpWorldStreamWrite
# \see RpWorldPluginAttach
#
RwUInt32
def RpWorldStreamGetSize(world):
    size: "RwUInt32" = None
    flags: "RwUInt32" = None
    RWAPIFUNCTION(RWSTRING("RpWorldStreamGetSize"))

    RWASSERT(binWorldModule.numInstances)
    RWASSERT(world)
    RWASSERTISTYPE(world, rpWORLD)

    flags = RpWorldGetFlags(world)
    size = len(_rpWorld) + rwCHUNKHEADERSIZE

    # Size of material list
    size += _rpMaterialListStreamGetSize(world.matList) + rwCHUNKHEADERSIZE

    if world.rootSector.type < 0:
        # Atomic sector

        size += WorldSectorStreamGetSize(world.rootSector, world, flags) + rwCHUNKHEADERSIZE
    else:
        # Plane sector

        size += PlaneSectorStreamGetSize(world.rootSector, world, flags) + rwCHUNKHEADERSIZE

    # Plugin data size
    size +=
    (rwPluginRegistryGetSize(worldTKList, world) + rwCHUNKHEADERSIZE)

    RWRETURN(size)

#
# \ingroup rpworldsub
# \ref RpWorldStreamWrite is used to write the specified world to the
# given binary stream. Only those parts of the world contained in static
# objects are written to the stream. Note that the stream must be opened
# prior to this function call.
#
# The world plugin must be attached before using this function.
#
# For example:
# \code
# RwStream *streamOut;
# RpWorld *worldOut;
#
# // Write object
#
# streamOut = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMWRITE, "world.rws");
#
# RpWorldStreamWrite(worldOut, streamOut);
#
# RwStreamClose(streamOut, NULL);
# \endcode
#
# \param world  Pointer to the world.
# \param stream  Pointer to the stream.
#
# \return Returns pointer to the specified world if successful or NULL if
# there is an error.
#
# \see RpWorldStreamRead
# \see RpWorldStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
# \see RpWorldPluginAttach
#
const RpWorld *
def RpWorldStreamWrite(world, stream):
    w: "_rpWorld" = None
    RwInt32 numTriangles, numVertices
    RwInt32 numPlaneSectors, numWorldSectors
    flags: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpWorldStreamWrite"))

    RWASSERT(binWorldModule.numInstances)
    RWASSERT(world)
    RWASSERTISTYPE(world, rpWORLD)
    RWASSERT(stream)

    flags = RpWorldGetFlags(world)

    if not RwStreamWriteChunkHeader(stream, rwID_WORLD, RpWorldStreamGetSize(world)):
        RWRETURN(None)

    # wrap structured data
    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, len(_rpWorld)):
        RWRETURN(None)

    # Find out how big the world is
    WorldFindSize(world, numTriangles, numVertices, numPlaneSectors, numWorldSectors)

    # Verify texture flags
    RWASSERT((world.numTexCoordSets == 1) == ((flags & rpWORLDTEXTURED) > 0))
    RWASSERT((world.numTexCoordSets > 1) == ((flags & rpWORLDTEXTURED2) > 0))

    # Fill it
    w.format = flags
    | rpWORLDTEXCOORDSETS(world.numTexCoordSets)
    | rpWORLDSECTORSOVERLAP
    w.rootIsWorldSector = (world.rootSector.type < 0)
    RwV3dScale(w.invWorldOrigin, world.worldOrigin, (-1.0))

    w.numVertices = numVertices
    w.numTriangles = numTriangles
    w.numPlaneSectors = numPlaneSectors
    w.numWorldSectors = numWorldSectors
    w.colSectorSize = 0
    /* unused but retain to keep same struct size */
    w.boundingBox = world.boundingBox

    # Convert it
    RwMemRealToFloat32(w.invWorldOrigin, len(w.invWorldOrigin))
    RwMemRealToFloat32(w.boundingBox, len(w.boundingBox))
    RwMemLittleEndian32(w, len(w))

    # Write it
    if not RwStreamWrite(stream, w, len(w)):
        RWRETURN(None)

    # Write out all the materials
    if not _rpMaterialListStreamWrite(world.matList, stream):
        RWRETURN(None)

    # Check what sector type to write
    if world.rootSector.type < 0:
        # Atomic sector
        if not WorldSectorStreamWrite (world.rootSector, stream, world, flags):
            RWRETURN(None)
    else:
        # Plane sector
        if not PlaneSectorStreamWrite (world.rootSector, stream, world, flags):
            RWRETURN(None)

    # write out the plugin info
    if not rwPluginRegistryWriteDataChunks(worldTKList, stream, world):
        # Failed to read extension data
        RWRETURN(None)

    RWRETURN(world)

#
# \ingroup rpworldsub
# \ref RpWorldStreamRead is used to read a world from the specified
# binary stream. Note that prior to this function call a binary world chunk
# must be found in the stream using the \ref RwStreamFindChunk API function.
# Note also that the world created by this function only contains static
# objects.
#
# The world plugin must be attached before using this function.
#
# The sequence to locate and read a world from a binary stream is
# as follows:
# \code
# RwStream *stream;
# RpWorld *newWorld;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_WORLD, NULL, NULL) )
# {
# newWorld = RpWorldStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
# \param stream  Pointer to the stream.
#
# \return Returns pointer to the world if successful or NULL if
# there is an error.
#
# \see RpWorldStreamWrite
# \see RpWorldStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
# \see RpWorldPluginAttach
#
RpWorld *
def RpWorldStreamRead(stream):
    world: "RpWorld" = None
    w: "_rpWorld" = None
    i: "RwInt32" = None
    binaryWorldMallocAddr: "RwUInt8" = None
    worldSize: "RwInt32" = None
    RwUInt32 size, worldVersion, version
    flags: "RwInt32" = None
    numTexCoordSets: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpWorldStreamRead"))

    RWASSERT(binWorldModule.numInstances)
    RWASSERT(stream)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, worldVersion):
        RWRETURN(None)

    if (worldVersion < rwLIBRARYBASEVERSION) or (worldVersion > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    memset(w, 0, len(w))

    # Read it
    # For pre-34003 binaries, this does not include the bounding box,
    # which must be calculated later
    if RwStreamRead(stream, w, size) != size:
        RWRETURN(None)

    if w.colSectorSize > 0:
        RWERROR((E_RW_BADVERSION))
        RWMESSAGE((RWSTRING( "The BSP has not been exported since RW3.03, and contains ") RWSTRING("collision data that is incompatible with the current version." )))
        RWRETURN(None)

    # Convert it
    RwMemNative32(w, len(w))
    RwMemFloat32ToReal(w.boundingBox, len(w.boundingBox))
    RwMemFloat32ToReal(w.invWorldOrigin, len(w.invWorldOrigin))

    # Figure out how big it is
    worldSize = worldTKList.sizeOfStruct
    worldSize += w.numPlaneSectors * len(RpPlaneSector)
    worldSize += w.numWorldSectors * sectorTKList.sizeOfStruct

    # The format contains the flags, so just copy
    flags = w.format

    numTexCoordSets = WorldFormatGetNumTexCoordSetsMacro(w.format)
    RWASSERT(numTexCoordSets <= rwMAXTEXTURECOORDS)

    if not (rpWORLDNATIVE & flags):
        worldSize += w.numVertices * len(RwV3d)

        if flags & rpWORLDNORMALS:
            worldSize += w.numVertices * len(RpVertexNormal)

        if flags & rpWORLDPRELIT:
            worldSize += w.numVertices * len(RwRGBA)

        if numTexCoordSets > 0:
            # Allow space for texture coordinates and pointer arrays in sectors
            worldSize += numTexCoordSets * w.numVertices * len(RwTexCoords)

        worldSize += w.numTriangles * len(RpTriangle)

    # Can just allocate for the whole world's memory
    world = RwMalloc(worldSize, rwMEMHINTDUR_EVENT | rwID_WORLD)
    if not world:
        RWERROR((E_RW_NOMEM, (worldSize)))
        RWRETURN(False)

    # Clear it to zero. This would set pointers to NULL
    memset(world, 0, worldSize)

    binaryWorldMallocAddr = world + worldTKList.sizeOfStruct
    rwObjectInitialize(world, rpWORLD, 0)
    rwObjectSetPrivateFlags(world, rpWORLDSINGLEMALLOC)

    # Add to the list
    _rpWorldRegisterWorld(world, worldSize)

    # Set the worlds flags
    RpWorldSetFlags(world, flags)

    # Set the default rendering order
    RpWorldSetRenderOrder(world, rpWORLDRENDERBACK2FRONT)

    # Set the world offset
    RwV3dScale(world.worldOrigin, w.invWorldOrigin, (-1.0))

    # Set number of texture coordinates used in this world
    world.numTexCoordSets = numTexCoordSets

    # No atomic sectors yet
    world.rootSector = None

    # use the default world sector object pipeline
    world.pipeline = None

    # Initialise the link list.
    rwLinkListInitialize(world.clumpList)
    rwLinkListInitialize(world.lightList)
    rwLinkListInitialize(world.directionalLightList)

    # Initialise the plugins
    # #ifdef RWDEBUG
    _rwPluginRegistryPlaceValidationCodes(worldTKList, world)
    # #endif /* RWDEBUG */

    # Read all of the materials
    if not RwStreamFindChunk(stream, rwID_MATLIST, None, version):
        RpWorldDestroy(world)
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RpWorldDestroy(world)
        RWRETURN(None)

    if not _rpMaterialListStreamRead(stream, world.matList):
        RpWorldDestroy(world)
        RWRETURN(None)

    # Create all of the sectors
    if w.rootIsWorldSector:
        # We have an atomic sector
        if not RwStreamFindChunk(stream, rwID_ATOMICSECT, None, version):
            RpWorldDestroy(world)
            RWRETURN(None)

        if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
            RWERROR((E_RW_BADVERSION))

            RpWorldDestroy(world)
            RWRETURN(None)

        if not (world.rootSector = WorldSectorStreamRead(stream, binaryWorldMallocAddr, world, flags)):
            RpWorldDestroy(world)
            RWRETURN(None)
    else:
        # We have a plane sector
        if not RwStreamFindChunk(stream, rwID_PLANESECT, None, version):
            RpWorldDestroy(world)
            RWRETURN(None)

        if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
            RWERROR((E_RW_BADVERSION))

            RpWorldDestroy(world)
            RWRETURN(None)

        if not (world.rootSector = PlaneSectorStreamRead(stream, binaryWorldMallocAddr, world, flags)):
            RpWorldDestroy(world)
            RWRETURN(None)

    # Check that our single malloc area hasn't been overrun
    RWASSERT((worldSize) == (binaryWorldMallocAddr - world))

    world.numClumpsInWorld = 0
    world.currentClumpLink = rwLinkListGetTerminator(world.clumpList)

    # Set up the bbox
    world.boundingBox = w.boundingBox

    # Set up the sector bounding boxes based on the BSP planes. These are
    # not the same as the tight bounding boxes that were streamed in
    _rpWorldSetupSectorBoundingBoxes(world)

    # Reset all its callback functions
    RpWorldSetSectorRenderCallBack(world, None)

    # Go through the mat list - make textured correct
    for i in range(0, world.matList.numMaterials):
        tex: "RwTexture" = None
        mat = (world.matList).materials[i]

        tex = RpMaterialGetTexture(mat)

        if tex:
            RpMaterialSetTexture(mat, tex)

    # Call the constructor on the world as late as
    # we can (so world sectors are in place)
    rwPluginRegistryInitObject(worldTKList, world)

    lastSeenWorldRightsPluginId = 0
    lastSeenWorldExtraData = 0

    # Read in the plugin info
    if not rwPluginRegistryReadDataChunks(worldTKList, stream, world):
        # Failed to read extension data
        RpWorldDestroy(world)
        RWRETURN(None)

    if lastSeenWorldRightsPluginId:
        # Silently ignore errors if any
        _rwPluginRegistryInvokeRights(worldTKList, lastSeenWorldRightsPluginId, world, lastSeenWorldExtraData)

    # Release the world so platform specific info can be set up
    if not _rpWorldUnlock(world):
        # Failed to unlock, fail the world read
        RpWorldDestroy(world)
        RWRETURN(None)

    RWRETURN(world)

RpWorldSectorChunkInfo *
_rpWorldSectorChunkInfoRead(RwStream * stream, RpWorldSectorChunkInfo * worldSectorChunkInfo, RwInt32 * bytesRead)
    size: "RwUInt32" = None
    readSize: "RwUInt32" = None
    RWFUNCTION(RWSTRING("_rpWorldSectorChunkInfoRead"))

    RWASSERT(stream)
    RWASSERT(worldSectorChunkInfo)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, None):
        RWRETURN(None)

    RWASSERT(size >= len(RpWorldSectorChunkInfo))
    readSize = len(RpWorldSectorChunkInfo)
    memset(worldSectorChunkInfo, 0, readSize)
    if RwStreamRead(stream, worldSectorChunkInfo, readSize) != readSize:
        RWRETURN(None)

    *bytesRead = size + (len(RwInt32) * 3)
    # move on to known place
    RwStreamSkip(stream, size - readSize)

    # Convert it
    RwMemNative32(worldSectorChunkInfo, len(RpWorldSectorChunkInfo))
    RwMemFloat32ToReal(worldSectorChunkInfo.inf, len(worldSectorChunkInfo.inf))
    RwMemFloat32ToReal(worldSectorChunkInfo.sup, len(worldSectorChunkInfo.sup))

    RWRETURN(worldSectorChunkInfo)

RpPlaneSectorChunkInfo *
_rpPlaneSectorChunkInfoRead(RwStream * stream, RpPlaneSectorChunkInfo * planeSectorChunkInfo, RwInt32 * bytesRead)
    size: "RwUInt32" = None
    readSize: "RwUInt32" = None
    RWFUNCTION(RWSTRING("_rpPlaneSectorChunkInfoRead"))

    RWASSERT(stream)
    RWASSERT(planeSectorChunkInfo)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, None):
        RWRETURN(None)

    # The size read from the stream is the size stored,
    # no question about it

    # Read it
    RWASSERT(size <= len(RpPlaneSectorChunkInfo))
    readSize = len(RpPlaneSectorChunkInfo)
    memset(planeSectorChunkInfo, 0, readSize)
    if RwStreamRead(stream, planeSectorChunkInfo, readSize) != readSize:
        RWRETURN(None)

    *bytesRead = size + (len(RwInt32) * 3)
    # move on to known place
    RwStreamSkip(stream, size - readSize)

    # Convert it
    RwMemNative32(planeSectorChunkInfo, len(RpPlaneSectorChunkInfo))
    RwMemFloat32ToReal(planeSectorChunkInfo.value, len(planeSectorChunkInfo.value))
    RwMemFloat32ToReal(planeSectorChunkInfo.leftValue, len(planeSectorChunkInfo.leftValue))
    RwMemFloat32ToReal(planeSectorChunkInfo.rightValue, len(planeSectorChunkInfo.rightValue))

    RWRETURN(planeSectorChunkInfo)

RpWorldChunkInfo *
_rpWorldChunkInfoRead(RwStream * stream, RpWorldChunkInfo * worldChunkInfo, RwInt32 * bytesRead)
    size: "RwUInt32" = None
    version: "RwUInt32" = None
    RWFUNCTION(RWSTRING("_rpWorldChunkInfoRead"))

    RWASSERT(stream)
    RWASSERT(worldChunkInfo)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    memset(worldChunkInfo, 0, len(RpWorldChunkInfo))

    # Read it
    # For pre-34003 binaries, this does not include the bounding box
    if RwStreamRead(stream, worldChunkInfo, size) != size:
        RWRETURN(None)

    # Convert it
    RwMemNative32(worldChunkInfo, len(RpWorldChunkInfo))
    RwMemFloat32ToReal(worldChunkInfo.boundingBox, len(RwBBox))
    RwMemFloat32ToReal(worldChunkInfo.invWorldOrigin, len(RwV3d))

    *bytesRead = size + rwCHUNKHEADERSIZE

    RWRETURN(worldChunkInfo)


#
# _rpBinaryWorldClose
#
# On entry   : instance, offset, size
# On exit    : instance on success

void *
_rpBinaryWorldClose(void *instance, RwInt32 __RWUNUSED__ offset, RwInt32 __RWUNUSED__ size)
    RWFUNCTION(RWSTRING("_rpBinaryWorldClose"))

    # One less instance
    binWorldModule -= 1.numInstances

    # All done
    RWRETURN(instance)

#
# _rpBinaryWorldOpen
#
# On entry   : instance, offset, size
# On exit    : instance on success

void *
_rpBinaryWorldOpen(void *instance, RwInt32 __RWUNUSED__ offset, RwInt32 __RWUNUSED__ size )
    RWFUNCTION(RWSTRING("_rpBinaryWorldOpen"))

    # One more instance
    binWorldModule += 1.numInstances

    # All done
    RWRETURN(instance)
