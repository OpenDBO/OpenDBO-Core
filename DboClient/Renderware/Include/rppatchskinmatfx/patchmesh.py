# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/patchmesh.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/patchmesh.c` (715 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   patchmesh.c                                                -*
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

from patchgeometry import *  # noqa: F403 (it is fine)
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

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpPatchMeshCreate
#
# Creates an empty patch mesh.
#
# Inputs :   definition - RpPatchMeshDefinition structure containing:
# numQuadPatches   - Number of quad patches in mesh.
# numTriPatches    - Number of tri patches in mesh.
# numControlPoints - Number of control points in mesh.
# numTexCoordSets  - Number of tex coord sets in mesh.
# flags            - Definition flags.
#
# Outputs:   PatchMesh - Returns the internal part of the PatchMesh.
PatchMesh *
_rpPatchMeshCreate( RpPatchMeshDefinition *definition )
    size: "RwUInt32" = None

    patchMesh: "PatchMesh" = None
    exposedMesh: "RpPatchMesh" = None
    matList: "RpMaterialList" = None

    ptr: "void" = None

    RWFUNCTION(RWSTRING("_rpPatchMeshCreate"))
    RWASSERT( (0 < definition.numQuadPatches) or (0 < definition.numTriPatches) )
    RWASSERT(0 < definition.numControlPoints)
    RWASSERT(rpPATCHMESHPOSITIONS & definition.flag)

    #
    # Calculate the size of memory necessary for the texCoords.
    # We only support 0, 1, 2, ... rwMAXTEXTURECOORDS for now.
    # Although we really need a single set.
    RWASSERT(rwMAXTEXTURECOORDS > definition.numTexCoordSets)

    # Control point definition.
    size = (((0!=(definition.flag & rpPATCHMESHPOSITIONS)) * len(RwV3d)) +((0!=(definition.flag & rpPATCHMESHNORMALS)) * len(RwV3d)) +((0!=(definition.flag & rpPATCHMESHPRELIGHTS)) * len(RwRGBA)) +(definition.numTexCoordSets * len(RwTexCoords)))
    size *= definition.numControlPoints

    # Patch mesh.
    size += len(PatchMesh)

    # Quad Patches.
    size += len(QuadPatch) * definition.numQuadPatches

    # Tri Patches.
    size += len(TriPatch) * definition.numTriPatches

    # Malloc the memory.
    patchMesh = RwMalloc(size, rwID_PATCHMESH | rwMEMHINTDUR_EVENT)
    if None == patchMesh:
        # Failed to allocate memory for the new patch mesh.
        RWERROR((E_RW_NOMEM, (size)))
        RWRETURN(None)

    # Clean the memory.
    memset(patchMesh, 0, size)

    # Get the exposed mesh.
    exposedMesh = &(patchMesh.userMesh)
    RWASSERT(exposedMesh == patchMesh)

    # Pointer fixup.

    # Quad Patches.
    patchMesh.quadPatches = (patchMesh + 1)
    ptr = ( patchMesh.quadPatches + definition.numQuadPatches )

    # Tri Patches.
    patchMesh.triPatches = ptr
    ptr = ( patchMesh.triPatches + definition.numTriPatches )

    # Positions.
    if definition.flag & rpPATCHMESHPOSITIONS:
        exposedMesh.positions = ptr
        ptr = ( exposedMesh.positions + definition.numControlPoints )

    # Normals.
    if definition.flag & rpPATCHMESHNORMALS:
        exposedMesh.normals = ptr
        ptr = ( exposedMesh.normals + definition.numControlPoints )

    # Pre-light colors.
    if definition.flag & rpPATCHMESHPRELIGHTS:
        exposedMesh.preLightColors = ptr
        ptr = ( exposedMesh.preLightColors + definition.numControlPoints )

    # Texture coordinates.
    if 0 < definition.numTexCoordSets:
        iTexCoords: "RwUInt32" = None

        for iTexCoords in range(0, definition.numTexCoordSets):
            exposedMesh.texCoords[iTexCoords] = ptr
            ptr = ( &(exposedMesh.texCoords [iTexCoords][definition.numControlPoints]) )

    # Store the RpPatchMesh definition.
    exposedMesh.definition.flag = definition.flag
    exposedMesh.definition.numQuadPatches = definition.numQuadPatches
    exposedMesh.definition.numTriPatches = definition.numTriPatches
    exposedMesh.definition.numControlPoints = definition.numControlPoints
    exposedMesh.definition.numTexCoordSets = definition.numTexCoordSets
    patchMesh.refCount = 1

    # Need to initalise the material list.
    matList = _rpMaterialListInitialize(&(patchMesh.matList))
    if None == matList:
        # Failed to allocate memory for the new patch mesh.
        RWERROR((E_RW_NOMEM, (size)))

        # Free the patch mesh.
        RwFree(patchMesh)

        # And return - in shame.
        RWRETURN(None)

    # Lock the entire mesh.
    patchMesh.lockMode = rpPATCHMESHLOCKALL

    # At this point we do not create the internal geometry.
    RWRETURN(patchMesh)

