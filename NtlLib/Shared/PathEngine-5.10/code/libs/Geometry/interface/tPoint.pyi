# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/tPoint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/tPoint.h` (19 lines of C++)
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
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point2 import *  # noqa: F403 (it is fine)
from platform_common.PointTraits import *  # noqa: F403 (it is fine)
tMultiplier = tPoint.tMultiplier

def LengthSquared(vector, result) -> None: ...
def CompareDistances(lhs, rhs) -> "int": ...
