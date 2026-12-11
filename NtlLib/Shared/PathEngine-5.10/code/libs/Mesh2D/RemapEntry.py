# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/RemapEntry.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/RemapEntry.cpp` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from RemapEntry import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.iMeshTranslator import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.InfinitessimallyOffset_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.StandardIotas import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)

void
def RemapEntry(translator, entry, entryLine, remappedEntry):
    edgeLine = GetEdgeLine(entry)
    tIntersection intersection(entryLine, edgeLine)
    offset: "tPoint" = None
    normal = edgeLine.axis().right90()
    if SideOfAxis_SI(normal) == SIDE_LEFT:
        offset = -edgeLine.axis()
    else:
        offset = edgeLine.axis()
    cInfinitessimallyOffset_PointLike<tIntersection> pl(intersection, offset)
    el = entry
    remappedEl = translator.translate(el, pl)
    remappedEntry = remappedEl.asEdge()
