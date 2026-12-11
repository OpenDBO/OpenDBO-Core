# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/d3d9/matfxplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/d3d9/matfxplatform.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RpMatFX D3D9 platform specific header.

# #ifndef MATFXPLATFORM_H  (preprocessor? i barely know her)
MATFXPLATFORM_H = True

# RWPUBLIC

#
# \defgroup rpmatfxd3d9 D3D9
# \ingroup rpmatfx
#
# D3D9 specific documentation.

# RWPUBLICEND

#
# Include files
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Enum types

#
# \ingroup rpmatfxd3d9
# \ref RpMatFXD3D9Pipeline
class RpMatFXD3D9Pipeline(IntEnum):
    rpNAMATFXD3D9PIPELINE = 0
    rpMATFXD3D9ATOMICPIPELINE = 1
    /**<D3D9 atomic material effect rendering pipeline. */ = auto()
    rpMATFXD3D9WORLDSECTORPIPELINE = 2
    /**<D3D9 world sector material effect rendering pipeline. */ = auto()
    rpMATFXD3D9PIPELINEMAX = auto()
    rpMATFXD3D9PIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpMatFXD3D9Pipeline = enum RpMatFXD3D9Pipeline

#
# Global types

#
# Functions

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxPipeline *
    RpMatFXGetD3D9Pipeline( RpMatFXD3D9Pipeline d3d9Pipeline )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* MATFXPLATFORM_H */
