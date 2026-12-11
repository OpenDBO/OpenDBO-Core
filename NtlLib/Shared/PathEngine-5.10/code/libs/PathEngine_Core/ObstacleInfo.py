# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ObstacleInfo.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ObstacleInfo.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from interface.ObstacleInfo import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from common.interface.iOutputStream_Operators import *  # noqa: F403 (it is fine)
from platform_common.FloatPersistence import *  # noqa: F403 (it is fine)

void
def checksum(self, os, shape):
    os << _position.f.index()
    os << _position.p.getX()
    os << _position.p.getY()

    os << shape.sides()
    i: "tSigned32" = None
    for i in range(0, shape.sides()):
        os << shape.vertex(i).getX()
        os << shape.vertex(i).getY()

    persistent = FloatToPersistent(_costToTraverse)
    os << persistent
    os << _directionForCostToTraverse.getX()
    os << _directionForCostToTraverse.getY()
