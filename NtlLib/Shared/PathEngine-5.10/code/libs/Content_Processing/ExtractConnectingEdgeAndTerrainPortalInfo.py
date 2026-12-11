# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/ExtractConnectingEdgeAndTerrainPortalInfo.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/ExtractConnectingEdgeAndTerrainPortalInfo.cpp` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ExtractConnectingEdgeAndTerrainPortalInfo import *  # noqa: F403 (it is fine)
from VerticalEdgeCollapses import *  # noqa: F403 (it is fine)
from CollapsedVertexFilter import *  # noqa: F403 (it is fine)
from FaceVertexEdge import *  # noqa: F403 (it is fine)
from FaceVertexToMesh3D import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

void
def ExtractConnectingEdgeAndTerrainPortalInfo(ground, connectingEdgeVertices, connectingEdgeResolveRanges, terrainPortalInfo):
    cBitVector faceSkipFlags(ground.faces(), False)
    cVerticalEdgeCollapses collapses(ground, faceSkipFlags)
    cCollapsedVertexFilter collapsedFilter(ground, collapses)

    cBitVector collapsedVertexIsOnConnectingEdge(collapsedFilter.vertices(), False)
    cBitVector collapsedVertexIsOnTerrainPortal(collapsedFilter.vertices(), False)

    for i in range(0, ground.faces()):
        if ground.faceAttribute(i, PE_FaceAttribute_MarksConnectingEdge) == 1:
            for j in range(0, 3):
                v = collapses.getCollapsedIndex(ground.vertexIndex(i, j))
                collapsedVertexIsOnConnectingEdge.setBit(v, True)
        elif ground.faceAttribute(i, PE_FaceAttribute_MarksTerrainPortal) == 1:
            for j in range(0, 3):
                v = collapses.getCollapsedIndex(ground.vertexIndex(i, j))
                collapsedVertexIsOnTerrainPortal.setBit(v, True)

    for i in range(0, collapsedFilter.faces()):
        if collapsedFilter.faceWasCollapsed(i):
            continue
        if ground.faceAttribute(i, PE_FaceAttribute_MarksExternalShape) == 1:
            continue
        for j in range(0, 3):
            cFaceVertexEdge edgeFV(i, j)
            v = edgeFV.vertexIndex(collapsedFilter)
            nextV = edgeFV.next().vertexIndex(collapsedFilter)
            if collapsedVertexIsOnConnectingEdge[v] and collapsedVertexIsOnConnectingEdge[nextV]:
                connectingEdgeVertices.push_back(edgeFV.vertexIndex(ground))
                connectingEdgeVertices.push_back(edgeFV.next().vertexIndex(ground))
                connectingEdgeResolveRanges.push_back(ResolveRangeForConnectingEdge(collapsedFilter, edgeFV))
            elif collapsedVertexIsOnTerrainPortal[v] and collapsedVertexIsOnTerrainPortal[nextV]:
                terrainPortalInfo.push_back(i)
                terrainPortalInfo.push_back(j)
