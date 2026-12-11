# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/pipes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/pipes.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: genericpipes.h
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef GENERICPIPES_H  (preprocessor? i barely know her)
GENERICPIPES_H = True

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
    extern RwBool _rpToonPipelinesCreate(void)
    extern RwBool _rpToonPipelinesDestroy(void)
    extern RwBool _rpToonAtomicPipelinesAttach(RpAtomic *atomic)
    extern RwBool _rpToonSectorPipelinesAttach(RpWorldSector *sector)
    extern void _rpToonAtomicChainAtomicRenderCallback(RpAtomic *atomic)
    extern void _rpToonAtomicChainSkinnedAtomicRenderCallback(RpAtomic *atomic)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* GENERICPIPES_H */
