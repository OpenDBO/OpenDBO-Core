# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmap/vis.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmap/vis.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   vis.h                                                      -*
# -                                                                         -*
# -  Purpose :   RtLtMap toolkit                                            -*
# -                                                                         -*
# ===========================================================================


# #ifndef VIS_H  (preprocessor? i barely know her)
VIS_H = True


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

# Needed for memset
from string import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rprandom import *  # noqa: F403 (it is fine)

from rpcollis import *  # noqa: F403 (it is fine)
from rtbary import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppvs import *  # noqa: F403 (it is fine)
# We need to use the non-INCGEN-d version of rpltmap.h
from rpltmap import *  # noqa: F403 (it is fine)
from rtltmap import *  # noqa: F403 (it is fine)


# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Local defines ---------------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Local types -----------------------------------------------------------*
# ===========================================================================


# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    geom: "RpGeometry" = None
    dist: "RwReal" = None
    cumulativeDist: "RwReal" = None


# ===========================================================================
# --- Toolkit SPI Functions -------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    void: "extern" = None
    LtMapCollisionInitCache(void)


    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* VIS_H */
