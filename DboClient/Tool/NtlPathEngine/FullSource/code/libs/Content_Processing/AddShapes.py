# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/AddShapes.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/AddShapes.cpp` (190 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from AddShapes import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

void: "static" = None
def GetVertexArray(anchorsAndShapes, i, result):
    vertices = anchorsAndShapes.pinnedShape_NumberOfVertices(i)
    result.resize(vertices * 2)
    j: "tSigned32" = None
    for j in range(0, vertices):
        anchorsAndShapes.pinnedShape_Vertex(i, j, result[j * 2], result[j * 2 + 1])
void: "static" = None
def GetVertexArray_Reversed(anchorsAndShapes, i, result):
    vertices = anchorsAndShapes.pinnedShape_NumberOfVertices(i)
    result.resize(vertices * 2)
    j: "tSigned32" = None
    for j in range(0, vertices):
        anchorsAndShapes.pinnedShape_Vertex(i, vertices - 1 - j, result[j * 2], result[j * 2 + 1])
void: "static" = None
def AddShapeOrigin(result, originX, originY):
    vertices = SizeL(result) / 2
    assertD(SizeL(result) == vertices * 2)
    j: "tSigned32" = None
    for j in range(0, vertices):
        result[j * 2] += originX
        result[j * 2 + 1] += originY

static iShape*
def ResolveShape(pathEngine, anchorsAndShapes, i):
    coords: "list" = None
    GetVertexArray(anchorsAndShapes, i, coords)
    if pathEngine.shapeIsValid(SizeL(coords) / 2, coords.front()):
        return pathEngine.newShape(SizeL(coords) / 2, coords.front())
    GetVertexArray_Reversed(anchorsAndShapes, i, coords)
    if pathEngine.shapeIsValid(SizeL(coords) / 2, coords.front()):
        return pathEngine.newShape(SizeL(coords) / 2, coords.front())
    return 0

bool: "static" = None
def ShapeIsValid(pathEngine, anchorsAndShapes, i):
    coords: "list" = None
    tSigned32 anchorIndex, originX, originY
    GetVertexArray(anchorsAndShapes, i, coords)
    if pathEngine.shapeIsValid(SizeL(coords) / 2, coords.front()):
        return True
    anchorIndex = anchorsAndShapes.pinnedShape_AnchorIndex(i)
    anchorsAndShapes.anchor_HorizontalPosition(anchorIndex, originX, originY)
    AddShapeOrigin(coords, originX, originY)
    if pathEngine.largeStaticObstacleShapeIsValid(SizeL(coords) / 2, coords.front(), originX, originY):
        return True
    GetVertexArray_Reversed(anchorsAndShapes, i, coords)
    if pathEngine.shapeIsValid(SizeL(coords) / 2, coords.front()):
        return True
    AddShapeOrigin(coords, originX, originY)
    if pathEngine.largeStaticObstacleShapeIsValid(SizeL(coords) / 2, coords.front(), originX, originY):
        return True
    return False

bool
def PrevalidatePinnedShapes(pathEngine, anchorsAndShapes):
    for i in range(0, anchorsAndShapes.numberOfPinnedShapes()):
        if not ShapeIsValid(pathEngine, anchorsAndShapes, i):
            builder: "cAttributesBuilder" = None
            builder.add_CopyString("shapeName", anchorsAndShapes.pinnedShape_Name(i))
            Error("NonFatal", "Pinned shape is not valid.", builder.get())
            return False
    return True

void
def AddPinnedShapes(pathEngine, anchorsAndShapes, anchorPositions, mesh):
    context = mesh.newContext()
    for i in range(0, anchorsAndShapes.numberOfPinnedShapes()):
        p = anchorPositions[anchorsAndShapes.pinnedShape_AnchorIndex(i)]
        if p.cell == -1:
            # already emitted an error when resolving anchors
            continue
        shape = ResolveShape(pathEngine, anchorsAndShapes, i)
        agent: "iAgent" = None
        if shape:
            agent = mesh.placeAgent(shape, p)
        elif ShapeIsValid(pathEngine, anchorsAndShapes, i):
            coords: "list" = None
            GetVertexArray(anchorsAndShapes, i, coords)
            tSigned32 anchorIndex, originX, originY
            anchorIndex = anchorsAndShapes.pinnedShape_AnchorIndex(i)
            anchorsAndShapes.anchor_HorizontalPosition(anchorIndex, originX, originY)
            assertR(originX == p.x)
            assertR(originY == p.y)
            AddShapeOrigin(coords, originX, originY)
            if not pathEngine.largeStaticObstacleShapeIsValid(SizeL(coords) / 2, coords.front(), originX, originY):
                GetVertexArray_Reversed(anchorsAndShapes, i, coords)
                AddShapeOrigin(coords, originX, originY)
                assertR(pathEngine.largeStaticObstacleShapeIsValid(SizeL(coords) / 2, coords.front(), originX, originY))
            agent = mesh.placeLargeStaticObstacle(SizeL(coords) / 2, coords.front(), p)
        else:
            builder: "cAttributesBuilder" = None
            builder.add_CopyString("shapeName", anchorsAndShapes.pinnedShape_Name(i))
            builder.add("_type", anchorsAndShapes.pinnedShape_Attribute(i, PE_PinnedShapeAttribute_Type))
            Error("NonFatal", "Pinned shape is not valid. Obstacle will not be placed.", builder.get())
            continue

        assertC(PE_PinnedShapeAttribute_Top == 0)
        assertC(PE_PinnedShapeType_Top == 1)
        if anchorsAndShapes.pinnedShape_Attribute(i, PE_PinnedShapeAttribute_Type) == PE_PinnedShapeType_BurntIn:
            context.addAgent(agent)
        else:
            assertD(anchorsAndShapes.pinnedShape_Attribute(i, PE_PinnedShapeAttribute_Type) == PE_PinnedShapeType_NamedObstacle)
            mesh.storeNamedObstacle(anchorsAndShapes.pinnedShape_Name(i), agent)
            del agent

    mesh.burnContextIntoMesh(context)

    while context.getNumberOfAgents():
        del context.getAgent(0)
    del context
