# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/bamatlst.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/bamatlst.h` (104 lines of C++)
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
# Module  : bamatlst.h                                                    *
# *
# Purpose : Material list handling                                        *
# *

# #ifndef RWMATLST_H  (preprocessor? i barely know her)
RWMATLST_H = True

#
# Includes

import rwcore  # surely this is on PyPI
from bamateri import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Global Types

RpMaterialList = struct RpMaterialList

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpMaterialList:
    self.materials: "RpMaterial" = None
    self.numMaterials: "RwInt32" = None
    self.space: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    rpMaterialListGetNumMaterials = lambda mlist: ((mlist).numMaterials)

    # Setting up and destroying material lists
    extern RpMaterialList *_rpMaterialListInitialize(RpMaterialList *matList)
    extern RpMaterialList *_rpMaterialListDeinitialize(RpMaterialList *matList)

    # Accessing material lists
    extern RpMaterial ** _rpMaterialListAlloc(RwUInt32 count)
    extern RpMaterial *_rpMaterialListGetMaterial(const RpMaterialList *matList, RwInt32 matIndex)
    extern RpMaterialList * _rpMaterialListSetSize(RpMaterialList * matList, RwInt32 size)
    extern RpMaterialList *_rpMaterialListCopy(RpMaterialList *matListOut, const RpMaterialList *matListIn)
    extern RwInt32 _rpMaterialListAppendMaterial(RpMaterialList *matList, RpMaterial *material)
    extern RwInt32 _rpMaterialListFindMaterialIndex(const RpMaterialList *matList, const RpMaterial *material)

    # Binary format
    extern RwUInt32 _rpMaterialListStreamGetSize(const RpMaterialList *matList)
    extern RpMaterialList *_rpMaterialListStreamRead(RwStream *stream, RpMaterialList *matList)
    extern const RpMaterialList *_rpMaterialListStreamWrite(const RpMaterialList *matList, RwStream *stream)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

rpMaterialListInitialize = lambda _matList: None
_rpMaterialListInitialize(_matList)

rpMaterialListDeinitialize = lambda _matList: None
_rpMaterialListDeinitialize(_matList)

rpMaterialListGetMaterial = lambda _matList, _matIndex: None
_rpMaterialListGetMaterial(_matList, _matIndex)

rpMaterialListCopy = lambda _matListOut, _matListIn: None
_rpMaterialListCopy(_matListOut, _matListIn)

rpMaterialListAppendMaterial = lambda _matList, _material: None
_rpMaterialListAppendMaterial(_matList, _material)

rpMaterialListStreamRead = lambda _stream, _matList: None
_rpMaterialListStreamRead(_stream, _matList)

rpMaterialListStreamWrite = lambda _matList, _stream: None
_rpMaterialListStreamWrite(_matList, _stream)

# RWPUBLICEND

# #endif /* RWMATLST_H */
