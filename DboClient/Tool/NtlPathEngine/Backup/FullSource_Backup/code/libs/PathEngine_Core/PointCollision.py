# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/PointCollision.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/PointCollision.cpp` (134 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.PointCollision import *  # noqa: F403 (it is fine)
from ElementInFaceLookup import *  # noqa: F403 (it is fine)
from interface.LineCollision import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)

# if a line from the point doesnt cross any circuits before exiting then
#  the point is obstructed
# otherwise it is not
# this assumes that there are no contained or overlapping circuits
bool
def TestPointCollision(qc, lookup, externalEdgesAreContained, startFace, startPoint, elementFlags):
    tLine line(startPoint, startPoint + tPoint(1, 0, 1))
    bool exitedMesh, isEntry
    FirstElementCrossing(lookup, elementFlags, startFace, line, exitedMesh, isEntry)
    if exitedMesh:
        return externalEdgesAreContained
    return not isEntry
bool
def TestPointCollision(qc, lookup, externalEdgesAreContained, startFace, startPoint):
    elementFlags = qc.lockElementFlagVector()
    result = TestPointCollision(qc, lookup, externalEdgesAreContained, startFace, startPoint, elementFlags)
    qc.releaseFlagVector()
    return result

bool
def TestPointCollision(qc, lookup, externalEdgesAreContained, startFace, startPoint, elementFlags):
    bool exitedMesh, isEntry
    FirstElementCrossing(lookup, elementFlags, startFace, startPoint.refLine(), startPoint, exitedMesh, isEntry)
    if exitedMesh:
        return externalEdgesAreContained
    return not isEntry


#bool
#TestPointCollision(
#            cQueryContext& qc,
#            const std::vector<std::vector<cElementInFaceEntry> >& lookup,
#            bool externalEdgesAreContained,
#            tFace startFace, const tIntersection& startPoint)
#{
#    cFlagVector& elementFlags = qc.lockElementFlagVector();
#
#    bool exitedMesh, isEntry;
#    FirstElementCrossing(lookup, elementFlags, startFace, startPoint.refLine(), startPoint, exitedMesh, isEntry);
#
#    qc.releaseFlagVector();
#
#    if(exitedMesh)
#    {
#        return externalEdgesAreContained;
#    }
#    return !isEntry;
#}

bool
def TestPointCollision(lookup, startFace, startPoint):
    line = startPoint.refLine()
    tPoint.tDistance startN, startD
    startPoint.getAxisFraction(startN, startD)
    enters: "bool" = None

    f = startFace

    # first face
    if FirstElementCrossed_FirstFace(lookup[f.index()], line, startN, startD, enters):
        return not enters

    crossed: "tEdge" = None
    iterate = TraverseToExit_SI<tMesh>(f, line, crossed)
    if not iterate:
        return True

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # face not at start or end of traversal
        if FirstElementCrossed_MidFace(lookup[f.index()], line, enters):
            return not enters
    while TraverseToExit_SI<tMesh>(f, line, crossed):

        return True
