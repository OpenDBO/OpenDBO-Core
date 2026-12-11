# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/BaseType_RenderWare.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/BaseType_RenderWare.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : BaseType_RenderWare.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __BASE_TYPE_RENDER_WARE_H__  (preprocessor? i barely know her)
__BASE_TYPE_RENDER_WARE_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Forward Refenence Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Standard Template Library Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Const Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

WORLDCAMERAEXTFROMCAMERA = lambda camera: None
((((camera)) + len( RwCamera ) + 4 ))
WORLDCAMERAEXTFROMCONSTCAMERA = lambda camera: None
((((camera)) + len( RwCamera ) + 4))

ATOMICEXTFROMATOMIC = lambda atomic: None
((((atomic)) + atomicExtOffset))
ATOMICEXTFROMCONSTATOMIC = lambda atomic: None
((((atomic)) + atomicExtOffset))

CLUMPEXTFROMCLUMP = lambda clump: None
((((clump)) + clumpExtOffset))
CLUMPEXTFROMCONSTCLUMP = lambda clump: None
((((clump)) + clumpExtOffset))

LIGHTEXTFROMLIGHT = lambda light: None
((((light)) + lightExtOffset))
LIGHTEXTFROMCONSTLIGHT = lambda light: None
((((light)) + lightExtOffset))

RPWORLDOBJGLOBAL = lambda var: (RWPLUGINOFFSET(rpWorldObjGlobals, RwEngineInstance, worldObjModule.globalsOffset).var)


RpWorldCameraExt = struct RpWorldCameraExt
@dataclass  # was a struct
class RpWorldCameraExt:
    # List of atomic sectors within the frustum
    self.frustumSectors: "RpWorldSector" = None
    self.space: "RwInt32" = None
    self.position: "RwInt32" = None

    # The world the camera lives in
    self.world: "RpWorld" = None

    # Old start update/end update functions
    self.oldBeginUpdate: "RwCameraBeginUpdateFunc" = None
    self.oldEndUpdate: "RwCameraEndUpdateFunc" = None

    # Old sync function
    self.oldSync: "RwObjectHasFrameSyncFunction" = None


#-----------------------------------------------------------------------------
# Macro & Template Function Table
#-----------------------------------------------------------------------------

# #endif //__BASE_TYPE_RENDER_WARE_H__

#*****************************************************************************
#
# End of File : BaseType_RenderWare.h
#
#*****************************************************************************
