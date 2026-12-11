# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/d3d8/matfxplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/d3d8/matfxplatform.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RpMatFX D3D8 platform specific header.

# #ifndef MATFXPLATFORM_H  (preprocessor? i barely know her)
MATFXPLATFORM_H = True

# RWPUBLIC

#
# \defgroup rpmatfxd3d8 D3D8
# \ingroup rpmatfx
#
# D3D8 specific documentation.

# RWPUBLICEND

#
# Include files
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Enum types

#
# \ingroup rpmatfxd3d8
# \ref RpMatFXD3D8Pipeline
class RpMatFXD3D8Pipeline(IntEnum):
    rpNAMATFXD3D8PIPELINE = 0
    rpMATFXD3D8ATOMICPIPELINE = 1
    /**<D3D8 atomic material effect rendering pipeline. */ = auto()
    rpMATFXD3D8WORLDSECTORPIPELINE = 2
    /**<D3D8 world sector material effect rendering pipeline. */ = auto()
    rpMATFXD3D8PIPELINEMAX = auto()
    rpMATFXD3D8PIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpMatFXD3D8Pipeline = enum RpMatFXD3D8Pipeline

#
# Global types

#
# Functions

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxPipeline *
    RpMatFXGetD3D8Pipeline( RpMatFXD3D8Pipeline d3d8Pipeline )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* MATFXPLATFORM_H */
