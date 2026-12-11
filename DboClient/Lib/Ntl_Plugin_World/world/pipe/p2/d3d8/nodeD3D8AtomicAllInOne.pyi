# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d8/nodeD3D8AtomicAllInOne.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/d3d8/nodeD3D8AtomicAllInOne.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D8AtomicAllInOne.h                                        *
# *
# purpose: see nodeD3D8AtomicAllInOne.c                                    *
# *

# #ifndef NODED3D8ATOMICALLINONE_H  (preprocessor? i barely know her)
NODED3D8ATOMICALLINONE_H = True

from rwcore import *  # noqa: F403 (it is fine)


#
# global prototypes

# RWPUBLIC
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxNodeDefinition *RxNodeDefinitionGetD3D8AtomicAllInOne(void)
    # RWPUBLICEND

    _RwD3D8DeviceCaps: "D3DCAPS8" = None

    void: "extern" = None
    _rwD3D8AtomicDefaultLightingCallback(void *object)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND


# #endif /* NODED3D8ATOMICALLINONE_H */
