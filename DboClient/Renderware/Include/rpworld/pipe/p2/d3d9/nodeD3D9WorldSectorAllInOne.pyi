# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/nodeD3D9WorldSectorAllInOne.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/nodeD3D9WorldSectorAllInOne.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D9WorldSectorAllInOne.h                                   *
# *
# purpose: see nodeD3D9WorldSectorAllInOne.c                               *
# *

# #ifndef NODED3D9WORLDSECTORALLINONE_H  (preprocessor? i barely know her)
NODED3D9WORLDSECTORALLINONE_H = True

from rwcore import *  # noqa: F403 (it is fine)


#
# global prototypes

# RWPUBLIC

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxNodeDefinition *
    RxNodeDefinitionGetD3D9WorldSectorAllInOne(void)

    # #ifdef RWD3D9_USE_VERTEXSHADER_PIPELINE
    extern RxNodeDefinition *
    RxNodeDefinitionGetD3D9VertexShaderWorldSectorAllInOne(void)
    # #endif

    # RWPUBLICEND

    _RwD3D9DeviceCaps: "D3DCAPS9" = None

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* NODED3D9WORLDSECTORALLINONE_H */
