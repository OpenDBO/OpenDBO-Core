# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathEngineHelper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathEngineHelper.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPathEngineHelper.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 14
# Abstract		: Pathengine common helper function
#
# Desc:
#

# Collision test for AABB
def NTLPE_RangesOverlap(r1, r2) -> "bool": ...

# Inclusion Test r1 in r2
def NTLPE_RangesInclusion(srcRange, destRange) -> "bool": ...

# Length r1 to r2
def NTLPE_RangesLengthTo(r1, r2) -> "int": ...

# Alocated Buffer
def NTLPE_LoadBinary_AllocatedBuffer(filename, size) -> "char": ...

# Free Buffer
def NTLPE_FreeBuffer(buffer) -> None: ...
