# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/tMesh_3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/tMesh_3D.cpp` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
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
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)
from platform_common.SquareRoot import *  # noqa: F403 (it is fine)

bool
cE3D.operator==(const cE3D& rhs) const
    return _z == rhs._z

bool
cV3D.operator==(const cV3D& rhs) const
    return _x == rhs._x
    and _y == rhs._y

bool
cF3D.operator==(const cF3D& rhs) const
    return _external == rhs._external
    and _heightAtOrigin == rhs._heightAtOrigin
    and _heightForX == rhs._heightForX
    and _heightForY == rhs._heightForY

void
def getNormal(self, x, y, z):
    x = -_heightForX
    y = -_heightForY
    length = SquareRoot(x * x + y * y + 1.)
    x /= length
    y /= length
    z = 1. / length
