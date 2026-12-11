# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpdmorph/dmphgeom.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpdmorph/dmphgeom.h` (228 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# dmphgeom.h - delta morph geometry data and morph targets

# #if (!defined(_DMPHGEOM_H))  (preprocessor? i barely know her)
_DMPHGEOM_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# #if defined(PLATFORM_DATA)
from dmorphdata import *  # noqa: F403 (it is fine)
# #endif /* defined(PLATFORM_DATA) */

# ===========================================================================
# --- Defines ---------------------------------------------------------------*
# ===========================================================================

rpDMORPHRLEMAXPACKETSIZE = 127

# ===========================================================================
# --- Types -----------------------------------------------------------------*
# ===========================================================================

# RWPUBLIC
# --- rpDMorphRLE --------------------------------------------------------
#
# Contains the run length encoding of the delta data.
rpDMorphRLE = struct rpDMorphRLE

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphRLE:
    self.code: "RwUInt8" = None
    self.numCodeElements: "RwUInt32" = None
    self.numDataElements: "RwUInt32" = None
    self.data: "void" = None
# #endif /* (!defined(DOXYGEN)) */

# --- _RpDMorphTarget -------------------------------------------------------

#
# \ingroup rpdmorph
# \struct RpDMorphTarget
# Delta morph target object for defining a target for
# a base geometry.
# This should be considered an opaque type.
# Use the RpDMorphGeometry and RpDMorphTarget API
# functions to access.
RpDMorphTarget = struct RpDMorphTarget

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpDMorphTarget:
    # --- DMorphTarget ---
    self.geometry: "RpGeometry" = None
    self.name: "RwChar" = None
    self.flags: "RwUInt32" = None
    self.lockFlags: "RwUInt32" = None
    self.rle: "rpDMorphRLE" = None
    # --- DMorphGeometry ---
    self.vertices: "RwV3d" = None
    self.normals: "RwV3d" = None
    self.preLightColors: "RwRGBA" = None
    self.texCoords: "RwTexCoords" = None
    # --- Bounding sphere ---
    self.boundingSphere: "RwSphere" = None
# #endif /* (!defined(DOXYGEN)) */

# --- rpDMorphGeometryData -------------------------------------------------
#
# This is an extension to RpGeometry. This defines the number of
# DMorphTargets.
rpDMorphGeometryData = struct rpDMorphGeometryData

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpDMorphGeometryData:
    # --- DMorphTargets ---
    self.numDMorphTargets: "RwUInt32" = None
    self.dMorphTargets: "RpDMorphTarget" = None

    # --- Current morph state of the geometry ---
    self.currValues: "RwReal" = None

    # #if defined(PLATFORM_DATA)
    # --- Render callback chaining ---
    self.platformData: "DMorphPlatformData" = None
    # #endif /* defined(PLATFORM_DATA) */
# #endif /* (!defined(DOXYGEN)) */

# ===========================================================================
# --- Macros ----------------------------------------------------------------*
# ===========================================================================

# --- Geometry data ---
RPDMORPHGEOMETRYGETDATA = lambda geometry: None
((rpDMorphGeometryData **) \ ((geometry)+ \ (rpDMorphGeometryDataOffset)))

RPDMORPHGEOMETRYGETCONSTDATA = lambda geometry: None
((const rpDMorphGeometryData * const *) \ ((geometry)+ \ (rpDMorphGeometryDataOffset)))
# RWPUBLICEND

# --- Geometry Macros ---
#
# These are defined to try and minimize any pain when the Morphing is
# fully removed from the RpWorld.
RPDMORPHGEOMETRYGETVERTICES = lambda geometry: None
((geometry).morphTarget.verts)

RPDMORPHGEOMETRYGETNORMALS = lambda geometry: None
((geometry).morphTarget.normals)

RPDMORPHGEOMETRYGETPRELIGHTCOLORS = lambda geometry: None
((geometry).preLitLum)

RPDMORPHGEOMETRYGETTEXCOORDS = lambda geometry: None
((geometry).texCoords[0])

RPDMORPHGEOMETRYGETBOUNDINGSPHERE = lambda geometry: None
((geometry).morphTarget.boundingSphere)

RPDMORPHGEOMETRYGETNUMBEROFVERTICES = lambda geometry: None
((geometry).numVertices)


# RWPUBLIC
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # RWPUBLICEND

    # RWPUBLIC
    # ===========================================================================
    # --- Global variables ------------------------------------------------------*
    # ===========================================================================

    rpDMorphGeometryDataOffset: "RwInt32" = None
    # RWPUBLICEND

    # ===========================================================================
    # --- Internal plugin functions ---------------------------------------------*
    # ===========================================================================
    extern RwBool _rpDMorphGeometryPluginAttach(void)

    # --- DMorphTarget functions ------------------------------------------------
    #
    # These functios work on the DMorphGeometry level.
    # Each DMorphGeometry has a list of DMorphTargets.

    # RWPUBLIC
    # ===========================================================================
    # --- Plugin API Functions --------------------------------------------------*
    # ===========================================================================

    # --- DMorphGeometry functions ----------------------------------------------
    #
    # These functios work on the DMorphGeometry level.
    # Each DMorphGeometry has a list of DMorphTargets.
    extern RpGeometry *
    RpDMorphGeometryCreateDMorphTargets( RpGeometry *geometry, RwUInt32 number )

    extern RpGeometry *
    RpDMorphGeometryDestroyDMorphTargets( RpGeometry *geometry )

    extern RpGeometry *
    RpDMorphGeometryAddDMorphTarget( RpGeometry *geometry, RwUInt32 index, RwV3d *vertices, RwV3d *normals, RwRGBA *preLightColors, RwTexCoords *texCoords, RwUInt32 flags )

    extern RpGeometry *
    RpDMorphGeometryRemoveDMorphTarget( RpGeometry *geometry, RwUInt32 index )

    extern RpDMorphTarget *
    RpDMorphGeometryGetDMorphTarget( const RpGeometry *geometry, RwUInt32 index )

    RwUInt32: "extern" = None
    RpDMorphGeometryGetNumDMorphTargets( const RpGeometry *geometry )

    extern RpGeometry *
    RpDMorphGeometryTransformDMorphTargets( RpGeometry *geometry, const RwMatrix *matrix )

    extern const RwSphere *
    RpDMorphTargetGetBoundingSphere( const RpDMorphTarget *dMorphTarget )

    extern RpDMorphTarget *
    RpDMorphTargetSetName( RpDMorphTarget *dMorphTarget, RwChar *name )

    extern RwChar *
    RpDMorphTargetGetName( RpDMorphTarget *dMorphTarget )

    RpGeometryFlag: "extern" = None
    RpDMorphTargetGetFlags( RpDMorphTarget *dMorphTarget )

    # #ifdef __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* _DMPHGEOM_H */