#
# _rpPatchMeshDestroy
#
# Creates an empty patch mesh.
#
# Inputs:    patchMesh - PatchMesh to destroy.
# Outputs:   RwBool - TRUE on success.
RwBool
_rpPatchMeshDestroy( PatchMesh *patchMesh )
    success: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpPatchMeshDestroy"))
    RWASSERT(None != patchMesh)

    # Assume success until failure.
    success = True

    (patchMesh.refCount)--

    #
    # If the patches reference count is equal to one, and the patch mesh
    # references a geometry then THE reference is the geometry extension's
    # reference.
    if (1 == patchMesh.refCount) and (None != patchMesh.geometry):
        geometry = patchMesh.geometry

        patchMesh.geometry = None

        success = RpGeometryDestroy(geometry)
        RWASSERT(True == success)
    # Only delete if refCount is zero.
    elif 0 == patchMesh.refCount:
        matList: "RpMaterialList" = None

        matList = _rpMaterialListDeinitialize(&(patchMesh.matList))
        RWASSERT(None != matList)

        RwFree(patchMesh)

    RWRETURN(success)

#
# _rpPatchMeshGetGeometry
#
# Returns the internal patch meshes geometry.
#
# Inputs : patchMesh - PatchMesh to query.
# Outputs: RpGeometry - Geometry on success.
RpGeometry *
_rpPatchMeshGetGeometry( PatchMesh *patchMesh )
    geometry: "RpGeometry" = None

    RWFUNCTION(RWSTRING("_rpPatchMeshGetGeometry"))

    # Get the patch meshes geometry.
    if None == patchMesh.geometry:
        # Doh - need to build it.
        patchMesh.geometry = _rpPatchGeometryCreateFromPatchMesh(patchMesh)
        RWASSERT(None != patchMesh.geometry)

    geometry = patchMesh.geometry

    RWRETURN(geometry)

#
# _rpPatchMeshAddRef
#
# Increments the patch meshes reference count.
#
# Inputs : patchMesh - PatchMesh to increment.
# Outputs: PatchMesh - PatchMesh on success.
PatchMesh *
_rpPatchMeshAddRef( PatchMesh *patchMesh )
    RWFUNCTION(RWSTRING("_rpPatchMeshAddRef"))
    RWASSERT(None != patchMesh)

    (patchMesh.refCount)++

    RWRETURN(patchMesh)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rppatch
