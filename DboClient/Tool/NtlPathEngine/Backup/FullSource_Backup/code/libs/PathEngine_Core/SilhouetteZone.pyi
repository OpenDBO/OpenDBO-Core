# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/SilhouetteZone.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/SilhouetteZone.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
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
