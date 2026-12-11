# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/patchstream.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/patchstream.c` (535 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   patchstream.c                                              -*
# -                                                                         -*
# -  Purpose :   General patch handling.                                    -*
# -                                                                         -*
# ===========================================================================

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppatch import *  # noqa: F403 (it is fine)

from patchstream import *  # noqa: F403 (it is fine)
from patchmesh import *  # noqa: F403 (it is fine)
from patch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
PATCHFLAGTRUE = lambda flag, bit: None
((flag & bit) != 0)

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================
CHECKSTREAMANDRETURN = lambda success: None
MACRO_START \
{ \
if None == (success):
    \
{ \
RWRETURN(None); \
\
\
MACRO_STOP

PATCHWRITEREALS = lambda stream, reals, size: None
def RwStreamWriteReal(stream, reals, size):

    PATCHWRITEINTS = lambda stream, ints, size: None
    def RwStreamWriteInt(stream, ints, size):

        CHECKSTREAMANDFAIL = lambda success: None
        MACRO_START \
{ \
if None == (success):
    \
{ \
RWRETURN(None); \
\
\
MACRO_STOP

PATCHREADREALS = lambda stream, reals, size: None
def RwStreamReadReal(stream, reals, size):

    PATCHREADINTS = lambda stream, ints, size: None
    def RwStreamReadInt(stream, ints, size):

        # ===========================================================================
        # --- Local functions -------------------------------------------------------*
        # ===========================================================================

        # ===========================================================================
        # --- Private functions -----------------------------------------------------*
        # ===========================================================================

        #
        # _rpPatchMeshStreamGetSize
        #
        # Returns the stream size of the PatchMesh.
        #
        # Inputs : mesh - Mesh to determine the size of.
        # Outputs : RwUInt32 - Size in the stream.
        RwUInt32
_rpPatchMeshStreamGetSize( const PatchMesh *mesh )
    numTexCoords: "RwUInt32" = None
    sizeTotal: "RwUInt32" = None
    cpSize: "RwUInt32" = None
    flag: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpPatchMeshStreamGetSize"))
    RWASSERT(None != mesh)

    sizeTotal = 0

    # Get the definition flags.
    flag = _rpConstPatchMeshGetFlags(mesh)

    # Calculate the size necessary for the texCoords.
    numTexCoords = _rpPatchMeshFlagGetNumTexCoords(flag)
    RWASSERT(numTexCoords < rwMAXTEXTURECOORDS)

    # Control point definition.
    cpSize = (PATCHFLAGTRUE(flag, rpPATCHMESHPOSITIONS) * len(RwV3d)) +
    (PATCHFLAGTRUE(flag, rpPATCHMESHNORMALS) * len(RwV3d)) +
    (PATCHFLAGTRUE(flag, rpPATCHMESHPRELIGHTS) * len(RwRGBA)) +
    (numTexCoords * len(RwTexCoords))

    # Rest of mesh.
    sizeTotal += len(RpPatchMeshDefinition)
    sizeTotal += cpSize * _rpConstPatchMeshGetNumControlPoints(mesh)
    sizeTotal += len(QuadPatch) * _rpConstPatchMeshGetNumQuadPatches(mesh)
    sizeTotal += len(TriPatch) * _rpConstPatchMeshGetNumTriPatches(mesh)
    sizeTotal += _rpMaterialListStreamGetSize(&(mesh.matList)) +
    rwCHUNKHEADERSIZE

    RWRETURN(sizeTotal)

#
# _rpPatchMeshStreamRead
#
# Creates a PatchMesh from the stream.
#
# Inputs : stream - RwStream to read from.
# Outputs : PatchMesh - Constructed patch mesh.
PatchMesh *
_rpPatchMeshStreamRead( RwStream *stream )
    mesh: "PatchMesh" = None

    flags: "RwUInt32" = None
    definition: "RpPatchMeshDefinition" = None

    numTexCoords: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpPatchMeshStreamRead"))
    RWASSERT(None != stream)

    #
    # Material list is going to get hosed (possibly) when the mesh is streamed
    # in as part of the geometry. Hmmm.

    # Read in the stream definition.
    stream = PATCHREADINTS(stream, definition, len(RpPatchMeshDefinition))
    CHECKSTREAMANDFAIL(stream)

    # Create the patch mesh.
    mesh = _rpPatchMeshCreate( definition )
    RWASSERT(None != mesh)

    # Grab the flags.
    flags = _rpPatchMeshGetFlags(mesh)
    RWASSERT(flags == definition.flag)

    # Calculate the size necessary for the texCoords.
    numTexCoords = _rpPatchMeshGetNumTexCoordSets(mesh)
    RWASSERT(numTexCoords < rwMAXTEXTURECOORDS)

    # Positions.
    if PATCHFLAGTRUE(flags, rpPATCHMESHPOSITIONS):
        stream = PATCHREADREALS( stream, _rpPatchMeshGetPositions(mesh), len(RwV3d) * definition.numControlPoints )
        CHECKSTREAMANDFAIL(stream)

    # Normals.
    if PATCHFLAGTRUE(flags, rpPATCHMESHNORMALS):
        stream = PATCHREADREALS( stream, _rpPatchMeshGetNormals(mesh), len(RwV3d) * definition.numControlPoints )
        CHECKSTREAMANDFAIL(stream)

    # Pre light colours.
    if PATCHFLAGTRUE(flags, rpPATCHMESHPRELIGHTS):
        stream = PATCHREADREALS( stream, _rpPatchMeshGetPreLightColors(mesh), len(RwRGBA) * definition.numControlPoints )
        CHECKSTREAMANDFAIL(stream)

    # Texture Coords.
    if 0 < numTexCoords:
        stream = PATCHREADREALS( stream, _rpPatchMeshGetTexCoords(mesh, 0), len(RwTexCoords) * numTexCoords * definition.numControlPoints )
        CHECKSTREAMANDFAIL(stream)

    # Quad patches.
    if 0 < definition.numQuadPatches:
        stream = PATCHREADINTS( stream, mesh.quadPatches, len(QuadPatch) * definition.numQuadPatches )
        CHECKSTREAMANDFAIL(stream)

    # Tri patches.
    if 0 < definition.numTriPatches:
        stream = PATCHREADINTS( stream, mesh.triPatches, len(TriPatch) * definition.numTriPatches )
        CHECKSTREAMANDFAIL(stream)

    # Find the stream matlist.
    RwStreamFindChunk( stream, rwID_MATLIST, None, None )
    CHECKSTREAMANDFAIL(stream)

    # Material list.
    _rpMaterialListStreamRead(stream, &(mesh.matList))

    RWRETURN(mesh)

#
# _rpPatchMeshStreamWrite
#
# Writes the patch mesh to the stream.
#
# Inputs : mesh   - The patch mesh to write.
# stream - The stream to write to.
# Outputs : RwStream - The stream if successful.
RwStream *
_rpPatchMeshStreamWrite( const PatchMesh *mesh, RwStream *stream )
    cp: "RwUInt32" = None
    numTexCoords: "RwUInt32" = None
    numQuadPatches: "RwUInt32" = None
    numTriPatches: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpPatchMeshStreamWrite"))
    RWASSERT(None != mesh)
    RWASSERT(None != stream)

    # Calculate the size necessary for the texCoords.
    numTexCoords = _rpConstPatchMeshGetNumTexCoordSets(mesh)
    RWASSERT(numTexCoords < rwMAXTEXTURECOORDS)

    cp = _rpConstPatchMeshGetNumControlPoints(mesh)
    numQuadPatches = _rpConstPatchMeshGetNumQuadPatches(mesh)
    numTriPatches = _rpConstPatchMeshGetNumTriPatches(mesh)

    # Write the stream definition.
    stream = PATCHWRITEINTS( stream, &(mesh.userMesh.definition), len(RpPatchMeshDefinition) )
    CHECKSTREAMANDRETURN(stream)

    # Control point data.

    # Positions.
    if _rpPatchMeshCheckFlag(mesh, rpPATCHMESHPOSITIONS):
        stream = PATCHWRITEREALS( stream, _rpConstPatchMeshGetPositions(mesh), len(RwV3d) * cp )
        CHECKSTREAMANDRETURN(stream)

    # Normals.
    if _rpPatchMeshCheckFlag(mesh, rpPATCHMESHNORMALS):
        stream = PATCHWRITEREALS( stream, _rpConstPatchMeshGetNormals(mesh), len(RwV3d) * cp )
        CHECKSTREAMANDRETURN(stream)

    # Pre light colours.
    if _rpPatchMeshCheckFlag(mesh, rpPATCHMESHPRELIGHTS):
        stream = PATCHWRITEREALS( stream, _rpConstPatchMeshGetPreLightColors(mesh), len(RwRGBA) * cp )
        CHECKSTREAMANDRETURN(stream)

    # Texture Coords.
    if 0 < numTexCoords:
        stream = PATCHWRITEREALS( stream, _rpConstPatchMeshGetTexCoords(mesh, 0), len(RwTexCoords) * numTexCoords * cp )
        CHECKSTREAMANDRETURN(stream)

    # Quad patches.
    if 0 < numQuadPatches:
        stream = PATCHWRITEINTS( stream, mesh.quadPatches, len(QuadPatch) * numQuadPatches )
        CHECKSTREAMANDRETURN(stream)

    # Tri patches.
    if 0 < numTriPatches:
        stream = PATCHWRITEINTS( stream, mesh.triPatches, len(TriPatch) * numTriPatches )
        CHECKSTREAMANDRETURN(stream)

    # Material list.
    _rpMaterialListStreamWrite(&(mesh.matList), stream)

    RWRETURN(stream)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rppatch
# \ref RpPatchMeshStreamGetSize
# is used to determine the size in bytes of the binary representation of
# the specified patch mesh. This is used in the binary chunk header to
# indicate the size of the patch mesh chunk. The size does not include the
# size of the chunk header.
#
# The patch plugin must be attached before using this function.
#
# \param patchMesh Pointer to the patch mesh whose binary size is required.
#
# \return the chunk size of the patch mesh if successful, or zero otherwise.
#
# \see RwStreamOpen
# \see RwStreamClose
# \see RpPatchMeshStreamRead
# \see RpPatchMeshStreamWrite
RwUInt32
def RpPatchMeshStreamGetSize(patchMesh):
    sizeTotal: "RwUInt32" = None

    mesh: "PatchMesh" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshStreamGetSize"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)

    # Get the interenal patch mesh.
    mesh = _rpPatchMeshGetConstInternal(patchMesh)
    RWASSERT(None != mesh)

    # Get the size of the patch mesh.
    sizeTotal = _rpPatchMeshStreamGetSize(mesh) + rwCHUNKHEADERSIZE

    RWRETURN(sizeTotal)

#
# \ingroup rppatch
# \ref RpPatchMeshStreamRead is used to read a patch mesh from the
# specified binary stream. Prior to this function call, a binary patch
# mesh chunk must have been found in the stream using the
# \ref RwStreamFindChunk API function..
#
# The sequence to locate and read a patch mesh from a binary stream is
# as follows:
# \code
# RwStream *stream;
# RpPatchMesh *newPatchMesh;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_PATCHMESH, NULL, NULL) )
# {
# newPatchMesh = RpPatchMeshStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# The patch plugin must be attached before using this function.
#
# \param stream Pointer to the binary stream.
#
# \return Returns a pointer to the patch mesh if successful, or NULL if there
# is an error.
#
# \see RwStreamOpen
# \see RwStreamClose
# \see RpPatchMeshStreamGetSize
# \see RpPatchMeshStreamRead
# \see RpPatchMeshStreamWrite
RpPatchMesh *
def RpPatchMeshStreamRead(stream):
    patchMesh: "RpPatchMesh" = None
    mesh: "PatchMesh" = None
    size: "RwUInt32" = None
    version: "RwUInt32" = None
    status: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshStreamRead"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != stream)

    status = RwStreamFindChunk(stream, rwID_STRUCT, size, version)
    if not status:
        RWERROR((E_RW_READ))
        RWRETURN(None)

    # Stream read the internal patch mesh.
    mesh = _rpPatchMeshStreamRead(stream)
    RWASSERT(None != mesh)

    # Get the external patch mesh.
    patchMesh = _rpPatchMeshGetExternal(mesh)
    RWASSERT(None != patchMesh)

    RWRETURN(patchMesh)

RpPatchMesh *
_rpPatchMeshStreamReadNoChunk( RwStream *stream )
    patchMesh: "RpPatchMesh" = None
    mesh: "PatchMesh" = None

    RWFUNCTION(RWSTRING("_rpPatchMeshStreamReadNoChunk"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != stream)

    # Stream read the internal patch mesh.
    mesh = _rpPatchMeshStreamRead(stream)
    RWASSERT(None != mesh)

    # Get the external patch mesh.
    patchMesh = _rpPatchMeshGetExternal(mesh)
    RWASSERT(None != patchMesh)

    RWRETURN(patchMesh)

#
# \ingroup rppatch
# \ref RpPatchMeshStreamWrite
# is used to write the specified patch mesh to the given binary stream.
# The stream must have been opened prior to this function call.
#
# The patch plugin must be attached before using this function.
#
# \param patchMesh Pointer to the patch mesh.
# \param stream    Pointer to the binary stream.
#
# \return Returns a pointer to the patch mesh if successful, or NULL if there
# is an error.
#
# \see RwStreamOpen
# \see RwStreamClose
# \see RpPatchMeshStreamGetSize
# \see RpPatchMeshStreamRead
const RpPatchMesh *
def RpPatchMeshStreamWrite(patchMesh, stream):
    mesh: "PatchMesh" = None
    size: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshStreamWrite"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)
    RWASSERT(None != stream)

    # Get the internal patch mesh.
    mesh = _rpPatchMeshGetConstInternal(patchMesh)
    RWASSERT(None != mesh)

    size = RpPatchMeshStreamGetSize(patchMesh)

    # Write out a rwID_PATCHMESH chunk id, followed by a rwID_STRUCT id.
    if not RwStreamWriteChunkHeader(stream, rwID_PATCHMESH, size):
        RWRETURN(None)

    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, size - rwCHUNKHEADERSIZE):
        RWRETURN(None)

    # Write out the patch mesh.
    stream = _rpPatchMeshStreamWrite(mesh, stream)
    RWASSERT(None != mesh)

    RWRETURN(patchMesh)
