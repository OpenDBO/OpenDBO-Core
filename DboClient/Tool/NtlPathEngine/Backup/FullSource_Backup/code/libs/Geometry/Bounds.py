# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/Bounds.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/Bounds.cpp` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.Bounds import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)

bool
def BoundsOverlap(min1, max1, min2, max2):
    if min1.getX() >= max2.getX():
        return False
    if min1.getY() >= max2.getY():
        return False
    if min2.getX() >= max1.getX():
        return False
    if min2.getY() >= max1.getY():
        return False
    return True

bool
def BoundsOverlap_Inclusive(min1, max1, min2, max2):
    if min1.getX() > max2.getX():
        return False
    if min1.getY() > max2.getY():
        return False
    if min2.getX() > max1.getX():
        return False
    if min2.getY() > max1.getY():
        return False
    return True
