# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/AnchorsAndShapesFromMaya.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/AnchorsAndShapesFromMaya.cpp` (322 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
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
import maya.mfndagnode  # surely this is on PyPI
import maya.mfnnurbscurve  # surely this is on PyPI
import maya.mdagpath  # surely this is on PyPI
import maya.mpoint  # surely this is on PyPI
from AnchorsAndShapesFromMaya import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.AnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI

void: "static" = None
def ProcessShape(transformDagPath, toBuild, name, origin, scale, asNamedObstacle):
    status: "MStatus" = None
    MDagPath dagPath(transformDagPath)
        numberOfShapesBelow: "int" = None
        status = dagPath.numberOfShapesDirectlyBelow(numberOfShapesBelow)
        assertR(status == MStatus.kSuccess)
        if numberOfShapesBelow != 1:
            builder: "cAttributesBuilder" = None
            builder.add("dagPath", transformDagPath.fullPathName().asChar())
            Error("NonFatal", "Bad DAG structure around an object marked up as a pinned shape, skipping.", builder.get())
            return
    status = dagPath.extendToShapeDirectlyBelow(0)
    assertR(status == MStatus.kSuccess)

    MFnNurbsCurve nurbsCurve(dagPath, status)
    if status == MStatus.kFailure:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Cannot construct MFnNurbsCurve from object markup up as a pinned shape, skipping.", builder.get())
        return

    form = nurbsCurve.form(status)
    assertR(status == MStatus.kSuccess)
    if form != MFnNurbsCurve.kPeriodic:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Pinned shape form must be 'periodic', skipping.", builder.get())
        return

    degree = nurbsCurve.degree(status)
    assertR(status == MStatus.kSuccess)
    if degree != 1:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Pinned shapes must be degree 1, skipping.", builder.get())
        return

    numCVs = nurbsCurve.numCVs(status)
    assertR(status == MStatus.kSuccess)
    numSpans = nurbsCurve.numSpans(status)
    assertR(status == MStatus.kSuccess)
    numKnots = nurbsCurve.numKnots(status)
    assertR(status == MStatus.kSuccess)

    if numCVs != numSpans + 1:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Bad pinned shape, numCVs != numSpans + 1, skipping. (Pinned shapes must be linear.)", builder.get())
        return
    if numKnots != numSpans + 1:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Bad pinned shape, numKnots != numSpans + 1, skipping. (Pinned shapes must be linear.)", builder.get())
        return

    if numSpans < 3:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Pinned shape has less than 3 points, shape will be skipped.", builder.get())
        return

    addTo = toBuild._pinnedShapes

    addTo.push_back(cPinnedShape())
    if asNamedObstacle:
        addTo.back()._type = PE_PinnedShapeType_NamedObstacle
    else:
        addTo.back()._type = PE_PinnedShapeType_BurntIn
    addTo.back()._name = name
    addTo.back()._anchorIndex = SizeL(toBuild._anchors)
    addTo.back()._coords.resize(numSpans * 2)
    for i in range(0, numSpans):
        p: "MPoint" = None
        status = nurbsCurve.getCV(i, p, MSpace.kWorld)
        assertR(status == MStatus.kSuccess)
        addTo.back()._coords[i * 2 + 0] = tSigned32(p.z * scale) - origin.getX()
        addTo.back()._coords[i * 2 + 1] = tSigned32(p.x * scale) - origin.getY()

