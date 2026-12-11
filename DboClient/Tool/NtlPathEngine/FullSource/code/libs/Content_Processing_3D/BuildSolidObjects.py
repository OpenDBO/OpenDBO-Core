# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/BuildSolidObjects.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/BuildSolidObjects.cpp` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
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
from BuildSolidObjects import *  # noqa: F403 (it is fine)
from ConvexHull3D import *  # noqa: F403 (it is fine)
from tMesh_Simple3D import *  # noqa: F403 (it is fine)
from ValidateVolume import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

void
def BuildSolidObjects(solidObjects, operands):
    emittedOutOfRangeError = False
    points: "list" = None
    i: "tSigned32" = None
    for i in range(0, solidObjects.numberOfConvexSolids()):
        points.resize(solidObjects.convexSolid_Points(i))
        j: "tSigned32" = None
        for j in range(0, solidObjects.convexSolid_Points(i)):
            tSigned32 x, y, z
            solidObjects.convexSolid_Point(i, j, x, y, z)
            if x < -WORLD_RANGE or x > WORLD_RANGE or y < -WORLD_RANGE or y > WORLD_RANGE or z < -WORLD_RANGE or z > WORLD_RANGE:
                if not emittedOutOfRangeError:
                    Error("NonFatal", "BuildMeshFrom3DContent() - Out of range coordinates encountered in solid object data. Objects with out of range coordinates will be skipped.")
                    emittedOutOfRangeError = True
                break
            points[j] = tPoint3(x, y, z, WORLD_RANGE)
        if j != solidObjects.convexSolid_Points(i):
            continue
        operands.push_back(tMesh_Simple3D)
        ConvexHull3D(SizeL(points), points.front(), *operands.back())
        operands.back().consolidate()
        assertD(ValidateVolume(*operands.back()))
