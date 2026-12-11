# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/ImportMesh.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/ImportMesh.cpp` (374 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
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

from platform_common.Header import *  # noqa: F403 (it is fine)

from Max import *  # noqa: F403 (it is fine)
from modstack import *  # noqa: F403 (it is fine)
from istdplug import *  # noqa: F403 (it is fine)
from linshape import *  # noqa: F403 (it is fine)
from utilapi import *  # noqa: F403 (it is fine)
# #undef assert

from ImportMesh import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cMesh import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cShape import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

void: "static" = None
def SetFaceColours(maxMesh, i, r, g, b):
    maxMesh.vertCol[i * 3 + 0].x = r
    maxMesh.vertCol[i * 3 + 0].y = g
    maxMesh.vertCol[i * 3 + 0].z = b
    maxMesh.vertCol[i * 3 + 1].x = r
    maxMesh.vertCol[i * 3 + 1].y = g
    maxMesh.vertCol[i * 3 + 1].z = b
    maxMesh.vertCol[i * 3 + 2].x = r
    maxMesh.vertCol[i * 3 + 2].y = g
    maxMesh.vertCol[i * 3 + 2].z = b

INode*
def ImportMesh(ip, mesh, scale):
    triObject = CreateNewTriObject()
    assertD(triObject)
    obj = triObject
    derivedObject = CreateDerivedObject(obj)
    node = ip.CreateObjectNode(derivedObject)

    # Name the node and make the name unique.
    TSTR name(_T("ground_Imported"))
    ip.MakeNameUnique(name)
    node.SetName(name)

    maxMesh = triObject.GetMesh()

    success: "int" = None
    success = maxMesh.setNumVerts(mesh.vertices())
    assertD(success)
    i: "tSigned32" = None
    for i in range(0, mesh.vertices()):
        maxP: "Point3" = None
        maxP.x = mesh.vertexX(i)
        maxP.y = mesh.vertexY(i)
        maxP.z = mesh.vertexZ(i)
        maxP /= scale
        maxMesh.verts[i] = maxP

    success = maxMesh.setNumFaces(mesh.faces())
    assertD(success)
    vertexColoursRequired = False
    for i in range(0, mesh.faces()):
        j: "tSigned32" = None
        for j in range(0, 3):
            maxMesh.faces[i].v[2 - j] = mesh.vertexIndex(i, j)
        maxMesh.faces[i].setMatID(mesh.faceAttribute(i, PE_FaceAttribute_SurfaceType))
        if mesh.faceAttribute(i, PE_FaceAttribute_SectionID) != -1:
            vertexColoursRequired = True
        if mesh.faceAttribute(i, PE_FaceAttribute_MarksPortal) == 1:
            vertexColoursRequired = True
        if mesh.faceAttribute(i, PE_FaceAttribute_MarksTerrainPortal) == 1:
            vertexColoursRequired = True
        if mesh.faceAttribute(i, PE_FaceAttribute_MarksExternalShape) == 1:
            vertexColoursRequired = True
        if mesh.faceAttribute(i, PE_FaceAttribute_MarksConnectingEdge) == 1:
            vertexColoursRequired = True

    if vertexColoursRequired:
        success = maxMesh.setNumVCFaces(mesh.faces())
        assertD(success)
        success = maxMesh.setNumVertCol(mesh.faces() * 3)
        assertD(success)
        for i in range(0, mesh.faces()):
            colourFace = maxMesh.vcFace[i]
            colourFace.t[0] = i * 3 + 0
            colourFace.t[1] = i * 3 + 1
            colourFace.t[2] = i * 3 + 2
            sectionID = mesh.faceAttribute(i, PE_FaceAttribute_SectionID)
            if mesh.faceAttribute(i, PE_FaceAttribute_MarksPortal) == 1:
                SetFaceColours(maxMesh, i, 0., 0., 1.)
            elif mesh.faceAttribute(i, PE_FaceAttribute_MarksTerrainPortal) == 1:
                SetFaceColours(maxMesh, i, 1., 0., 1.)
            elif mesh.faceAttribute(i, PE_FaceAttribute_MarksExternalShape) == 1:
                SetFaceColours(maxMesh, i, 0., 0., 0.)
            elif mesh.faceAttribute(i, PE_FaceAttribute_MarksConnectingEdge) == 1:
                SetFaceColours(maxMesh, i, 0., 1., 1.)
            elif sectionID >= 0 and sectionID <= 254:
                g = 1. - float(sectionID) / 255.
                SetFaceColours(maxMesh, i, 0., g, 0.)
            else:
                #... check and warn if sectionID is not in range
                SetFaceColours(maxMesh, i, 1., 1., 1.)

    # Redraw the viewports
    ip.RedrawViews(ip.GetTime())

    return node

static INode*
def CreateAnchor(ip, p, startHeight, endHeight, orientation, orientationIndicatorLength, scale, baseName, makeNameUnique):
    linearShape = LinearShape()
    assertD(linearShape)
    obj = linearShape
    derivedObject = CreateDerivedObject(obj)

    node = ip.CreateObjectNode(derivedObject)

    # Name the node and make the name unique.
    TSTR name(_T(baseName))
    if makeNameUnique:
        ip.MakeNameUnique(name)
    node.SetName(name)

    shape = linearShape.GetShape()

    line = shape.NewLine()
    PolyPt p1, p2
    p1.p.x = p.getX()
    p1.p.y = p.getY()
    p1.p.z = startHeight
    p2.p.x = p.getX()
    p2.p.y = p.getY()
    p2.p.z = endHeight

    p1.p /= scale
    p2.p /= scale

    line.Append(p1)
    line.Append(p2)

    if orientation:
        radians = float(orientation)
        radians *= 6.283185
        radians /= 1048576
        dx = sinf(radians) * orientationIndicatorLength
        dy = cosf(radians) * orientationIndicatorLength
        p3: "PolyPt" = None
        p3.p.x = p.getX() + dx
        p3.p.y = p.getY() + dy
        p3.p.z = endHeight
        line.Append(p3)

    m3: "Matrix3" = None
    m3.IdentityMatrix()
    node.Move(ip.GetTime(), m3, p1.p, False, True, PIV_PIVOT_ONLY, False)

    return node

