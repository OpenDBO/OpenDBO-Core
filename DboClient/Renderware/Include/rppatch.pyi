# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatch.h` (702 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef RPPATCH_H  (preprocessor? i barely know her)
RPPATCH_H = True

#
# \defgroup rppatch RpPatch
# \ingroup bezierpatches
#
# Bezier patch library
#
# This library provides efficient evaluation of patches.

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpcriter import *  # noqa: F403 (it is fine)
from rppatch.rpe import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Defines ---------------------------------------------------------------*
# ===========================================================================

#
# \ingroup rppatch
# \def rpQUADPATCHNUMCONTROLPOINTS defines the number of control points in
# a quadrilateral patch.
#
# \see RpQuadPatch
# \see rpQUADPATCHNUMCONTROLINDICES
# \see RpPatchMeshSetQuadPatch
rpQUADPATCHNUMCONTROLPOINTS = (16)

#
# \ingroup rppatch
# \def rpTRIPATCHNUMCONTROLPOINTS defines the number of control points in
# a triangular patch.
#
# \see RpTriPatch
# \see rpTRIPATCHNUMCONTROLINDICES
# \see RpPatchMeshSetTriPatch
rpTRIPATCHNUMCONTROLPOINTS = (10)

#
# \ingroup rppatch
# \def rpQUADPATCHNUMCONTROLINDICES defines the number of control point
# indices in a \ref RpQuadPatch quadrilateral patch.
#
# \see rpQUADPATCHNUMCONTROLPOINTS
# \see RpPatchMeshSetQuadPatch
rpQUADPATCHNUMCONTROLINDICES = rpQUADPATCHNUMCONTROLPOINTS

#
# \ingroup rppatch
# \def rpTRIPATCHNUMCONTROLINDICES defines the number of control points
# indices in a \ref RpTriPatch triangular patch.
#
# \see rpTRIPATCHNUMCONTROLPOINTS
# \see RpPatchMeshSetTriPatch
rpTRIPATCHNUMCONTROLINDICES = rpTRIPATCHNUMCONTROLPOINTS

#
# \ingroup rppatch
# \def rpPATCHLODMAXVALUE defines the maximum value that can be returned for
# the patch evaluation LOD.
#
# \see rpPATCHSKINLODMAXVALUE
# \see rpPATCHLODMINVALUE
# \see RpPatchLODCallBack
rpPATCHLODMAXVALUE = (20)

#
# \ingroup rppatch
# \def rpPATCHSKINLODMAXVALUE defines the maximum value that can be returned
# for the skinned patch evaluation LOD.
#
# \see rpPATCHLODMAXVALUE
# \see rpPATCHLODMINVALUE
# \see RpPatchLODCallBack
rpPATCHSKINLODMAXVALUE = (18)

#
# \ingroup rppatch
# \def rpPATCHLODMINVALUE defines the minimum value that can be returned for
# the patch evaluation LOD.
#
# \see rpPATCHSKINLODMAXVALUE
# \see rpPATCHLODMAXVALUE
# \see RpPatchLODCallBack
rpPATCHLODMINVALUE = (4)

#
# \ingroup rppatch
# \def rpPATCHMESHTEXCOORDSETS Multi texture coordinate format specifier
# for \ref RpPatchMeshCreate(). This should be OR'd into the
# \ref RpPatchMeshFlag .
rpPATCHMESHTEXCOORDSETS = lambda _num: None
((_num & 0xff) << 16)

#
# \ingroup rppatch
# \def rpPATCHMESHLOCKTEXCOORDSIDX
# Convenience macro for generating a texture coordinate lock flag.
rpPATCHMESHLOCKTEXCOORDSIDX = lambda _idx: None
(rpPATCHMESHLOCKTEXCOORDS1 << (_idx))

# ===========================================================================
# --- Global Types ----------------------------------------------------------*
# ===========================================================================

