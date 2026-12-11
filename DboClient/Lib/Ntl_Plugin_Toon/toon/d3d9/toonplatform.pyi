# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/toonplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/toonplatform.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: toonplatform.h
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#
# RWPUBLIC
# #ifndef TOONPLATFORM_H  (preprocessor? i barely know her)
TOONPLATFORM_H = True
# RWPUBLICEND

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

# RWPUBLIC
#
# Function prototypes

# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */

    extern RpAtomic *
    RpD3D9ToonFastSilhouetteAtomicRenderCallback(RpAtomic *atomic)

    extern RpAtomic *
    RpD3D9ToonFastNotSilhouetteAtomicRenderCallback(RpAtomic *atomic)

    extern RpWorldSector *
    RpD3D9ToonFastSilhouetteWorldSectorRenderCallback(RpWorldSector *sector)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# RWPUBLIC
# #endif /* TOONPLATFORM_H */
# RWPUBLICEND
