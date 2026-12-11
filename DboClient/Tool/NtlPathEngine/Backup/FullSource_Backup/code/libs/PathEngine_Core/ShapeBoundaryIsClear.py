# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ShapeBoundaryIsClear.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ShapeBoundaryIsClear.cpp` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
from ShapeBoundaryIsClear import *  # noqa: F403 (it is fine)
from interface.iCollisionTester import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

bool
def ShapeBoundaryIsClear(qc, shapeSet, indexForShapeToTest, basePointCollision, baseLineCollision):
    shape = shapeSet[indexForShapeToTest]
    assertD(not shape.exitsMesh())
    f = shape.centre().f
    poly = shape.poly()
    tLine line(shape.centre().p, poly.vertex(0))
    f = FaceAtEndOfLine<tMesh>(f, line)
    assertD(f.valid())

    if basePointCollision.testPointCollision(qc, f, poly.vertex(0)):
        return False
    if PointCollision_AgainstShapeSet_IgnoringOneShape(shapeSet, cInternalPosition(f, poly.vertex(0)), indexForShapeToTest):
        return False

    i: "tSigned32" = None
    for i in range(0, poly.sides()):
        line = poly.getBoundaryLine(i)
        endF: "tFace" = None
        if baseLineCollision.testCollisionToXY(qc, f, line, endF):
            return False
        if shapeSet.testCollisionToXY(qc, f, line):
            return False
        f = endF
    return True
