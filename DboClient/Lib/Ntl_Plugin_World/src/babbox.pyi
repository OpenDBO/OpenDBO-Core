# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/babbox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/babbox.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Module  : babbox.h                                                      *
# *
# Purpose : World handling functions.                                     *
# *

# #ifndef RWBBOX_H  (preprocessor? i barely know her)
RWBBOX_H = True

#
# Includes

from batype import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Global types

RwBBox = struct RwBBox
#
# \ingroup rwbbox
# \struct RwBBox
# This type represents a 3D axis-aligned bounding-box
# specified by the positions of two corners which lie on a diagonal.
# Typically used to specify a world bounding-box when the world is created
#
# \param sup Supremum vertex (contains largest values)
# \param inf Infimum vertex (contains smallest values)
#
# \see RpWorldCreate
@dataclass  # was a struct
class RwBBox:
    # Must be in this order
    self.sup: "RwV3d" = None
    /**< Supremum vertex. */
    self.inf: "RwV3d" = None
    /**< Infimum vertex. */

# #if (!defined(RwBBoxAssign))
RwBBoxAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwBBoxAssign)) */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    extern RwBBox *RwBBoxCalculate(RwBBox *boundBox, const RwV3d *verts, RwInt32 numVerts)
    extern RwBBox *RwBBoxInitialize(RwBBox *boundBox, const RwV3d *vertex)
    extern RwBBox *RwBBoxAddPoint(RwBBox *boundBox, const RwV3d *vertex)
    extern RwBool RwBBoxContainsPoint(const RwBBox *boundBox, const RwV3d *vertex)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWBBOX_H */
