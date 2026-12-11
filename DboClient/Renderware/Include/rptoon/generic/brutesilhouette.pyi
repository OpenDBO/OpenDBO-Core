# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/generic/brutesilhouette.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rptoon/generic/brutesilhouette.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: brutesilhouette.h
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef BRUTESILHOUETTE_H  (preprocessor? i barely know her)
BRUTESILHOUETTE_H = True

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
    extern void _rpToonBruteSilhouetteInit(void)
    extern void _rpToonBruteSilhouetteClean(void)
    extern void _rpToonBruteSilhouetteRender(RpToonGeo *toonGeo, const RwV3d *verts, const RwV3d *normals, RwBool faceNormalsInvalid, const RwMatrix *transform)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* BRUTESILHOUETTE_H */
