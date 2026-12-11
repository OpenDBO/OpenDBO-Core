# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/GenerateHullsForVisualisation.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/GenerateHullsForVisualisation.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
from interface.GenerateHullsForVisualisation import *  # noqa: F403 (it is fine)
from BuildSolidObjects import *  # noqa: F403 (it is fine)
from tMesh_Simple3D import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)

void: "static" = None
def CopyMeshContents(fromMesh, toMesh):
    fromE = fromMesh.beginEdge()
    toE = toMesh.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        toE._z = float(fromE.vertex()._p.getZ())
        toE.toNextInMesh()
    while fromE.toNextInMesh():
        fromV = fromMesh.beginVertex()
    toV = toMesh.beginVertex()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        toV._x = fromV._p.getX()
        toV._y = fromV._p.getY()
        toV += 1
    while (fromV += 1).valid():
        pass  # TODO(snake): port the rest of this

    void
def GenerateHullsForVisualisation(solidObjects, result):
    assertR(result.empty())
    list solidObjectMeshes
    BuildSolidObjects(solidObjects, solidObjectMeshes)
    i: "tSigned32" = None
    for i in range(0, SizeL(solidObjectMeshes)):
        objectMesh3D: "tMesh_3D" = None
        objectMesh3D.copyStructure(*solidObjectMeshes[i])
        CopyMeshContents(*solidObjectMeshes[i], objectMesh3D)
        result.append(objectMesh3D)
