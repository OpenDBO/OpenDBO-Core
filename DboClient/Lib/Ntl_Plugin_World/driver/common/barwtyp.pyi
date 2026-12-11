# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/common/barwtyp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/common/barwtyp.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : barwtyp.h                                                     *
# *
# Purpose : Macros/types only accessable from the RwenderWare device      *
# This should be included directly after batypes.h in all       *
# modules which are part of the library (as opposed to the      *
# device.                                                       *
# *

# #ifndef RWRWTYP_H  (preprocessor? i barely know her)
RWRWTYP_H = True

#
# Includes

from bacamera import *  # noqa: F403 (it is fine)
from badevice import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)

#
# Macros

#
# Defines
# #ifndef __ELATE__
# #ifndef ZMARGIN                 /* Buffer around dynamic depth range */
ZMARGIN = 0x00000100 /* Floats only have 24 bit mantissa */
# #endif /* ZMARGIN */

# #ifndef ZINF                    /* Smallest number in the range buffer */
ZINF = ((ZMARGIN) << ((len(long)-len(RwRangel))<<3))
# #endif /* ZINF */

# #ifndef ZSUP                    /* Largest number in the range buffer */
ZSUP = ((0x80000000 - (ZMARGIN)))
# #endif /*  ZSUP  */

rwGRADIENTSIZE = 32
# #endif /* ELATE */

# Memory functions
RwDriverMalloc = dgGGlobals.memFuncs.rwmalloc
RwDriverFree = dgGGlobals.memFuncs.rwfree
RwDriverCalloc = dgGGlobals.memFuncs.rwcalloc
RwDriverRealloc = dgGGlobals.memFuncs.rwrealloc

#
# Global Types across device

# Globals used across this device
RwRwDeviceGlobals = struct RwRwDeviceGlobals
@dataclass  # was a struct
class RwRwDeviceGlobals:
    # Current camera
    self.curCamera: "RwCamera" = None

    # Memory allocators
    self.memFuncs: "RwMemoryFunctions" = None



RwStandard = struct RwStandard
@dataclass  # was a struct
class RwStandard:
    self.nStandard: "RwInt32" = None
    self.fpStandard: "RwStandardFunc" = None


#
# Globals across the device

# #ifdef    __cplusplus
extern "C"
    # #endif         /* __cplusplus */

    dgGGlobals: "RwRwDeviceGlobals" = None

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

#
# Function prototypes

from barwasmm import *  # noqa: F403 (it is fine)

# #endif /* RWRWTYP_H */