# \ref RpPatchMeshCreate is used to created a new empty RpPatchMesh. The
# number of \ref RpQuadPatch patches and \ref RpTriPatch patches must be
# defined. The number of control points must also be specified.
#
# The patch mesh is created locked with \ref RpPatchMeshLockMode
# rpPATCHMESHLOCKALL and should be unlocked with \ref RpPatchMeshUnlock
# once the control points and patches have been defined.
#
# The patch plugin must be attached before using this function.
#
# \param numQuadPatches    Number of \ref RpQuadPatch quadrilateral patches
# the patch mesh will contain.
# \param numTriPatches     Number of \ref RpTriPatch triangular patches the
# patch mesh will contain.
# \param numControlPoints  Total number of unique control points in the
# patch mesh.
# \param flag              An \ref RwUInt32 bit-field specifying the patch
# mesh's properties.
# \ref RpPatchMeshFlag:
# \li rpPATCHMESHPOSITIONS - Patch mesh has control point positions.
# \li rpPATCHMESHNORMALS   - Patch mesh has control point normals.
# \li rpPATCHMESHPRELIGHTS - Patch mesh has control point pre-light color values.
# \li rpPATCHMESHTEXTURED  - Patch mesh should be textured.
# \li rpPATCHMESHLIGHT     - Patch mesh will be lit.
# \li rpPATCHMESHMODULATEMATERIALCOLOR - Control point color will be
# modulated with the material color.
# \li rpPATCHMESHTEXCOORDSETS(num) - Number of texture sets.
#
# The control point positions are mandatory and must be
# defined when creating the patch mesh. The control point pre-light color
# values and texture coordinates are optional. The patch mesh can hold up to
# eight sets of texture coordinates for multipass and multitexture rendering.
# The number of texture coordinate sets supported is platform dependent.
#
# \return A pointer to the \ref RpPatchMesh if successful, or NULL otherwise.
#
# \see RpPatchMeshDestroy
# \see RpPatchMeshLock
# \see RpPatchMeshUnlock
RpPatchMesh *
def RpPatchMeshCreate(numQuadPatches, numTriPatches, numControlPoints, flag):
    mesh: "PatchMesh" = None
    patchMesh: "RpPatchMesh" = None

    definition: "RpPatchMeshDefinition" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshCreate"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(0 < numControlPoints)
    RWASSERT((0 < numQuadPatches) or (0 < numTriPatches))
    RWASSERT(rpPATCHMESHPOSITIONS & flag)

    # Setup the definition.
    definition.flag = flag
    definition.numControlPoints = numControlPoints
    definition.numTriPatches = numTriPatches
    definition.numQuadPatches = numQuadPatches
    definition.numTexCoordSets = _rpPatchMeshFlagGetNumTexCoords(flag)

    # Create the patch mesh.
    mesh = _rpPatchMeshCreate( definition )
    RWASSERT(None != mesh)
    RWASSERT((0 == numQuadPatches) or (None != mesh.quadPatches))
    RWASSERT((0 == numTriPatches) or (None != mesh.triPatches))

    RWASSERT(definition.flag == _rpPatchMeshGetFlags(mesh))
    RWASSERT(definition.numControlPoints == _rpPatchMeshGetNumControlPoints(mesh))
    RWASSERT(definition.numTriPatches == _rpPatchMeshGetNumTriPatches(mesh))
    RWASSERT(definition.numQuadPatches == _rpPatchMeshGetNumQuadPatches(mesh))
    RWASSERT(definition.numTexCoordSets == _rpPatchMeshGetNumTexCoordSets(mesh))

    # Get the external patch mesh.
    patchMesh = _rpPatchMeshGetExternal(mesh)
    RWASSERT(None != patchMesh)

    RWRETURN(patchMesh)

#
# \ingroup rppatch
# \ref RpPatchMeshDestroy is used to destroy an RpPatchMesh. This destroys
# the patch mesh together with any privately allocated data structure.
#
# The patch plugin must be attached before using this function.
#
# \param patchMesh Pointer to the patch mesh to destroy.
#
# \return TRUE if successful, NULL otherwise.
#
# \see RpPatchMeshCreate.
RwBool
def RpPatchMeshDestroy(patchMesh):
    mesh: "PatchMesh" = None
    success: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshDestroy"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)

    # Get the internal mesh.
    mesh = _rpPatchMeshGetInternal(patchMesh)
    RWASSERT(None != mesh)

    # Destroy the whole patch mesh.
    success = _rpPatchMeshDestroy(mesh)

    RWRETURN(success)

