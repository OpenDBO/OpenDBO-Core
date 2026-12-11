# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/DevIL/include/IL/ilu_region.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/DevIL/include/IL/ilu_region.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
#
# ImageLib Utility Sources
# Copyright (C) 2000-2002 by Denton Woods
# Last modified: 07/09/2002 <--Y2K Compliant! =]
#
# Filename: src-ILU/src/ilu_region.h
#
# Description: Creates an image region.
#
#-----------------------------------------------------------------------------

# #ifndef ILU_REGION_H  (preprocessor? i barely know her)
ILU_REGION_H = True

from ilu_internal import *  # noqa: F403 (it is fine)


@dataclass  # was a struct
class Edge:
    self.yUpper: "ILint" = None
    ILfloat xIntersect, dxPerScan
    struct Edge *next


# #endif//ILU_REGION_H
