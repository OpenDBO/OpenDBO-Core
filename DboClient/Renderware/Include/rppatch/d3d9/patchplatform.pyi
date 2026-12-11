# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/d3d9/patchplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatch/d3d9/patchplatform.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   patchplatform.h                                            -*
# -                                                                         -*
# -  Purpose :   D3D9 Patch pipeline extension                               -*
# -                                                                         -*
# ===========================================================================

# #ifndef PATCHPLATFORM_H  (preprocessor? i barely know her)
PATCHPLATFORM_H = True

# #ifndef RPPATCH_H

# RWPUBLIC

#
# \defgroup rppatchd3d9 D3D9
# \ingroup rppatch
#
# D3D9 patch pipeline extension.

# RWPUBLICEND

# #endif /* !RPPATCH_H */

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# #ifndef RPPATCH_H

# RWPUBLIC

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

# RWPUBLICEND

# #endif /* !RPPATCH_H */

# #endif /* PATCHPLATFORM_H */