#
# \ingroup rppatch
# \ref RpPatchMeshSetQuadPatch is used to add a set of quadrilateral (quad)
# patch control point indices to the patch mesh. The quad patch
# \ref RpQuadPatch object consists of \ref rpQUADPATCHNUMCONTROLINDICES
# control points.
#
# The quad patch indices are copied internally and not referenced.
# The patch mesh must be locked with \ref RpPatchMeshLockMode
# rpPATCHMESHLOCKPATCHES before the patch indices are added.
#
# The patch plugin must be attached before using this function.
#
# \param patchMesh Pointer to the patch mesh.
# \param quadIndex Index of the quad patch to define.
# \param quadPatch Pointer to the \ref RpQuadPatch indices.
#
# \return Pointer to the patch mesh if successful, NULL otherwise.
#
# \see RpPatchMeshCreate
# \see RpPatchMeshSetTriPatch
# \see RpPatchMeshGetQuadPatch
# \see RpPatchMeshLock
RpPatchMesh *
def RpPatchMeshSetQuadPatch(patchMesh, quadIndex, quadPatch):
    mesh: "PatchMesh" = None
    quad: "QuadPatch" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshSetQuadPatch"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)
    RWASSERT(None != quadPatch)
    RWASSERT(quadIndex < patchMesh.definition.numQuadPatches)

    # Grab the internal patch mesh.
    mesh = _rpPatchMeshGetInternal(patchMesh)
    RWASSERT(None != mesh)
    RWASSERT(_rpPatchMeshCheckLocked(mesh, rpPATCHMESHLOCKPATCHES))

    # Grab the quad patch for the index.
    quad = &(mesh.quadPatches[quadIndex])

    # Copy the given quad patch into our index.
    _rpQuadPatchAssignQuadIndices(quadPatch, quad)

    # Return the external patch mesh.
    RWRETURN(patchMesh)

#
# \ingroup rppatch
# \ref RpPatchMeshSetTriPatch is used to add a set of triangle (tri)
# patch control point indices to the patch mesh. The tri patch
# \ref RpTriPatch object consists of \ref rpTRIPATCHNUMCONTROLINDICES
# control points.
#
# The tri patch indices are copied internally and not referenced.
# The patch mesh must be locked with \ref RpPatchMeshLockMode
# rpPATCHMESHLOCKPATCHES before the patch indices are added.
#
# The patch plugin must be attached before using this function.
#
# \param patchMesh Pointer to the patch mesh.
# \param triIndex  Index of the tri patch to define.
# \param triPatch  Pointer to the \ref RpTriPatch indices.
#
# \return Pointer to the patch mesh if successful, NULL otherwise.
#
# \see RpPatchMeshCreate
# \see RpPatchMeshSetQaudPatch
# \see RpPatchMeshGetTriPatch
# \see RpPatchMeshLock
RpPatchMesh *
def RpPatchMeshSetTriPatch(patchMesh, triIndex, triPatch):
    mesh: "PatchMesh" = None
    tri: "TriPatch" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshSetTriPatch"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)
    RWASSERT(None != triPatch)
    RWASSERT(triIndex < patchMesh.definition.numTriPatches)

    # Grab the internal patch mesh.
    mesh = _rpPatchMeshGetInternal(patchMesh)
    RWASSERT(None != mesh)
    RWASSERT(_rpPatchMeshCheckLocked(mesh, rpPATCHMESHLOCKPATCHES))

    # Grab the tri patch for the index.
    tri = &(mesh.triPatches[triIndex])

    # Copy the given tri patch into our index.
    _rpTriPatchAssignTriIndices(triPatch, tri)

    # Return the external patch mesh.
    RWRETURN(patchMesh)

#
# \ingroup rppatch
# \ref RpPatchMeshGetQuadPatch is used to get a set of quadrilateral (quad)
# patch control point indices from the patch mesh.
#
# The patch plugin must be attached before using this function.
#
# \param patchMesh Pointer to the patch mesh.
# \param quadIndex Index of the quad patch to define.
#
# \return Pointer to the \ref RpQuadPatch if successful, NULL otherwise.
#
# \see RpPatchMeshSetQuadPatch
const RpQuadPatch *
def RpPatchMeshGetQuadPatch(patchMesh, quadIndex):
    mesh: "PatchMesh" = None
    quad: "QuadPatch" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshGetQuadPatch"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)
    RWASSERT(quadIndex < patchMesh.definition.numQuadPatches)

    # Grab the internal patch mesh.
    mesh = _rpPatchMeshGetConstInternal(patchMesh)
    RWASSERT(None != mesh)

    # Grab the quad patch for the index.
    quad = &(mesh.quadPatches[quadIndex])

    # Return the quad patch.
    RWRETURN(quad)

