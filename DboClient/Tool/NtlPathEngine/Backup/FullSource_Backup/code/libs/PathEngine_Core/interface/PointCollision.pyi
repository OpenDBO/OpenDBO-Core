# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/PointCollision.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/PointCollision.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef POINT_COLLISION_INCLUDED  (preprocessor? i barely know her)
POINT_COLLISION_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

cElementInFaceEntry = object  # forward declaration (python: "what is a forward declaration")
cCutRegistryEntry = object  # forward declaration (python: "what is a forward declaration")
cExternalSectionEntry = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cFlagVector = object  # forward declaration (python: "what is a forward declaration")

# versions for use when all circuits are internal cuts

bool
def TestPointCollision(qc, lookup, externalEdgesAreContained, startFace, startPoint, elementFlags): ...

bool
def TestPointCollision(qc, lookup, externalEdgesAreContained, startFace, startPoint): ...

bool
def TestPointCollision(qc, lookup, externalEdgesAreContained, startFace, startPoint, elementFlags): ...

# can only guarantee to return the colliding agent when edges are not contained
#bool
#TestPointCollision_ReportAgent_ExternalEdgesAreNotContained(
#            const std::vector<std::vector<cElementInFaceEntry> >& lookup,
#            tFace startFace, const tIntersection& startPoint, tSigned32& collidingAgent);

bool
def TestPointCollision(lookup, startFace, startPoint): ...

# used for dynamic obstacle circuits

#tSigned32
#CountContainingCircuits(
#        const std::vector<std::vector<cElementInFaceEntry> >& elementLookup,
#        cFlagVector& elementFlags,
#        const std::vector<std::list<cExternalSectionEntry> >& externalSectionLookup,
#        const std::vector<tSigned32>& externalFaceContainedCounts,
#        tFace startFace, const tPoint& startP);

# #endif
