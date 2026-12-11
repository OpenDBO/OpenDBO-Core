# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/wrldpipe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/wrldpipe.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : wrldpipe.h                                                    *
# *
# Purpose : See wrldpipe.c                                                *
# *

# #ifndef WRLDPIPE_H  (preprocessor? i barely know her)
WRLDPIPE_H = True

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)

#
# Global Defines

RWD3D9_USE_VERTEXSHADER_PIPELINEx = True

#
# Global Types

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwBool _rpCreatePlatformMaterialPipelines(void)
    extern RwBool _rpCreatePlatformWorldSectorPipelines(void)
    extern RwBool _rpCreatePlatformAtomicPipelines(void)

    extern void _rpDestroyPlatformMaterialPipelines(void)
    extern void _rpDestroyPlatformAtomicPipelines(void)
    extern void _rpDestroyPlatformWorldSectorPipelines(void)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* WRLDPIPE_H */