#
# \ingroup rppatch
# \ref RpPatchMeshGetTriPatch is used to get a set of triangle (tri)
# patch control point indices from the patch mesh.
#
# The patch plugin must be attached before using this function.
#
# \param patchMesh Pointer to the patch mesh.
# \param triIndex  Index of the tri patch to define.
#
# \return Pointer to the RpTriPatch if successful, NULL otherwise.
#
# \see RpPatchMeshSetTriPatch
const RpTriPatch *
def RpPatchMeshGetTriPatch(patchMesh, triIndex):
    mesh: "PatchMesh" = None
    tri: "TriPatch" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshGetTriPatch"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)
    RWASSERT(triIndex < patchMesh.definition.numTriPatches)

    # Grab the internal patch mesh.
    mesh = _rpPatchMeshGetConstInternal(patchMesh)
    RWASSERT(None != mesh)

    # Grab the tri patch for the index.
    tri = &(mesh.triPatches[triIndex])

    # Return the tri patch.
    RWRETURN(tri)

#
# \ingroup rppatch
# \ref RpPatchMeshLock should be called before any of the patch mesh's
# control points or patches are changed. This function also prepares the
# patch mesh for unlocking after its data has been modified so that
# the platform specific instance can be rebuilt.
#
# A newly created patch mesh is already locked.
#
# \param patchMesh Pointer to the patch mesh to lock.
# \param lockMode  A \ref RwUInt32 bit-field specifying the patch mesh
# locking flag.
#
# The lock flags are (type \ref RpPatchMeshLockMode):
# \li rpPATCHMESHLOCKPATCHES    - Lock the mesh patches.
# \li rpPATCHMESHLOCKPOSITIONS  - Lock the control point positions.
# \li rpPATCHMESHLOCKNORMALS    - Lock the control point normals.
# \li rpPATCHMESHLOCKPRELIGHTS  - Lock the control point pre-light color values.
# \li rpPATCHMESHLOCKTEXCOORDS  - Lock the control point first set of
# texture coordinates.
# \li rpPATCHMESHLOCKTEXCOORDS2 - Lock the control point second set of
# texture coordinates.
# \li . . .
# \li rpPATCHMESHLOCKTEXCOORDS8 - Lock the control point eighth set of
# texture coordinates.
# \li rpPATCHMESHLOCKALL        - Combination of all the above.
#
# The library rppatch and the header file rppatch.h are required.
#
# \return Pointer to the \ref RpPatchMesh if successful or NULL otherwise.
#
# \see RpPatchMeshCreate
# \see RpPatchMeshUnlock
RpPatchMesh *
def RpPatchMeshLock(patchMesh, lockMode):
    mesh: "PatchMesh" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshLock"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)
    RWASSERT(not (lockMode & ~(rpPATCHMESHLOCKALL)))

    # Get the internal patch mesh.
    mesh = _rpPatchMeshGetInternal(patchMesh)
    RWASSERT(None != mesh)

    # Set the lock flag.
    mesh.lockMode |= lockMode

    # Return the external patch mesh.
    RWRETURN(patchMesh)

#
# \ingroup rppatch
# \ref RpPatchMeshUnlock
# is used to unlock the specified patch mesh. This function will release
# the internal sections of the patch mesh which were locked with
# \ref RpPatchMeshLock. Unlocking a patch mesh may force the patch mesh
# to be reinstanced. When the patch mesh is instanced the individual
# patches are grouped by material into patch material meshes which
# substantially speeds up the rendering process. The reinstancing,
# particularly the re-grouping process, is potentially slow, especially
# if the patch material meshes are rebuilt. Hence the locking and unlocking
# of patch meshes should be used carefully between rendering frames.
#
# Newly created patch meshes are always locked and should be unlocked before
# they are used in any rendering.
#
# The patch plugin must be attached before using this function.
#
# \param patchMesh Pointer to the patch mesh.
#
# \return Pointer to the patch mesh if successful, NULL otherwise.
#
# \see RpPatchMeshLock
RpPatchMesh *
def RpPatchMeshUnlock(patchMesh):
    mesh: "PatchMesh" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshUnlock"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)

    mesh = _rpPatchMeshGetInternal(patchMesh)
    RWASSERT(None != mesh)

    if _rpPatchMeshCheckLocked(mesh, rpPATCHMESHLOCKALL):
        mesh = _rpPatchGeometryTransferFromPatchMesh(mesh)
        RWASSERT(None != mesh)

    mesh.lockMode = rpNAPATCHMESHLOCKMODE

    patchMesh = _rpPatchMeshGetExternal(mesh)
    RWRETURN(patchMesh)
