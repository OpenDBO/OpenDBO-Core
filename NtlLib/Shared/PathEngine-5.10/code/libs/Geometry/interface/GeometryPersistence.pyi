# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/GeometryPersistence.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/GeometryPersistence.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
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

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)

def PointFromString(str, point) -> None: ...
def IntersectionFromString(str, result) -> None: ...
def Point3FromString(str, point) -> None: ...
def LineFromString(str, result) -> None: ...
def VerticesFromString(str, result) -> None: ...
def VerticesToString(vertices) -> "str": ...
