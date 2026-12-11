# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/EdgesInto2DFace.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/EdgesInto2DFace.cpp` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************


from platform_common.Header import *  # noqa: F403 (it is fine)
from EdgesInto2DFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_Common import *  # noqa: F403 (it is fine)

cEdgesInto2DFace.eEvent
def rotateWindowAndCheckEvent(self, nextEl, firstEdge, lastEdge):
    result = NONE
    # advance the window
    if _elementWindow.size() != 3:
        _elementWindow.push_back(nextEl)
        _containsCornerWindow.push_back(False)
        if _elementWindow.size() != 3:
            return result
    else:
        _elementWindow[0] = _elementWindow[1]
        _elementWindow[1] = _elementWindow[2]
        _containsCornerWindow.setBit(0, _containsCornerWindow[1])
        _containsCornerWindow.setBit(1, _containsCornerWindow[2])
        _elementWindow.back() = nextEl
        _containsCornerWindow.setLastBit(False)
    if _containsCornerWindow[1]:
        result = eEvent(result + CORNER)
    if _elementWindow[1].isEdge():
        if _elementWindow[0].isFace() and _elementWindow[2].isFace() and _elementWindow[0].asFace() != _elementWindow[2].asFace():
            # simple edge crossing event
            firstEdge = _elementWindow[1].asEdgeInFace(_elementWindow[0].asFace())
            lastEdge = firstEdge
            result = eEvent(result + EDGES)
    elif _elementWindow[1].isVertex():
        v = _elementWindow[1].asVertex()
        if _elementWindow[0].isFace():
            firstEdge = EdgeInFaceForVertex<tMesh_3D>(_elementWindow[0].asFace(), v)
        else:
            firstEdge = _elementWindow[0].asEdgeFromVertex(v).twin().next()
        if _elementWindow[2].isFace():
            lastEdge = EdgeInFaceForVertex<tMesh_3D>(_elementWindow[2].asFace(), v)
        else:
            lastEdge = _elementWindow[2].asEdgeFromVertex(v)
        if lastEdge != firstEdge:
            lastEdge = lastEdge.prev().twin()
            result = eEvent(result + EDGES)
    return result

def __init__(self, f, startElement):
    _elementWindow(3),
_containsCornerWindow(3),
_elementsAround(f, startElement)
    _elementWindow.resize(1)
    _elementWindow[0] = startElement
    _containsCornerWindow.resize(1)
    _containsCornerWindow.setBit(0, True)
    _e = tMesh.beginEdge(f)
    _completed = False

cEdgesInto2DFace.eEvent
def nextEvent(self, firstEdge, lastEdge):
    nextEl: "cMeshElement<tMesh_3D>" = None
    nextEvent: "eEvent" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        eventAround: "cElementsAround2DFace.eEvent" = None
        eventAround = _elementsAround.nextEvent(nextEl)
        if eventAround == cElementsAround2DFace.CORNER:
            _containsCornerWindow.setLastBit(True)
            iterate = _e.toNextInFace()
            if not iterate:
                # reached final corner, wrap up
                if _elementWindow.back().isFace():
                    return eEvent(CORNER + COMPLETED)
                eventAround = _elementsAround.nextEvent(nextEl)
                assertD(eventAround != CORNER)
                return eEvent(rotateWindowAndCheckEvent(nextEl, firstEdge, lastEdge) + COMPLETED)
            nextEvent = NONE
        else:
            nextEvent = rotateWindowAndCheckEvent(nextEl, firstEdge, lastEdge)
    while nextEvent == NONE:
        return nextEvent
