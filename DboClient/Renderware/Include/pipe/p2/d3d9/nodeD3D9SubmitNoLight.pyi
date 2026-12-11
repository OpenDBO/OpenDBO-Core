# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/d3d9/nodeD3D9SubmitNoLight.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/d3d9/nodeD3D9SubmitNoLight.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D9oxSubmitNoLight.h                                         *
# *
# purpose: see nodeD3D9oxSubmitNoLight.c                                     *
# *

# #ifndef NODED3D9SUBMITNOLIGHT_H  (preprocessor? i barely know her)
NODED3D9SUBMITNOLIGHT_H = True

from p2core import *  # noqa: F403 (it is fine)

#
# global prototypes

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwBool _rwD3D9Im3DRenderOpen(void)

    extern RxNodeDefinition *RxNodeDefinitionGetD3D9ImmInstance(void)
    extern RxNodeDefinition *RxNodeDefinitionGetD3D9SubmitNoLight(void)

    extern void _rwD3D9Im3DRenderClose(void)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* NODED3D9SUBMITNOLIGHT_H */
