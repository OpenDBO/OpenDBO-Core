# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/d3d8/patchplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatch/d3d8/patchplatform.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   patchplatform.h                                            -*
# -                                                                         -*
# -  Purpose :   D3D8 Patch pipeline extension                               -*
# -                                                                         -*
# ===========================================================================

# #ifndef PATCHPLATFORM_H  (preprocessor? i barely know her)
PATCHPLATFORM_H = True

# #ifndef RPPATCH_H

# RWPUBLIC

#
# \defgroup rppatchd3d8 D3D8
# \ingroup rppatch
#
# D3D8 patch pipeline extension.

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
# --- D3D8 Defines -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- D3D8 Global Types ------------------------------------------------------*
# ===========================================================================

#
# \ingroup rppatchd3d8
# \ref RpPatchD3D8Pipeline rendering pipelines available within the
# \ref rppatch plugin. Use \ref RpPatchGetD3D8Pipeline to retrieve
# the \ref RxPipeline s.
class RpPatchD3D8Pipeline(IntEnum):
    rpPATCHD3D8PIPELINEGENERIC = 0
    /**<D3D8 generic = auto()
    patch rendering pipeline.        */ = auto()
    rpPATCHD3D8PIPELINEMATFX = 1
    /**<D3D8 material effect = auto()
    (single set of texture coordinates) = auto()
    patch rendering pipeline.        */ = auto()
    rpPATCHD3D8PIPELINESKINNED = 2
    /**<D3D8 skinned = auto()
    patch rendering pipeline.        */ = auto()
    rpPATCHD3D8PIPELINESKINMATFX = 3
    /**<D3D8 skinned material effect = auto()
    (single set of texture coordinates) = auto()
    patch rendering pipeline.        */ = auto()
    rpPATCHD3D8PIPELINEMAX = auto()
    rpPATCHD3D8PIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpPatchD3D8Pipeline = enum RpPatchD3D8Pipeline

# ===========================================================================
# --- D3D8 Plugin API Functions ----------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # ---------------------------------------------------------------------------

    extern RxPipeline *
    RpPatchGetD3D8Pipeline( RpPatchD3D8Pipeline d3d8Pipeline )

    # ---------------------------------------------------------------------------
    # #ifdef __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* !RPPATCH_H */

# #endif /* PATCHPLATFORM_H */
