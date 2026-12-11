# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d9/teamskind3d9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d9/teamskind3d9.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMSKIND3D9_H  (preprocessor? i barely know her)
TEAMSKIND3D9_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpteam import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Global Variables ------------------------------------------------------*
# ===========================================================================

AmbientSaturated: "RwRGBAReal" = None

# ===========================================================================
# --- Private Global Types --------------------------------------------------*
# ===========================================================================
_rpTeamD3D9MatrixTransposed = struct _rpTeamD3D9MatrixTransposed
@dataclass  # was a struct
class _rpTeamD3D9MatrixTransposed:
    RwReal right_x, up_x, at_x, pos_x
    RwReal right_y, up_y, at_y, pos_y
    RwReal right_z, up_z, at_z, pos_z
    RwReal right_w, up_w, at_w, pos_w

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

_rpTeamD3D9MaxBonesHardwareSupported: "RwUInt32" = None

_rpTeamD3D9projViewMatrix: "_rpTeamD3D9MatrixTransposed" = None

_rpTeamD3D9UsingVertexShader: "RwBool" = None
_rpTeamD3D9UsingLocalSpace: "RwBool" = None

_rpTeamD3D9UnlitSkinVertexShader: "void" = None
_rpTeamD3D9UnlitNoFogSkinVertexShader: "void" = None

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

void: "extern" = None
_rwTeamD3D9SkinMatrixMultiplyTranspose(_rpTeamD3D9MatrixTransposed *dstMat, const RwMatrix *matA, const _rpTeamD3D9MatrixTransposed *matB)

void: "extern" = None
_rpTeamD3D9SetVertexShaderMaterialColor(const RpMaterial *mat)

RwBool: "extern" = None
_rxTeamD3D9SkinnedAtomicAllInOneNode(RxPipelineNodeInstance *self, const RxPipelineNodeParam *params)

void: "extern" = None
_rpTeamD3D9UpdateLights(const RpTeam *team)

void: "extern" = None
_rxTeamD3D9AtomicLightingCallback(void *object)

extern RwMatrix *
_rpTeamSkinMatBlendUpdating( RpSkin *skin, RwFrame *frame, RpHAnimHierarchy *hierarchy, RwMatrix *matrixArray )

# #endif /* TEAMSKIND3D9_H */
