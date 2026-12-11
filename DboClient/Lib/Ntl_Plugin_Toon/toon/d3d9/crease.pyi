# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/crease.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/crease.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: crease.h
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef CREASE_H  (preprocessor? i barely know her)
CREASE_H = True

#
# Includes

#
# Defines

#
# Enums

#
# Typedef Enums

#
# Typedef Structs

#
# Function Pointers

#
# Structs

# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */

    #
    # Global Variables

    #
    # Function prototypes
    void _rpToonCreaseRender(RpToonGeo *toonGeo, const RwV3d *verts, const ScreenSpaceProjection *ssp)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* CREASE_H */
