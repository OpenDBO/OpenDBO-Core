# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Collis/collis/ctbuild.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Collis/collis/ctbuild.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# RenderWare Graphics Collision Plugin
#
# File:    ctbuild.h
# Purpose: Collision partition tree generation

# #ifndef CTBUILD_H  (preprocessor? i barely know her)
CTBUILD_H = True

#
# Functions

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RpCollTree *
    _rpCollTreeBuild( RwInt32 numVertices, RwV3d *vertices, RwInt32 numTriangles, RpTriangle *triangles, RwUInt16 *triangleSortMap )

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* CTBUILD_H */