#
# \ingroup rppatch
# \ref RpPatchMeshFlag
# When creating a \ref RpPatchMesh, these flags can be OR'ed together to
# specify the format along with the \ref rpPATCHMESHTEXCOORDSETS(num) macro
# to specify the number of texture coordinate sets required.
#
# \see RpPatchMeshCreate
class RpPatchMeshFlag(IntEnum):
    rpNAPATCHMESHFLAG = 0
    rpPATCHMESHPOSITIONS = 0x01
    /**<Patch mesh contains control point = auto()
    positions.                          */ = auto()
    rpPATCHMESHNORMALS = 0x02
    /**<Patch mesh contains control point = auto()
    normals.                            */ = auto()
    rpPATCHMESHPRELIGHTS = 0x04
    /**<Patch mesh contains control point = auto()
    pre-light color values.             */ = auto()
    rpPATCHMESHTEXTURED = 0x08
    /**<Patch mesh is textured. The number = auto()
    of texture sets must also be = auto()
    defined.                            */ = auto()
    rpPATCHMESHLIGHT = 0x10
    /**<Patch mesh will be lit.             */ = auto()
    rpPATCHMESHMODULATEMATERIALCOLOR = 0x20
    # <Control point color will be
    # modulated with the material color.
    rpPATCHMESHSMOOTHNORMALS = 0x40
    # <Patch mesh normals will be
    # smoothed automatically.
    rpPATCHMESHFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpPatchMeshFlag = enum RpPatchMeshFlag

#
# \ingroup rppatch
# \ref RpPatchMeshLockMode patch mesh lock flags.
#
# \see rpPATCHMESHLOCKTEXCOORDSIDX
class RpPatchMeshLockMode(IntEnum):
    rpNAPATCHMESHLOCKMODE = 0
    rpPATCHMESHLOCKPATCHES = 0x0001
    /**<Lock the mesh patches.       */ = auto()
    rpPATCHMESHLOCKPOSITIONS = 0x0002
    /**<Lock the control point = auto()
    positions.                   */ = auto()
    rpPATCHMESHLOCKNORMALS = 0x0004
    /**<Lock the control point = auto()
    normals.                     */ = auto()
    rpPATCHMESHLOCKPRELIGHTS = 0x0008
    /**<Lock the control point = auto()
    pre-light color values.      */ = auto()
    rpPATCHMESHLOCKTEXCOORDS1 = 0x0100
    /**<Lock the texture coordinates = auto()
    set 1.                       */ = auto()
    rpPATCHMESHLOCKTEXCOORDS2 = 0x0200
    /**<Lock the texture coordinates = auto()
    set 2.                       */ = auto()
    rpPATCHMESHLOCKTEXCOORDS3 = 0x0400
    /**<Lock the texture coordinates = auto()
    set 3.                       */ = auto()
    rpPATCHMESHLOCKTEXCOORDS4 = 0x0800
    /**<Lock the texture coordinates = auto()
    set 4.                       */ = auto()
    rpPATCHMESHLOCKTEXCOORDS5 = 0x1000
    /**<Lock the texture coordinates = auto()
    set 5.                       */ = auto()
    rpPATCHMESHLOCKTEXCOORDS6 = 0x2000
    /**<Lock the texture coordinates = auto()
    set 6.                       */ = auto()
    rpPATCHMESHLOCKTEXCOORDS7 = 0x4000
    /**<Lock the texture coordinates = auto()
    set 7.                       */ = auto()
    rpPATCHMESHLOCKTEXCOORDS8 = 0x8000
    /**<Lock the texture coordinates = auto()
    set 8.                       */ = auto()
    rpPATCHMESHLOCKTEXCOORDSALL = 0xff00
    /**<Lock all texture coordinate = auto()
    sets.                        */ = auto()
    rpPATCHMESHLOCKALL = 0xffff
    /**<Combination of all the = auto()
    above.                       */ = auto()
    rpPATCHMESHLOCKMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpPatchMeshLockMode = enum RpPatchMeshLockMode

