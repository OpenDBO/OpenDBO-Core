# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/SurfaceTypeCosts.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/SurfaceTypeCosts.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SURFACE_TYPE_COSTS_INCLUDED  (preprocessor? i barely know her)
SURFACE_TYPE_COSTS_INCLUDED = True

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cTranslationToOverlapped = object  # forward declaration (python: "what is a forward declaration")
iMovementCostCalculator = object  # forward declaration (python: "what is a forward declaration")
cCornerProvider = object  # forward declaration (python: "what is a forward declaration")
iOutputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")

class cSurfaceTypeCosts:
    self._surfaceTypesVector: "list" = None
    self._topSurfaceType: "tSigned32" = None
    self._costs: "list" = None
    self._costDirections: "list" = None
    self._numberSet: "tSigned32" = None

    # public:  (we are all consenting adults here)

    # the surface types vector and mesh pair must be constant over the lifetime of this object
    def __init__(self, surfaceTypesVector, topSurfaceType): ...
    def __init__(self, surfaceTypesVector): ...  # this version finds the top surface type

    def save(self, os) -> None: ...

    def empty(self) -> "bool":
        return _numberSet == 0

    def setCost(self, surfaceType, value) -> None: ...
    def setCostDirection(self, surfaceType, value) -> None: ...

    def buildCornersAndCostCalculator(self, mesh3D, translation, calculator, corners) -> None: ...

    def checksum(self, os) -> None: ...

class cSurfaceTypeCostsLoader(iXMLHandler):
    self._target: "cSurfaceTypeCosts" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        _target = 0
    def setTarget(self, target) -> None:
        _target = target

    # interface for iXMLHandler
    def element(self, el, attributes) -> "iXMLHandler": ...

class cSurfaceTypeCostsVectorLoader(iXMLHandler):
    self._surfaceTypesVector: "list" = None
    list& _target
    self._targetLoader: "cSurfaceTypeCostsLoader" = None

    # public:  (we are all consenting adults here)

    def __init__(self, surfaceTypesVector, target):
        _surfaceTypesVector(surfaceTypesVector),
    def _target(self, target):
        pass  # TODO(snake): port the rest of this

    # interface for iXMLHandler
    def element(self, el, attributes) -> "iXMLHandler": ...


# #endif
