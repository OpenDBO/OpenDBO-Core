# -*- coding: utf-8 -*-
"""
DboClient/Client/Addin/Devil/ilu_region.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Addin/Devil/ilu_region.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