RpPatchMeshDefinition = struct RpPatchMeshDefinition
#
# \ingroup rppatch
# \struct RpPatchMeshDefinition
# holds the definition sizes of the patch mesh. This data should be considered
# read only.
@dataclass  # was a struct
class RpPatchMeshDefinition:
    self.flag: "RwUInt32" = None
    /**<Patch mesh definition flag. */
    self.numControlPoints: "RwUInt32" = None
    /**<Number of control points. */
    self.numTriPatches: "RwUInt32" = None
    /**<Number of tri patches. */
    self.numQuadPatches: "RwUInt32" = None
    /**<Number of quad patches. */
    self.numTexCoordSets: "RwUInt32" = None
    /**<Number of sets of texture coordinates. */

RpPatchMesh = struct RpPatchMesh
#
# \ingroup rppatch
# \struct RpPatchMesh
# holds the control point data for a patch mesh. The patch mesh should be
# created with \ref RpPatchMeshCreate. The patch mesh should be locked with
# \ref RpPatchMeshLock before the data is edited. Quadrilateral and triangle
# patches can be defined from the control points with
# \ref RpPatchMeshSetQuadPatch and \ref RpPatchMeshSetTriPatch respectively.
# The patch mesh should be unlocked with \ref RpPatchMeshUnlock before it is
# added to an \ref RpAtomic with \ref RpPatchAtomicSetPatchMesh.
#
# \see RpPatchMeshDefinition
@dataclass  # was a struct
class RpPatchMesh:
    self.positions: "RwV3d" = None
    /**<Control point positions. */
    self.normals: "RwV3d" = None
    /**<Control point normals. */
    self.preLightColors: "RwRGBA" = None
    /**<Control point pre-light colors. */
    self.texCoords = [None] * rwMAXTEXTURECOORDS  # was RwTexCoords[rwMAXTEXTURECOORDS]
    # <Control point texture coordinates.
    self.definition: "RpPatchMeshDefinition" = None
    /**<Patch mesh definition data. */

RpQuadPatch = struct RpQuadPatch
#
# \ingroup rppatch
# \struct RpQuadPatch
# holds the control point indices for a quadrilateral patch. There are
# \ref rpQUADPATCHNUMCONTROLINDICES indices for a quadrilateral patch.
#
# \see RpPatchMeshSetQuadPatch
@dataclass  # was a struct
class RpQuadPatch:
    self.cpIndices = [None] * rpQUADPATCHNUMCONTROLINDICES  # was RwUInt32[rpQUADPATCHNUMCONTROLINDICES]
    /**<Control point
    indices. */

RpTriPatch = struct RpTriPatch
#
# \ingroup rppatch
# \struct RpTriPatch
# holds the control point indices for a triangle patch. There are
# \ref rpTRIPATCHNUMCONTROLINDICES indices for a triangular patch.
#
# \see RpPatchMeshSetTriPatch
@dataclass  # was a struct
class RpTriPatch:
    self.cpIndices = [None] * rpTRIPATCHNUMCONTROLINDICES  # was RwUInt32[rpTRIPATCHNUMCONTROLINDICES]
    /**<Control point
    indices. */

RpPatchLODRange = struct RpPatchLODRange
#
# \ingroup rppatch
# \struct RpPatchLODRange
# holds the variables used by the default atomic LOD call back function.
@dataclass  # was a struct
class RpPatchLODRange:
    self.minLod: "RwUInt32" = None
    /**<Minimum LOD value. */
    self.maxLod: "RwUInt32" = None
    /**<Maximum LOD value. */
    self.minRange: "RwReal" = None
    /**<Minimum LOD range. */
    self.maxRange: "RwReal" = None
    /**<Maximum LOD range. */

#
# \ingroup rppatch
# \ref RpPatchLODUserData
# typedef for the user data passed to the \ref RpPatchLODCallBack
# function which calculates the atomics' LOD.
#
# \see RpPatchAtomicSetPatchLODCallBack
# \see RpPatchAtomicGetPatchLODCallBack
RpPatchLODUserData = void

