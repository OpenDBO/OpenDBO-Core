# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/RandomPosition.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/RandomPosition.cpp` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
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
from interface.RandomPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.FaceBounds import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.interface.iRandomSequence import *  # noqa: F403 (it is fine)

cInternalPosition
def RandomPosition(mesh, internalFacesInMesh, randomSequence, tries):
    i: "tSigned32" = None
    for i in range(0, tries):
        r = randomSequence.random31()
        rX = randomSequence.random31()
        rY = randomSequence.random31()

        faceIndex = r % internalFacesInMesh

        f = mesh.faceAt(faceIndex)

        tPoint bottomLeft, topRight
        GetFaceBounds<tMesh>(f, bottomLeft, topRight)

        range = topRight - bottomLeft

        tPoint p(bottomLeft.getX() + rX % range.getX(), bottomLeft.getY() + rY % range.getY(), WORLD_RANGE)

        if PointIsInFace<tMesh>(f, p):
            return cInternalPosition(f, p)
    result: "cInternalPosition" = None
    result.setInvalid()
    return result

cInternalPosition
def RandomPosition(mesh, internalFacesInMesh, randomSequence):
    while 1:
        r = randomSequence.random31()
        rX = randomSequence.random31()
        rY = randomSequence.random31()

        faceIndex = r % internalFacesInMesh

        f = mesh.faceAt(faceIndex)

        tPoint bottomLeft, topRight
        GetFaceBounds<tMesh>(f, bottomLeft, topRight)

        range = topRight - bottomLeft

        tPoint p(bottomLeft.getX() + rX % range.getX(), bottomLeft.getY() + rY % range.getY(), WORLD_RANGE)

        if PointIsInFace<tMesh>(f, p):
            return cInternalPosition(f, p)
