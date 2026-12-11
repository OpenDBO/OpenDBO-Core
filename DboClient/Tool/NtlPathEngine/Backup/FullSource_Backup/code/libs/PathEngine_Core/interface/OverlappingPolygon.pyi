# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/OverlappingPolygon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/OverlappingPolygon.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cConvexPoly = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cFlagVector = object  # forward declaration (python: "what is a forward declaration")

void
def CircuitsForOverlappingPolygon(centreF, polygon, containedExternalFaces, appendTo): ...

void
def FacesOverlappedByOverlappingPolygon_SI(centreF, polygon, openQueueBuffer, resultBuffer, exitsMesh): ...

void
def FacesOverlappedByOverlappingPolygon_OF(centreF, polygon, openQueueBuffer, resultBuffer, exitsMesh): ...
void
def FacesOverlappedByOverlappingPolygon_OF(centreF, centreP, offsetPoly, openQueueBuffer, resultBuffer, exitsMesh): ...

bool
def ShapeCollidesWithMeshEdge(qc, centreF, polygon): ...

void
def CircuitsForInfiniteCylinder(mesh, polygon, containedExternalFaces, appendTo): ...

#void
#GetSquareBounds(
#        const cInternalPosition& centre,
#        tSigned32 radius,
#        std::list<tFace>& containedExternalFaces,
#        tMeshCircuits& appendTo
#        );
