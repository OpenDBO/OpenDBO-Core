# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/LocalisedConvexShape.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/LocalisedConvexShape.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef LOCALISED_CONVEX_SHAPE_INCLUDED  (preprocessor? i barely know her)
LOCALISED_CONVEX_SHAPE_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)

cFlagVector = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cCollapsedVectorVector  (duck typing has entered the chat)
cAgent = object  # forward declaration (python: "what is a forward declaration")

class cLocalisedConvexShape:
    self._poly: "cConvexPoly" = None
    self._centre: "cInternalPosition" = None
    self._facesOverlapped: "list" = None
    self._exitsMesh: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, qc, poly, centre): ...
    def __init__(self, poly, centre, facesBuffer, faceFlagVector): ...

    tSigned32
    def sides(self):
        return _poly.sides()

    const cConvexPoly&
    def poly(self):
        return _poly

    def exitsMesh(self) -> "bool":
        return _exitsMesh

    def overlapsFace(self, f) -> "bool": ...
    def centre(self) -> "cInternalPosition": ...

    def getDataForSideElement(self, side, buffer) -> None: ...

    def refFacesOverlapped(self) -> "list":
        return _facesOverlapped

    def testPointCollision(self, p) -> "bool": ...
    def testPointCollision(self, f, p) -> "bool":
        return testPointCollision(cInternalPosition(f, p))
    # the intersection must be on its axis
    def testPointCollision(self, f, p) -> "bool": ...

    def testPointCollision_Inverted(self, p) -> "bool": ...
    # the intersection must be on its axis
    def testPointCollision_Inverted(self, f, p) -> "bool": ...

    def testPointIsOnBoundary(self, f, p) -> "bool": ...

# #endif