void: "static" = None
def ProcessAnchor(transformDagPath, dagPath, toBuild, name, scale, resolvesToTerrain):
    status: "MStatus" = None
    MFnNurbsCurve nurbsCurve(dagPath, status)
    if status == MStatus.kFailure:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Cannot construct MFnNurbsCurve from object with anchor prefix, skipping.", builder.get())
        return

    form = nurbsCurve.form(status)
    assertR(status == MStatus.kSuccess)
    if form != MFnNurbsCurve.kOpen:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Anchor form must be 'open', skipping.", builder.get())
        return

    degree = nurbsCurve.degree(status)
    assertR(status == MStatus.kSuccess)
    if degree != 1:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Anchors must be degree 1, skipping.", builder.get())
        return

    numCVs = nurbsCurve.numCVs(status)
    assertR(status == MStatus.kSuccess)
    numSpans = nurbsCurve.numSpans(status)
    assertR(status == MStatus.kSuccess)
    numKnots = nurbsCurve.numKnots(status)
    assertR(status == MStatus.kSuccess)

    if numSpans != 1 and numSpans != 2:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Anchor has number of spans not equal to 2 or 3, skipping.", builder.get())
        return

    if numCVs != numSpans + 1:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Bad anchor, numCVs != numSpans + 1, skipping. (Anchors must be linear curves with 2 or 3 spans.)", builder.get())
        return
    if numKnots != numSpans + 1:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "Bad anchor, numKnots != numSpans + 1, skipping. (Anchors must be linear curves with 2 or 3 spans.)", builder.get())
        return

    points = [None] * 3  # was MPoint[3]
    status = nurbsCurve.getCV(0, points[0], MSpace.kWorld)
    assertR(status == MStatus.kSuccess)
    status = nurbsCurve.getCV(1, points[1], MSpace.kWorld)
    assertR(status == MStatus.kSuccess)
    if numSpans == 2:
        status = nurbsCurve.getCV(2, points[2], MSpace.kWorld)
        assertR(status == MStatus.kSuccess)

    #.... seems to be difficult to make these exactly identical
    #.... could warn if not close to vertical, though
    #    if(points[0].x != points[1].x || points[0].z != points[1].z)
    #    {
    #        cAttributesBuilder builder;
    #        builder.add("dagPath", dagPath.fullPathName().asChar());
    #        Error("NonFatal", "Bad anchor, first span is not exactly vertical, skipping.", builder.get());
    #        return;
    #    }

    origin: "tPoint" = None
        originX = tSigned32(points[1].z * scale)
        originY = tSigned32(points[1].x * scale)
        if originX < -WORLD_RANGE or originX > WORLD_RANGE or originY < -WORLD_RANGE or originY > WORLD_RANGE:
            builder: "cAttributesBuilder" = None
            builder.add("dagPath", dagPath.fullPathName().asChar())
            Error("NonFatal", "Anchor is outside world range.", builder.get())
            return
        origin = tPoint(originX, originY, WORLD_RANGE)

    childCount = transformDagPath.childCount(status)
    assertR(status == MStatus.kSuccess)
    for i in range(0, childCount):
        child = transformDagPath.child(i, status)
        assertR(status == MStatus.kSuccess)
        childDagPath = transformDagPath
        status = childDagPath.push(child)
        assertR(status == MStatus.kSuccess)

        MFnDagNode dagNode(childDagPath, status)
        assertR(status == MStatus.kSuccess)
        name = dagNode.name(status)
        assertR(status == MStatus.kSuccess)
        nameAsChar = name.asChar()
        if strncmp(nameAsChar, "baseObstacle_", 13) == 0:
            ProcessShape(childDagPath, toBuild, nameAsChar + 13, origin, scale, False)
        elif strncmp(nameAsChar, "obstacle_", 9) == 0:
            ProcessShape(childDagPath, toBuild, nameAsChar + 9, origin, scale, True)

    toBuild._anchors.push_back(cAnchor())
    if name[0] == '_':
        # 'anonymous' anchor
        toBuild._anchors.back()._name = "#"
        toBuild._anchors.back()._name.append(name + 1)
    else:
        toBuild._anchors.back()._name = name

    toBuild._anchors.back()._x = origin.getX()
    toBuild._anchors.back()._y = origin.getY()
    toBuild._anchors.back()._zStart = float(points[0].y * scale)
    toBuild._anchors.back()._zEnd = float(points[1].y * scale)
    toBuild._anchors.back()._resolvesToTerrain = resolvesToTerrain

    toBuild._anchors.back()._orientation = 0
    if numSpans == 2:
        axisX = points[2].z - points[1].z
        axisY = points[2].x - points[1].x
        orientationAtan2 = atan2(axisY, axisX)
        multiplier = 1048576.0 / 6.283185307
        orientationL = tSigned32(orientationAtan2 * multiplier)
        orientationPathEngine = ((262144 - orientationL) & 1048575)
        toBuild._anchors.back()._orientation = orientationPathEngine

void
def BuildAnchorsAndShapesFromMaya(toProcess, scale, result):
    for i in range(0, toProcess.size()):
        status: "MStatus" = None
        shapePath = toProcess[i]
        transformPath = shapePath
        status = transformPath.pop(1)
        assertR(status == MStatus.kSuccess)
        if status != MStatus.kSuccess:
            continue
        MFnDagNode dagNode(transformPath, status)
        assertR(status == MStatus.kSuccess)
        if status != MStatus.kSuccess:
            continue
        name = dagNode.name(status)
        assertR(status == MStatus.kSuccess)
        if status != MStatus.kSuccess:
            continue
        nameAsChar = name.asChar()
        if strncmp(nameAsChar, "anchor_", 7) == 0:
            ProcessAnchor(transformPath, shapePath, result, nameAsChar + 7, scale, False)
        elif strncmp(nameAsChar, "terrainAnchor_", 14) == 0:
            ProcessAnchor(transformPath, shapePath, result, nameAsChar + 14, scale, True)
