# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/common/baprocfp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/common/baprocfp.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baprocfp.h                                                    *
# *
# Purpose : Processor floating point mode stuff                           *
# *

# #ifndef RWPROCFP_H  (preprocessor? i barely know her)
RWPROCFP_H = True

#
# Includes

#
# Defines

#
# Global Types


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern void _rwProcessorInitialize(void)
    extern void _rwProcessorRelease(void)
    extern void _rwProcessorForceSinglePrecision(void)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RWPROCFP_H */
