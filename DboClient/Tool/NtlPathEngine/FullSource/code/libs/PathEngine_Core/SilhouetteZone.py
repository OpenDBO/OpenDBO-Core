# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/SilhouetteZone.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/SilhouetteZone.cpp` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from SilhouetteZone import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)

def ZoneFor(before, after, p) -> "eSilhouetteZone":
    if before.side(p)!=SIDE_RIGHT:
        if after.side(p)==SIDE_RIGHT:
            return SZ_LEFTSILHOUETTE
        return SZ_NOTSILHOUETTE
    else:
        if after.side(p)!=SIDE_RIGHT:
            return SZ_RIGHTSILHOUETTE
        return SZ_NOTSILHOUETTE

def ZoneFor(axis_before, axis_after, offset) -> "eSilhouetteZone":
    tLine before(-axis_before,tPoint(0,0,0))
    tLine after(tPoint(0,0,0),axis_after)
    return ZoneFor(before,after,offset)
