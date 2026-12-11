# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/InsideCorner.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/InsideCorner.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)

# returns true if the test point is inside this corner
def InsideCorner(before, after, test) -> "bool": ...

# returns true if the test vector goes inside the corner, no matter where from
def InsideCorner_Vector(before, after, test) -> "bool": ...

# returns true if the test line goes inside the corner, no matter where from
def InsideCorner(before, after, test) -> "bool": ...

# returns true if the line comes from outside the corner and goes inside
def EntersCorner(before, after, test) -> "bool": ...
