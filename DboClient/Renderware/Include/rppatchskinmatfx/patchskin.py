# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/patchskin.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/patchskin.c` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   patchskin.c                                                -*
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

from rpskin import *  # noqa: F403 (it is fine)
from rppatch import *  # noqa: F403 (it is fine)

from patchatomic import *  # noqa: F403 (it is fine)
from patchgeometry import *  # noqa: F403 (it is fine)
from patchskin import *  # noqa: F403 (it is fine)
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
# _rpPatchSkinGeometryGetSkin
#
# Returns the geometry's skin.
#
# Inputs : geometry - RpGeometry to get the skin from.
# Outputs : RpSkin - Skin attached to the geometry.
RpSkin *
_rpPatchSkinGeometryGetSkin( RpGeometry *geometry )
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpPatchSkinGeometryGetSkin"))
    RWASSERT(None != geometry)

    skin = RpSkinGeometryGetSkin(geometry)

    RWRETURN(skin)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rppatch
# \ref RpPatchMeshGetSkin
# is used to retrieve the \ref RpSkin attached to the patch mesh.
#
# The patch plugin must be attached before using this function.
# The skin plugin must also be attached before using this function.
#
# \param patchMesh Pointer to the patch mesh containing the skin.
#
# \return Returns a pointer to the \ref RpSkin if successful, or
# NULL otherwise.
#
# \see RpPatchMeshSetSkin
# \see RpPatchAtomicSetPatchMesh
# \see RpPatchAtomicGetPatchMesh
# \see RpSkinCreate
RpSkin *
def RpPatchMeshGetSkin(patchMesh):
    geometryData: "PatchGeometryData" = None
    mesh: "PatchMesh" = None
    skin: "RpSkin" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshGetSkin"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)

    mesh = _rpPatchMeshGetInternal(patchMesh)
    RWASSERT(None != mesh)

    geometryData = PATCHGEOMETRYGETDATA(mesh.geometry)
    RWASSERT(None != geometryData)

    skin = geometryData.skin

    RWRETURN(skin)

#
# \ingroup rppatch
# \ref RpPatchMeshSetSkin
# is used to attach the \ref RpSkin to the specified patch mesh. The skin
# data is used during rendering to skin the patch mesh.
#
# The patch plugin and the skin plugin must be attached before using
# this function.
#
# \param patchMesh Pointer to the patch mesh.
# \param skin      Pointer to the skin to attach.
#
# \return Returns a pointer to the patch mesh if successful, or NULL
# otherwise.
#
# \see RpPatchMeshGetSkin
# \see RpPatchAtomicSetPatchMesh
# \see RpPatchAtomicGetPatchMesh
# \see RpSkinCreate
RpPatchMesh *
def RpPatchMeshSetSkin(patchMesh, skin):
    mesh: "PatchMesh" = None
    geometryData: "PatchGeometryData" = None

    RWAPIFUNCTION(RWSTRING("RpPatchMeshSetSkin"))
    RWASSERT(0 < _rpPatchGlobals.module.numInstances)
    RWASSERT(None != patchMesh)

    mesh = _rpPatchMeshGetInternal(patchMesh)
    RWASSERT(None != mesh)

    geometryData = PATCHGEOMETRYGETDATA(mesh.geometry)
    RWASSERT(None != geometryData)

    geometryData.skin = skin

    mesh.geometry = RpSkinGeometrySetSkin(mesh.geometry, skin)
    RWASSERT(None != mesh.geometry)

    RWRETURN(patchMesh)
