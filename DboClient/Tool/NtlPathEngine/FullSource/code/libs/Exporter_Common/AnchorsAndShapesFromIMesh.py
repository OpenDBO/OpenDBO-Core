# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Exporter_Common/AnchorsAndShapesFromIMesh.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Exporter_Common/AnchorsAndShapesFromIMesh.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from interface.AnchorsAndShapesFromIMesh import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cMesh import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cAgent import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.AnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)

void: "static" = None
def AddAnonymousAnchor(mesh, position, anchorHeight, result):
    result._anchors.push_back(cAnchor())
    added = result._anchors.back()
    groundHeight = mesh.heightAtPositionF(position)
    added._x = position.x
    added._y = position.y
    added._zStart = groundHeight - anchorHeight / 2.
    added._zEnd = groundHeight + anchorHeight / 2.
    added._resolvesToTerrain = (mesh.getSectionID(position) == 0)

void
def AnchorsAndShapesFromIMesh(meshI, anchorHeight, result):
    mesh = cMesh&(meshI)
    baseObstacles = mesh.refBaseObstacles()
    baseObstacleShapes = mesh.refBaseObstacleShapes()
    i: "tSigned32" = None
    for i in range(0, mesh.getNumberOfAnchors()):
        result._anchors.push_back(cAnchor())
        added = result._anchors.back()
        position: "cPosition" = None
        id: "char" = None
        mesh.retrieveAnchorByIndex(i, position, added._orientation, id)
        added._name = str(id)
        groundHeight = mesh.heightAtPositionF(position)
        added._x = position.x
        added._y = position.y
        added._zStart = groundHeight - anchorHeight / 2.
        added._zEnd = groundHeight + anchorHeight / 2.
        added._resolvesToTerrain = (mesh.getSectionID(position) == 0)
    for i in range(0, SizeL(baseObstacles)):
        result._pinnedShapes.push_back(cPinnedShape())
        added = result._pinnedShapes.back()
        added._type = PE_PinnedShapeType_BurntIn
        p = baseObstacles[i]._position
        cp: "cPosition" = None
        mesh.convertPosition(p, cp)
        added._anchorIndex = SizeL(result._anchors)
        AddAnonymousAnchor(mesh, cp, anchorHeight, result)
        cs = baseObstacleShapes[i]
        j: "tSigned32" = None
        for j in range(0, cs.sides()):
            added._coords.push_back(cs.vertex(j).getX())
            added._coords.push_back(cs.vertex(j).getY())
    for i in range(0, mesh.getNumberOfNamedObstacles()):
        result._pinnedShapes.push_back(cPinnedShape())
        added = result._pinnedShapes.back()
        added._type = PE_PinnedShapeType_NamedObstacle
        agent: "iAgent" = None
        id: "char" = None
        mesh.retrieveNamedObstacleByIndex(i, agent, id)
        added._name = id
        p = agent.getPosition()
        added._anchorIndex = SizeL(result._anchors)
        AddAnonymousAnchor(mesh, p, anchorHeight, result)
        placedShape = FromI(agent).refPlacedShape()
        j: "tSigned32" = None
        for j in range(0, placedShape.sides()):
            added._coords.push_back(placedShape.vertex(j).getX() - p.x)
            added._coords.push_back(placedShape.vertex(j).getY() - p.y)
