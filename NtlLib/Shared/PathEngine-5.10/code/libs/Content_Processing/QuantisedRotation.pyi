# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/QuantisedRotation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/QuantisedRotation.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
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
