# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/nodeD3D9WorldSectorAllInOne.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/nodeD3D9WorldSectorAllInOne.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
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
