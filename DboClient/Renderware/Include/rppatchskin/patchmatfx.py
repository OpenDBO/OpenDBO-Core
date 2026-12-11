# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskin/patchmatfx.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskin/patchmatfx.c` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   patchmatfx.c                                               -*
# -                                                                         -*
# -  Purpose :   Matfx patch handling.                                      -*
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
from patchmatfx import *  # noqa: F403 (it is fine)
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
# _rpPatchMeshSearchForEffect
#
# Works through the patch meshes materials searching for the first material
# effect.
#
# Inputs : patchMesh - RpPatchMesh we should search.
#
# Outputs: RpMatFXMaterialFlags - First effect found, or rpMATFXEFFECTNULL
# if none.
RpMatFXMaterialFlags
_rpPatchMeshSearchForEffect(RpPatchMesh *patchMesh)
    iMaterial: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpPatchMeshSearchForEffect"))
    RWASSERT(None != patchMesh)

    # Search the materials for effects.
    for iMaterial in range(0, RpPatchMeshGetNumMaterials(patchMesh)):
        effect: "RpMatFXMaterialFlags" = None
        material: "RpMaterial" = None

        material = RpPatchMeshGetMaterial(patchMesh, iMaterial)
        RWASSERT(None != material)

        effect = RpMatFXMaterialGetEffects(material)

        if effect != rpMATFXEFFECTNULL:
            RWRETURN(effect)

    RWRETURN(rpMATFXEFFECTNULL)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
