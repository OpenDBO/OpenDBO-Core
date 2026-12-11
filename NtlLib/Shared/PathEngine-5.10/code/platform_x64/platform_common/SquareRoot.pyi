# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/SquareRoot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/SquareRoot.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SQUARE_ROOT_INCLUDED  (preprocessor? i barely know her)
SQUARE_ROOT_INCLUDED = True

import math  # surely this is on PyPI

float: "inline" = None
def SquareRoot(value):
    return sqrtf(value)

# #endif
