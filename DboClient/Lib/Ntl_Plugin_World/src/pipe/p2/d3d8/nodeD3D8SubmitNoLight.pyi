# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/d3d8/nodeD3D8SubmitNoLight.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/d3d8/nodeD3D8SubmitNoLight.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D8oxSubmitNoLight.h                                         *
# *
# purpose: see nodeD3D8oxSubmitNoLight.c                                     *
# *

# #ifndef NODED3D8SUBMITNOLIGHT_H  (preprocessor? i barely know her)
NODED3D8SUBMITNOLIGHT_H = True

from p2core import *  # noqa: F403 (it is fine)

#
# global prototypes

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwBool _rwD3D8Im3DRenderOpen(void)

    extern RxNodeDefinition *RxNodeDefinitionGetD3D8ImmInstance(void)
    extern RxNodeDefinition *RxNodeDefinitionGetD3D8SubmitNoLight(void)

    extern void _rwD3D8Im3DRenderClose(void)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* NODED3D8SUBMITNOLIGHT_H */
