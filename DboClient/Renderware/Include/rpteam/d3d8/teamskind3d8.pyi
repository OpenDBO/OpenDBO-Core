# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teamskind3d8.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teamskind3d8.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef TEAMSKIND3D8_H  (preprocessor? i barely know her)
TEAMSKIND3D8_H = True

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
_rpTeamD3D8MatrixTransposed = struct _rpTeamD3D8MatrixTransposed
@dataclass  # was a struct
class _rpTeamD3D8MatrixTransposed:
    RwReal right_x, up_x, at_x, pos_x
    RwReal right_y, up_y, at_y, pos_y
    RwReal right_z, up_z, at_z, pos_z
    RwReal right_w, up_w, at_w, pos_w

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

_rpTeamD3D8MaxBonesHardwareSupported: "RwUInt32" = None

_rpTeamD3D8projViewMatrix: "_rpTeamD3D8MatrixTransposed" = None

_rpTeamD3D8UsingVertexShader: "RwBool" = None
_rpTeamD3D8UsingLocalSpace: "RwBool" = None

_rpTeamD3D8UnlitSkinVertexShader: "RwUInt32" = None
_rpTeamD3D8UnlitNoFogSkinVertexShader: "RwUInt32" = None

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

void: "extern" = None
_rwTeamD3D8SkinMatrixMultiplyTranspose(_rpTeamD3D8MatrixTransposed *dstMat, const RwMatrix *matA, const _rpTeamD3D8MatrixTransposed *matB)

void: "extern" = None
_rpTeamD3D8SetVertexShaderMaterialColor(const RpMaterial *mat)

RwBool: "extern" = None
_rxTeamD3D8SkinnedAtomicAllInOneNode(RxPipelineNodeInstance *self, const RxPipelineNodeParam *params)

void: "extern" = None
_rpTeamD3D8UpdateLights(const RpTeam *team)

void: "extern" = None
_rxTeamD3D8AtomicLightingCallback(void *object)

extern RwMatrix *
_rpTeamSkinMatBlendUpdating( RpSkin *skin, RwFrame *frame, RpHAnimHierarchy *hierarchy, RwMatrix *matrixArray )

# #endif /* TEAMSKIND3D8_H */
