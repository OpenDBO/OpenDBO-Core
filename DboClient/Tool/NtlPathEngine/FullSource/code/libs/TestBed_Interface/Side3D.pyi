# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/Side3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/Side3D.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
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

class eSide3D(IntEnum):
    S3D_PARALLEL_OR_INTERSECTS = auto()
    S3D_CLOCKWISE = auto()
    S3D_ANTICLOCKWISE = auto()

cVector3F = object  # forward declaration (python: "what is a forward declaration")
def Side3D_Reference(lhsStart, lhsEnd, rhsStart, rhsEnd) -> "eSide3D": ...

cPlueckerLine = object  # forward declaration (python: "what is a forward declaration")
def Side3D(lhs, rhs) -> "eSide3D": ...
