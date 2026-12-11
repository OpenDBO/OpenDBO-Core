# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/common/cpuext.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/common/cpuext.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Purpose : CPU extensions                                                *
# *

# #ifndef CPUEXT_H  (preprocessor? i barely know her)
CPUEXT_H = True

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

    #
    # The CPU name length could be up to 48 bytes (49 with the '\0').
    extern void _rwCPUGetCPUName(RwChar *cpuName)

    extern RwBool _rwCPUHaveMMX(void)

    extern RwBool _rwCPUHaveSSE(void)

    extern RwBool _rwCPUHaveSSE2(void)

    extern RwBool _rwCPUHave3DNow(void)

    #
    # The OS version name length could be up to 127 bytes (128 with the '\0').
    RwBool: "extern" = None
    _rwCPUGetOSName(RwChar *osName)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* CPUEXT_H */
