# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/null/matfxplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/null/matfxplatform.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RpMatFX Null platform specific header.

# #ifndef MATFXPLATFORM_H  (preprocessor? i barely know her)
MATFXPLATFORM_H = True

# RWPUBLIC

#
# \defgroup rpmatfxnull Null
# \ingroup rpmatfx
#
# Null specific documentation.

from multiTexEffect import *  # noqa: F403 (it is fine)
from multiTex import *  # noqa: F403 (it is fine)

#
# \ingroup rpmatfxnull
# \ref RpMatFXNullPipeline
class RpMatFXNullPipeline(IntEnum):
    rpNAMATFXNULLPIPELINE = 0
    rpMATFXNULLPIPELINEMATFX = 1
    /**<Null material effect rendering pipeline. */ = auto()
    rpMATFXNULLPIPELINEMAX = auto()
    rpMATFXNULLPIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpMatFXNullPipeline = enum RpMatFXNullPipeline

# ===========================================================================
# --- Functions -------------------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxPipeline *
    RpMatFXGetNullPipeline( RpMatFXNullPipeline nullPipeline )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* MATFXPLATFORM_H */
