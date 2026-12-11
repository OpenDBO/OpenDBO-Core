# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/QuantisedRotation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/QuantisedRotation.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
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

void
def QuantisedRotationCoefficients(rotation, sinOf, cosOf): ...

tSigned32: "inline" = None
def QuantisedRotationDivisor():
    return 4096  # 2 ^ 12
tSigned32: "inline" = None
def QuantisedRotationAsPathEngineAngle(rotation):
    return rotation * (1048576 / 4096)
tSigned32: "inline" = None
def MaximumValueSupportedByQuantisedRotation():
    return 524287  # 2^19 - 1
tSigned32: "inline" = None
def QuantisedRotationNumberOfRotations():
    return 64
