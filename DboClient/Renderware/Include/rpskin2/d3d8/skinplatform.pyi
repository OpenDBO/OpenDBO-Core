# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/d3d8/skinplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/d3d8/skinplatform.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   skinplatform.h                                             -*
# -                                                                         -*
# -  Purpose :   D3D8 Patch pipeline extension                               -*
# -                                                                         -*
# ===========================================================================

# #ifndef SKINPLATFORM_H  (preprocessor? i barely know her)
SKINPLATFORM_H = True

# RWPUBLIC

#
# \defgroup rpskind3d8 D3D8
# \ingroup rpskin
#
# D3D8 skin pipeline extension.

#
# \defgroup rpskind3d8features Features
# \ingroup rpskind3d8
#
# D3D8 skin pipeline features.

#
# \defgroup rpskind3d8restrictions Restrictions
# \ingroup rpskind3d8
#
# D3D8 skin pipeline restrictions.

#
# \defgroup rpskinbonelimit Bone limit
# \ingroup rpskind3d8restrictions
#
# \par Bone limit
# The bone limit is 256 as skinning is performed on the CPU.
#

# RWPUBLICEND

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# RWPUBLIC

# ===========================================================================
# --- D3D8 Defines -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- D3D8 Global Types ------------------------------------------------------*
# ===========================================================================

#
# \ingroup rpskind3d8
# \ref RpSkinD3D8Pipeline rendering pipelines available within
# the \ref RpSkin plugin. Use \ref RpSkinGetD3D8Pipeline to
# retrieve the \ref RxPipeline's.
class RpSkinD3D8Pipeline(IntEnum):
    rpNASKIND3D8PIPELINE = 0
    rpSKIND3D8PIPELINEGENERIC = 1
    # <D3D8 generic skin rendering pipeline.
    rpSKIND3D8PIPELINEMATFX = 2
    # <D3D8 material effect skin rendering pipeline.
    rpSKIND3D8PIPELINETOON = 3
    # <D3D8 toon skin rendering pipeline.
    rpSKIND3D8PIPELINEMATFXTOON = 4
    # <D3D8 toon matfx skin rendering pipeline not supported
    rpSKIND3D8PIPELINEMAX = auto()
    rpSKIND3D8PIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpSkinD3D8Pipeline = enum RpSkinD3D8Pipeline

# ===========================================================================
# --- D3D8 Plugin API Functions ----------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # ---------------------------------------------------------------------------

    extern RxPipeline *
    RpSkinGetD3D8Pipeline( RpSkinD3D8Pipeline D3D8Pipeline )

    # ---------------------------------------------------------------------------
    # #ifdef __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* SKINPLATFORM_H */
