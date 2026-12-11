# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/d3d9/im3dpipe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/d3d9/im3dpipe.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : im3dpipe.h                                                    *
# *
# Purpose : See im3dpipe.c                                                *
# *

# #ifndef IM3DPIPE_H  (preprocessor? i barely know her)
IM3DPIPE_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from p2core import *  # noqa: F403 (it is fine)

# Next line is a sneaky way to get the contents of pip2model.h into rwcore.h
from pip2model import *  # noqa: F403 (it is fine)

# We need this to get the structure passed in
from baim3d import *  # noqa: F403 (it is fine)

#
# Global Defines

#
# Global Types

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwBool _rwIm3DCreatePlatformTransformPipeline(RxPipeline **globalPipe)
    extern RwBool _rwIm3DCreatePlatformRenderPipelines(rwIm3DRenderPipelines *globalPipes)
    extern void _rwIm3DDestroyPlatformTransformPipeline(RxPipeline **globalPipe)
    extern void _rwIm3DDestroyPlatformRenderPipelines(rwIm3DRenderPipelines *globalPipes)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* IM3DPIPE_H */
