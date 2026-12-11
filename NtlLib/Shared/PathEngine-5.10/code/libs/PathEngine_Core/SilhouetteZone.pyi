# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/SilhouetteZone.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/SilhouetteZone.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef SILHOUETTEZONE_INCLUDED  (preprocessor? i barely know her)
SILHOUETTEZONE_INCLUDED = True

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

class eSilhouetteZone(IntEnum):
    SZ_NOTSILHOUETTE = auto()
    SZ_LEFTSILHOUETTE = auto()
    SZ_RIGHTSILHOUETTE = auto()
def ZoneFor(before, after, p) -> "eSilhouetteZone": ...
def ZoneFor(axis_before, axis_after, offset) -> "eSilhouetteZone": ...

def OppositeZone(zone) -> "eSilhouetteZone":
    assertD(zone!=SZ_NOTSILHOUETTE)
    if zone==SZ_LEFTSILHOUETTE:
        return SZ_RIGHTSILHOUETTE
    return SZ_LEFTSILHOUETTE

# #endif //include guard