#
# \ingroup rppatch
# \ref RpPatchLODCallBack
# typedef for the patch atomic LOD calculation function.
#
# \param atomic   Pointer to atomic for which the LOD value is being
# calculated
# \param userData Pointer to the user supplied data
#
# \return LOD of the atomic in the range \ref rpPATCHLODMINVALUE and
# \ref rpPATCHLODMAXVALUE (or \ref rpPATCHSKINLODMAXVALUE if
# atomic is skinned.)
#
# \see RpPatchAtomicSetPatchLODCallBack
# \see RpPatchAtomicGetPatchLODCallBack
# typedef RwUInt32 (* RpPatchLODCallBack)( RpAtomic *atomic, RpPatchLODUserData userData )

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # ---------------------------------------------------------------------------
    # -   Plugin functions                                                      -*
    # ---------------------------------------------------------------------------
    void: "extern" = None
    RpPatchGeometrySetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    void: "extern" = None
    RpPatchAtomicSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )


    RwBool: "extern" = None
    RpPatchPluginAttach(void)

    # ---------------------------------------------------------------------------
    # -   Patch Mesh functions                                                  -*
    # ---------------------------------------------------------------------------
    extern RpPatchMesh *
    RpPatchMeshCreate( RwUInt32 numQuadPatches, RwUInt32 numTriPatches, RwUInt32 numControlPoints, RwUInt32 definitionFlag )

    RwBool: "extern" = None
    RpPatchMeshDestroy( RpPatchMesh *patchMesh )

    extern RpPatchMesh *
    RpPatchMeshLock( RpPatchMesh *patchMesh, RwUInt32 lockMode )

    extern RpPatchMesh *
    RpPatchMeshUnlock( RpPatchMesh *patchMesh )

    # ---------------------------------------------------------------------------
    # -   Patch mesh helper functions                                           -*
    # ---------------------------------------------------------------------------

    extern RpPatchMesh *
    RpPatchMeshTransform( RpPatchMesh *patchMesh, const RwMatrix *matrix )

    # ---------------------------------------------------------------------------
    RpPatchMeshGetFlagsMacro = lambda patchMesh: None
    (patchMesh.definition.flag)

    RpPatchMeshSetFlagsMacro = lambda patchMesh, flags: None
    (patchMesh.definition.flag = flags)

    RpPatchMeshGetNumControlPointsMacro = lambda patchMesh: None
    (patchMesh.definition.numControlPoints)

    RpPatchMeshGetNumTriPatchesMacro = lambda patchMesh: None
    (patchMesh.definition.numTriPatches)

    RpPatchMeshGetNumQuadPatchesMacro = lambda patchMesh: None
    (patchMesh.definition.numQuadPatches)

    RpPatchMeshGetNumTexCoordSetsMacro = lambda patchMesh: None
    (patchMesh.definition.numTexCoordSets)

    RpPatchMeshGetPositionsMacro = lambda patchMesh: None
    (patchMesh.positions)

    RpPatchMeshGetNormalsMacro = lambda patchMesh: None
    (patchMesh.normals)

    RpPatchMeshGetPreLightColorsMacro = lambda patchMesh: None
    (patchMesh.preLightColors)

    RpPatchMeshGetTexCoordsMacro = lambda patchMesh, index: None
    (patchMesh.texCoords[index - 1])
    # ---------------------------------------------------------------------------

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    # ---------------------------------------------------------------------------
    RwUInt32: "extern" = None
    RpPatchMeshGetFlags( const RpPatchMesh *patchMesh )

    extern RpPatchMesh *
    RpPatchMeshSetFlags( RpPatchMesh *patchMesh, RwUInt32 flags )

    RwUInt32: "extern" = None
    RpPatchMeshGetNumControlPoints( const RpPatchMesh *patchMesh )

    RwUInt32: "extern" = None
    RpPatchMeshGetNumTriPatches( const RpPatchMesh *patchMesh )

    RwUInt32: "extern" = None
    RpPatchMeshGetNumQuadPatches( const RpPatchMesh *patchMesh )

    RwUInt32: "extern" = None
    RpPatchMeshGetNumTexCoordSets( const RpPatchMesh *patchMesh )

    extern RwV3d *
    RpPatchMeshGetPositions( const RpPatchMesh *patchMesh )

    extern RwV3d *
    RpPatchMeshGetNormals( const RpPatchMesh *patchMesh )

    extern RwRGBA *
    RpPatchMeshGetPreLightColors( const RpPatchMesh *patchMesh )

    extern RwTexCoords *
    RpPatchMeshGetTexCoords( const RpPatchMesh *patchMesh, RwTextureCoordinateIndex index )
    # ---------------------------------------------------------------------------

    # #else /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # ---------------------------------------------------------------------------
    RpPatchMeshGetFlags = lambda patchMesh: None
    def RpPatchMeshGetFlagsMacro(patchMesh):

        RpPatchMeshSetFlags = lambda patchMesh, flags: None
        def RpPatchMeshSetFlagsMacro(patchMesh, flags):

            RpPatchMeshGetNumControlPoints = lambda patchMesh: None
            def RpPatchMeshGetNumControlPointsMacro(patchMesh):

                RpPatchMeshGetNumTriPatches = lambda patchMesh: None
                def RpPatchMeshGetNumTriPatchesMacro(patchMesh):

                    RpPatchMeshGetNumQuadPatches = lambda patchMesh: None
                    def RpPatchMeshGetNumQuadPatchesMacro(patchMesh):

                        RpPatchMeshGetNumTexCoordSets = lambda patchMesh: None
                        def RpPatchMeshGetNumTexCoordSetsMacro(patchMesh):

                            RpPatchMeshGetPositions = lambda patchMesh: None
                            def RpPatchMeshGetPositionsMacro(patchMesh):

                                RpPatchMeshGetNormals = lambda patchMesh: None
                                def RpPatchMeshGetNormalsMacro(patchMesh):

                                    RpPatchMeshGetPreLightColors = lambda patchMesh: None
                                    def RpPatchMeshGetPreLightColorsMacro(patchMesh):

                                        RpPatchMeshGetTexCoords = lambda patchMesh, index: None
                                        def RpPatchMeshGetTexCoordsMacro(patchMesh, index):
                                            # ---------------------------------------------------------------------------

                                            # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

                                            # ---------------------------------------------------------------------------
                                            # -   Patch streaming functions                                             -*
                                            # ---------------------------------------------------------------------------
                                            RwUInt32: "extern" = None
    RpPatchMeshStreamGetSize( const RpPatchMesh *patchMesh )

    extern RpPatchMesh *
    RpPatchMeshStreamRead( RwStream *stream )

    extern RpPatchMesh *
    _rpPatchMeshStreamReadNoChunk( RwStream *stream )

    extern const RpPatchMesh *
    RpPatchMeshStreamWrite( const RpPatchMesh *patchMesh, RwStream *stream )

    # ---------------------------------------------------------------------------
    # -   Patch Mesh patch functions                                            -*
    # ---------------------------------------------------------------------------
    extern RpPatchMesh *
    RpPatchMeshSetQuadPatch( RpPatchMesh *patchMesh, RwUInt32 quadIndex, RpQuadPatch *quadPatch )

    extern RpPatchMesh *
    RpPatchMeshSetTriPatch( RpPatchMesh *patchMesh, RwUInt32 triIndex, RpTriPatch *triPatch )

    extern const RpQuadPatch *
    RpPatchMeshGetQuadPatch( const RpPatchMesh *patchMesh, RwUInt32 quadIndex )

    extern const RpTriPatch *
    RpPatchMeshGetTriPatch( const RpPatchMesh *patchMesh, RwUInt32 triIndex )

    # ---------------------------------------------------------------------------
    # -   Patch Mesh material functions                                         -*
    # ---------------------------------------------------------------------------
    extern RpPatchMesh *
    RpPatchMeshSetQuadPatchMaterial( RpPatchMesh *patchMesh, RwUInt32 quadIndex, RpMaterial *material )

    extern RpPatchMesh *
    RpPatchMeshSetTriPatchMaterial( RpPatchMesh *patchMesh, RwUInt32 triIndex, RpMaterial *material )

    extern RpMaterial *
    RpPatchMeshGetQuadPatchMaterial( const RpPatchMesh *patchMesh, RwUInt32 quadIndex )

    extern RpMaterial *
    RpPatchMeshGetTriPatchMaterial( const RpPatchMesh *patchMesh, RwUInt32 triIndex )

    extern const RpPatchMesh *
    RpPatchMeshForAllMaterials( const RpPatchMesh *patchMesh, RpMaterialCallBack callBack, void *userData )

    RwUInt32: "extern" = None
    RpPatchMeshGetNumMaterials( const RpPatchMesh *patchMesh )

    extern RpMaterial *
    RpPatchMeshGetMaterial( const RpPatchMesh *patchMesh, RwUInt32 materialIndex )

    # ---------------------------------------------------------------------------
    # -   Patch Skin functions                                                  -*
    # ---------------------------------------------------------------------------
    # #if (defined(RPSKIN_H))

    extern RpSkin *
    RpPatchMeshGetSkin( RpPatchMesh *patchMesh )

    extern RpPatchMesh *
    RpPatchMeshSetSkin( RpPatchMesh *patchMesh, RpSkin *skin )

    # #endif /* (defined(RPSKIN_H)) */

    # ---------------------------------------------------------------------------
    # -   Patch Atomic functions                                                -*
    # ---------------------------------------------------------------------------
    extern RpAtomic *
    RpPatchAtomicSetPatchMesh( RpAtomic *atomic, RpPatchMesh *patchMesh )

    extern RpPatchMesh *
    RpPatchAtomicGetPatchMesh( const RpAtomic *atomic )

    # ---------------------------------------------------------------------------
    # -   Patch Atomic LOD functions                                            -*
    # ---------------------------------------------------------------------------
    RwBool: "extern" = None
    RpPatchAtomicSetPatchLODCallBack( RpAtomic *atomic, RpPatchLODCallBack callback, RpPatchLODUserData userData )

    RwBool: "extern" = None
    RpPatchAtomicGetPatchLODCallBack( const RpAtomic *atomic, RpPatchLODCallBack *callback, RpPatchLODUserData *userData )

    # ---------------------------------------------------------------------------
    # -   Patch default LOD range                                               -*
    # ---------------------------------------------------------------------------
    RwBool: "extern" = None
    RpPatchSetDefaultLODCallBackRange( RpPatchLODRange *lodRange )

    RwBool: "extern" = None
    RpPatchGetDefaultLODCallBackRange( RpPatchLODRange *lodRange )

    # ---------------------------------------------------------------------------
    # -   Patch pipeline                                                        -*
    # ---------------------------------------------------------------------------

    #
    # \ingroup rppatch
    # \ref RpPatchType defines the different ways a patch atomic can be rendered.
    # Once a \ref RpPatchMesh has been attached to an \ref RpAtomic with
    # \ref RpPatchAtomicSetPatchMesh the atomic must be setup with the correct
    # rendering pipeline with \ref RpPatchAtomicSetType .
    #
    # The patch plugin makes no assumptions about how to render the
    # patch atomics. Once an \ref RpPatchMesh has been attached to an
    # \ref RpAtomic it is necessary to attach a suitable patch
    # rendering pipeline. The patch plugin supports four different
    # rendering types, these are defined in the \ref RpPatchType
    # enumeration:
    # \li \ref rpPATCHTYPEGENERIC
    # The patch \ref RpAtomic will be rendered with the
    # default generic patch rendering pipeline.
    # \li \ref rpPATCHTYPESKIN
    # The patch \ref RpAtomic will be rendered with a
    # custom pipeline for rendering skinning patches. Make sure
    # an \ref RpSkin has been attached to the \ref RpPatchMesh
    # and an \ref RpHAnimHierarchy has been attached to the
    # \ref RpAtomic.
    # \li \ref rpPATCHTYPEMATFX
    # The patch \ref RpAtomic will be rendered with a
    # custom pipeline for rendering the material effects
    # of patches. The
    # patch matfx pipeline supports all the material effects
    # defined in the \ref rpmatfx plugin. The patches
    # materials should be setup as usual.
    # \li \ref rpPATCHTYPESKINMATFX
    # The patch \ref RpAtomic will be rendered with a
    # custom skinned material effects patch rendering pipeline.
    # The \ref RpPatchMesh, \ref RpAtomic and the patches'
    # \ref RpMaterial's must be setup correctly.
    class RpPatchType(IntEnum):
        rpNAPATCHTYPE = 0
        /**<Invalid patch pipeline.                   */ = auto()
        rpPATCHTYPEGENERIC = 1
        /**<Generic patch rendering.                  */ = auto()
        rpPATCHTYPESKIN = 2
        /**<Skinned patch rendering.                  */ = auto()
        rpPATCHTYPEMATFX = 3
        /**<Material effects patch rendering.         */ = auto()
        rpPATCHTYPESKINMATFX = 4
        /**<Skinned material effects patch rendering. */ = auto()
        rpPATCHTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
    RpPatchType = enum RpPatchType

    extern RpAtomic *
    RpPatchAtomicSetType( RpAtomic *atomic, RpPatchType type )

    RpPatchType: "extern" = None
    RpPatchAtomicGetType( const RpAtomic *atomic )

    # ---------------------------------------------------------------------------
    # #ifdef __cplusplus
