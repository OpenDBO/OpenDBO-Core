# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/nodeD3D8WorldSectorAllInOne.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d8/nodeD3D8WorldSectorAllInOne.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : nodeD3D8WorldSectorAllInOne.h                                   *
# *
# purpose: see nodeD3D8WorldSectorAllInOne.c                               *
# *

# #ifndef NODED3D8WORLDSECTORALLINONE_H  (preprocessor? i barely know her)
NODED3D8WORLDSECTORALLINONE_H = True

from rwcore import *  # noqa: F403 (it is fine)


#
# global prototypes

# RWPUBLIC

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxNodeDefinition *RxNodeDefinitionGetD3D8WorldSectorAllInOne(void)
    # RWPUBLICEND

    _RwD3D8DeviceCaps: "D3DCAPS8" = None

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* NODED3D8WORLDSECTORALLINONE_H */
