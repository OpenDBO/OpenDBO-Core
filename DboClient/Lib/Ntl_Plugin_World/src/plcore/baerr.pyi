# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/baerr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/baerr.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baerr.h                                                       *
# *
# Purpose : Error handling                                                *
# *

# #ifndef RWERR_H  (preprocessor? i barely know her)
RWERR_H = True

#
# Includes

from rwdbgerr import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Global Types

RwError = struct RwError
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwerror
# \struct RwError
# This type represents a RenderWare error specified by the
# ID of the plugin that the error was issued from (pluginID) and the error
# code itself (errorCode) (see API function \ref RwErrorGet).
# \param pluginID The ID of the plugin that issued the error.
# \param errorCode A value representing the error code.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwError:
    self.pluginID: "RwInt32" = None
    /**< Internal Use */
    self.errorCode: "RwInt32" = None
    /**< Internal Use */

# RWPUBLICEND
rwErrorGlobals = struct rwErrorGlobals
@dataclass  # was a struct
class rwErrorGlobals:
    self.errorCode: "RwError" = None
    /* Error code for last error */

# RWPUBLIC
RWECODE = lambda a,b: a,

# common errors have the MSB set

class RwErrorCodeCommon(IntEnum):
    E_RW_NOERROR = (int)0x80000000
    from errcom.def import *  # noqa: F403 (it is fine)
    E_RW_LASTERROR = RWFORCEENUMSIZEINT
RwErrorCodeCommon = enum RwErrorCodeCommon

# #undef RWECODE

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # RWPUBLICEND

    extern void *_rwErrorOpen(void *object, RwInt32 offset, RwInt32 size)
    extern void *_rwErrorClose(void *object, RwInt32 offset, RwInt32 size)

    # RWPUBLIC
    extern RwError *RwErrorGet(RwError *code)
    extern RwError *RwErrorSet(RwError *code)
    extern RwInt32 _rwerror(RwInt32 code, ...)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWERR_H */