# #endif /* __cplusplus */

# ---- start: c:/RW/Graphics/rwsdk/plugin/patch/d3d9/patchplatform.h----

#
# \defgroup rppatchd3d9 D3D9
# \ingroup rppatch
#
# D3D9 patch pipeline extension.


# ===========================================================================
# --- D3D9 Defines -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- D3D9 Global Types ------------------------------------------------------*
# ===========================================================================

#
# \ingroup rppatchd3d9
# \ref RpPatchD3D9Pipeline rendering pipelines available within the
# \ref rppatch plugin. Use \ref RpPatchGetD3D9Pipeline to retrieve
# the \ref RxPipeline s.
class RpPatchD3D9Pipeline(IntEnum):
    rpPATCHD3D9PIPELINEGENERIC = 0
    /**<D3D9 generic = auto()
    patch rendering pipeline.        */ = auto()
    rpPATCHD3D9PIPELINEMATFX = 1
    /**<D3D9 material effect = auto()
    (single set of texture coordinates) = auto()
    patch rendering pipeline.        */ = auto()
    rpPATCHD3D9PIPELINESKINNED = 2
    /**<D3D9 skinned = auto()
    patch rendering pipeline.        */ = auto()
    rpPATCHD3D9PIPELINESKINMATFX = 3
    /**<D3D9 skinned material effect = auto()
    (single set of texture coordinates) = auto()
    patch rendering pipeline.        */ = auto()
    rpPATCHD3D9PIPELINEMAX = auto()
    rpPATCHD3D9PIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpPatchD3D9Pipeline = enum RpPatchD3D9Pipeline

# ===========================================================================
# --- D3D9 Plugin API Functions ----------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # ---------------------------------------------------------------------------

    extern RxPipeline *
    RpPatchGetD3D9Pipeline( RpPatchD3D9Pipeline d3d9Pipeline )

    # ---------------------------------------------------------------------------
    # #ifdef __cplusplus
# #endif /* __cplusplus */

# ---- end: c:/RW/Graphics/rwsdk/plugin/patch/d3d9/patchplatform.h----

# #endif /* RPPATCH_H */