static INode*
def CreateShapePolygon(ip, points, height, scale, baseName, makeNameUnique):
    linearShape = LinearShape()
    assertD(linearShape)
    obj = linearShape
    derivedObject = CreateDerivedObject(obj)

    node = ip.CreateObjectNode(derivedObject)

    # Name the node and make the name unique.
    TSTR name(_T(baseName))
    if makeNameUnique:
        ip.MakeNameUnique(name)
    node.SetName(name)

    shape = linearShape.GetShape()

    line = shape.NewLine()
    i: "tSigned32" = None
    for i in range(0, SizeL(points) / 2):
        pp: "PolyPt" = None
        pp.p.x = points[i * 2]
        pp.p.y = points[i * 2 + 1]
        pp.p.z = height
        pp.p /= scale
        line.Append(pp)
    line.flags |= POLYLINE_CLOSED
    return node

#static tPoint
#AveragePoint(const std::vector<tPoint>& points)
#{
#    assertD(!points.empty());
#    double x = points[0].getX();
#    double y = points[0].getY();
#    double divisor = 1.0;
#    tSigned32 i;
#    for(i = 1; i != points.size(); ++i)
#    {
#        x += points[i].getX();
#        y += points[i].getY();
#        divisor += 1.0;
#    }
#    return tPoint(static_cast<tSigned32>(x / divisor), static_cast<tSigned32>(y / divisor), WORLD_RANGE);
#}

void: "static" = None
def ImportBaseObstacle(ip, parent, points, height, heightRange, scale):
    polygon = CreateShapePolygon(ip, points, height, scale, "baseObstacle_imported", True)
    parent.AttachChild(polygon)

void: "static" = None
def ImportNamedObstacle(ip, parent, points, height, heightRange, scale, name):
    str fullName("obstacle_")
    fullName.append(name)
    polygon = CreateShapePolygon(ip, points, height, scale, fullName.c_str(), False)
    parent.AttachChild(polygon)

void
def ImportAnchorsAndPinnedShapes(ip, parent, anchorsAndShapes, anchorHeight, scale):
    i: "tSigned32" = None
    list anchorNodes(anchorsAndShapes.numberOfAnchors())
    for i in range(0, anchorsAndShapes.numberOfAnchors()):
        tSigned32 x, y
        float zStart, zEnd
        anchorsAndShapes.anchor_HorizontalPosition(i, x, y)
        anchorsAndShapes.anchor_VerticalRange(i, zStart, zEnd)
        tPoint p(x, y, WORLD_RANGE)
        name: "str" = None
        if anchorsAndShapes.anchor_Attribute(i, PE_AnchorAttribute_ResolvesToTerrain) == 1:
            name.append("terrainAnchor_")
        else:
            name.append("anchor_")
        makeNameUnique: "bool" = None
        if anchorsAndShapes.anchor_Name(i)[0]:
            name.append(anchorsAndShapes.anchor_Name(i))
            makeNameUnique = False
        else:
            name.append("#")
            makeNameUnique = True
        orientation = anchorsAndShapes.anchor_Orientation(i)
        anchorNodes[i] = CreateAnchor(ip, p, zStart, zEnd, orientation, anchorHeight / 3., scale, name.c_str(), makeNameUnique)
        parent.AttachChild(anchorNodes[i])
    for i in range(0, anchorsAndShapes.numberOfPinnedShapes()):
        anchorIndex = anchorsAndShapes.pinnedShape_AnchorIndex(i)
        vertices = anchorsAndShapes.pinnedShape_NumberOfVertices(i)
        list points(vertices * 2)
        tSigned32 centreX, centreY
        anchorsAndShapes.anchor_HorizontalPosition(anchorIndex, centreX, centreY)
        j: "tSigned32" = None
        for j in range(0, vertices):
            anchorsAndShapes.pinnedShape_Vertex(i, j, points[j * 2], points[j * 2 + 1])
            points[j * 2] += centreX
            points[j * 2 + 1] += centreY
        float zStart, zEnd
        anchorsAndShapes.anchor_VerticalRange(anchorIndex, zStart, zEnd)
        heightRange = zEnd - zStart
        assertC(PE_PinnedShapeAttribute_Top == 0)
        assertC(PE_PinnedShapeType_Top == 1)
        if anchorsAndShapes.pinnedShape_Attribute(i, PE_PinnedShapeAttribute_Type) == PE_PinnedShapeType_BurntIn:
            ImportBaseObstacle(ip, anchorNodes[anchorIndex], points, zEnd, heightRange, scale)
        else:
            assertD(anchorsAndShapes.pinnedShape_Attribute(i, PE_PinnedShapeAttribute_Type) == PE_PinnedShapeType_NamedObstacle)
            ImportNamedObstacle(ip, anchorNodes[anchorIndex], points, zEnd, heightRange, scale, anchorsAndShapes.pinnedShape_Name(i))
    ip.RedrawViews(ip.GetTime())
