# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ConvertToMesh3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/ConvertToMesh3D.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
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
from ConvertToMesh3D import *  # noqa: F403 (it is fine)
from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.PlaneEquation import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.ValidateMesh_Import import *  # noqa: F403 (it is fine)
from common.TemplateMesh.External import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

void
def ConvertToMesh3D(vertices, from, to):
    assertD(to.empty())
    assertD(not from.empty())

    to.copyStructure(from)

    fromV = from.beginVertex()
    toV = to.beginVertex()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        p = fromV.dynamicPoint(vertices)
        toV._x = p.x().asLong()
        assertD(toV._x == p.x())
        toV._y = p.y().asLong()
        assertD(toV._y == p.y())
        toV += 1
    while (fromV += 1).valid():

        fromE = from.beginEdge()
    toE = to.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        toE._z = float(fromE._approximateZ)
        toE.toNextInMesh()
    while fromE.toNextInMesh():

        to.consolidate()
    AddExternalFaces(to)
    to.consolidate()
    assertD(ValidateMesh_Import(to))
    CalculatePlaneEquations(to)
