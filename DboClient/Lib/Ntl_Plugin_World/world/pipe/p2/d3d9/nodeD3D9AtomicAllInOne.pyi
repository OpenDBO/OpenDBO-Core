# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/nodeD3D9AtomicAllInOne.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d9/nodeD3D9AtomicAllInOne.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D9AtomicAllInOne.h                                        *
# *
# purpose: see nodeD3D9AtomicAllInOne.c                                    *
# *

# #ifndef NODED3D9ATOMICALLINONE_H  (preprocessor? i barely know her)
NODED3D9ATOMICALLINONE_H = True

from rwcore import *  # noqa: F403 (it is fine)


#
# global prototypes

# RWPUBLIC
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxNodeDefinition *
    RxNodeDefinitionGetD3D9AtomicAllInOne(void)

    # #ifdef RWD3D9_USE_VERTEXSHADER_PIPELINE
    extern RxNodeDefinition *
    RxNodeDefinitionGetD3D9VertexShaderAtomicAllInOne(void)
    # #endif

    # RWPUBLICEND

    _RwD3D9DeviceCaps: "D3DCAPS9" = None

    void: "extern" = None
    _rwD3D9AtomicDefaultLightingCallback(void *object)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND


# #endif /* NODED3D9ATOMICALLINONE_H */
