# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/null/patchplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/null/patchplatform.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   patchplatform.h                                            -*
# -                                                                         -*
# -  Purpose :   Platform Patch pipeline extension                          -*
# -                                                                         -*
# ===========================================================================

# #ifndef PATCHPLATFORM_H  (preprocessor? i barely know her)
PATCHPLATFORM_H = True

# #ifndef RPPATCH_H

# RWPUBLIC

#
# \defgroup rppatchnull Null
# \ingroup rppatch
#
# Null patch pipeline extension.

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
# --- Null Defines ----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Null Global Types -----------------------------------------------------*
# ===========================================================================

#
# \ingroup rppatchnull
# \ref RpPatchNullPipeline dummy pipelines available within the
# RpPatch plugin. Use \ref RpPatchGetNullPipeline to retrieve
# the \ref RxPipeline s.
class RpPatchNullPipeline(IntEnum):
    rpNAPATCHNULLPIPELINE = 0
    rpPATCHNULLPIPELINEGENERIC = 1
    /**<Null generic = auto()
    patch dummy pipeline.          */ = auto()
    rpPATCHNULLPIPELINEMATFX = 2
    /**<Null material effect = auto()
    patch dummy pipeline.          */ = auto()
    rpPATCHNULLPIPELINESKINNED = 3
    /**<Null skinned = auto()
    patch dummy pipeline.          */ = auto()
    rpPATCHNULLPIPELINESKINMATFX = 4
    /**<Null skinned material effect = auto()
    patch dummy pipeline.          */ = auto()
    rpPATCHNULLPIPELINEMAX = auto()
    rpPATCHNULLPIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpPatchNullPipeline = enum RpPatchNullPipeline

# ===========================================================================
# --- PS2 Plugin API Functions ----------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # ---------------------------------------------------------------------------

    extern RxPipeline *
    RpPatchGetNullPipeline( RpPatchNullPipeline nullPipeline )

    # ---------------------------------------------------------------------------
    # #ifdef __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* !RPPATCH_H */

# #endif /* PATCHPLATFORM_H */
