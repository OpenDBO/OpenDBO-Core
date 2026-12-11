# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/null/wrldpipe.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/pipe/p2/null/wrldpipe.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : wrldpipe.h                                                    *
# *
# Purpose : See wrldpipe.c                                                *
# *

# RWPUBLIC
#
# \defgroup worldextensionsnull Null
# \ingroup worldextensions
#
# Null

# RWPUBLICEND

# #ifndef WRLDPIPE_H  (preprocessor? i barely know her)
WRLDPIPE_H = True

#
# Includes

import rwcore  # surely this is on PyPI

#
# Global Defines

#
# Global Types

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwBool _rpCreatePlatformMaterialPipelines(void)
    extern RwBool _rpCreatePlatformWorldSectorPipelines(void)
    extern RwBool _rpCreatePlatformAtomicPipelines(void)

    extern void _rpDestroyPlatformMaterialPipelines(void)
    extern void _rpDestroyPlatformAtomicPipelines(void)
    extern void _rpDestroyPlatformWorldSectorPipelines(void)

    extern RwBool _rxWorldDevicePluginAttach(void)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* WRLDPIPE_H */
