# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/null/skinplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/null/skinplatform.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
# -  Purpose :   Null Patch pipeline extension                           -*
# -                                                                         -*
# ===========================================================================

# #ifndef SKINPLATFORM_H  (preprocessor? i barely know her)
SKINPLATFORM_H = True

# RWPUBLIC

#
# \defgroup rpskinnull Null
# \ingroup rpskin
#
# Null skin pipeline extension.

#
# \defgroup rpskinnullrestrictions Restrictions
# \ingroup rpskinnull
#
# NULL skin pipeline restrictions.

#
# \defgroup rpskinbonelimit Bone limit
# \ingroup rpskinnullrestrictions
#
# \par Bone limit
# TODO!
# BLAH \ref rtskinsplit Toolkit
#

# RWPUBLICEND

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# RWPUBLIC

# ===========================================================================
# --- Null Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Null Global Types --------------------------------------------------*
# ===========================================================================

#
# \ingroup rpskinnull
# \ref RpSkinNullPipeline rendering pipelines available within the
# \ref RpSkin plugin. Use \ref RpSkinGetNullPipeline to retrieve
# the \ref RxPipeline s.
class RpSkinNullPipeline(IntEnum):
    rpNASKINNULLPIPELINE = 0
    rpSKINNULLPIPELINEGENERIC = auto()
    # <Null skin dummy pipeline.
    rpSKINNULLPIPELINEMATFX = auto()
    # <Null material effect skin dummy pipeline.
    rpSKINNULLPIPELINETOON = auto()
    # <Null toon skin dummy pipeline.
    rpSKINNULLPIPELINEMATFXTOON = auto()
    # <Null matfx toon skin dummy pipeline.
    rpSKINNULLPIPELINEMAX = auto()
    rpSKINNULLPIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpSkinNullPipeline = enum RpSkinNullPipeline

# ===========================================================================
# --- PS2 Plugin API Functions ----------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */
    # ---------------------------------------------------------------------------

    extern RxPipeline *
    RpSkinGetNullPipeline( RpSkinNullPipeline nullPipeline )

    # ---------------------------------------------------------------------------
    # #ifdef __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* SKINPLATFORM_H */
