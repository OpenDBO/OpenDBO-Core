# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/common/baequ.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/common/baequ.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : baequ.h                                                       *
# *
# Purpose : Device specific equates                                       *
# *

# #ifndef BAEQU_H  (preprocessor? i barely know her)
BAEQU_H = True

#
# Includes

import stddef  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from bacolor import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)
from bacamera import *  # noqa: F403 (it is fine)
from bapipe import *  # noqa: F403 (it is fine)
from baresour import *  # noqa: F403 (it is fine)
from ostypes import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)

# Get us the sky stuff.
# Because of the slightly hacky way of getting some world stuff,
# the core stuff is not included and this causes rpworld problems
# because of the dependency.
# At present it is RxPS2DMASessionRecord,
# in rpworld and needs RxSkyTransTypeFlags
# which is in rwcore.h
# #if (defined(SKY))
from skyinst import *  # noqa: F403 (it is fine)
# #endif /* (defined(SKY)) */


#
# Defines

# ANSI C defines the offsetof(type,member) macro; should be in <stddef.h>

# If not, fall back to this:
# #if (!defined(offsetof))
offsetof = lambda type, member: None
(((char *)&((type *) 0).member - ((type *) 0)))
# #endif /* (!defined(offsetof)) */

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # RwMatrix
    mat_mxx: "int" = None
    mat_myx: "int" = None
    mat_mzx: "int" = None
    mat_mxy: "int" = None
    mat_myy: "int" = None
    mat_mzy: "int" = None
    mat_mxz: "int" = None
    mat_myz: "int" = None
    mat_mzz: "int" = None
    mat_mwz: "int" = None
    mat_mwy: "int" = None
    mat_mwx: "int" = None

    # RwV2d
    _rwV2d_nX: "int" = None
    _rwV2d_nY: "int" = None
    sizeof_rwV2d: "int" = None

    # RwV3d
    _rwV3d_nX: "int" = None
    _rwV3d_nY: "int" = None
    _rwV3d_nZ: "int" = None
    sizeof_rwV3d: "int" = None

    # RwRaster
    _rwRaster_cpPixels: "int" = None
    _rwRaster_nWidth: "int" = None
    _rwRaster_nHeight: "int" = None
    _rwRaster_nDepth: "int" = None
    _rwRaster_nStride: "int" = None
    _rwRaster_cType: "int" = None
    _rwRaster_cFlags: "int" = None
    sizeof_rwRaster: "int" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* BAEQU_H */
