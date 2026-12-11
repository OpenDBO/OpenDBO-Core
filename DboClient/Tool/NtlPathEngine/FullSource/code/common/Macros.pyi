# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/Macros.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/Macros.h` (10 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef MACROS_INCLUDED  (preprocessor? i barely know her)
MACROS_INCLUDED = True

CONCATENATE_DIRECT = lambda s1, s2: s1##s2
CONCATENATE = lambda s1, s2: CONCATENATE_DIRECT(s1, s2)
ANON = lambda str: CONCATENATE(str, __LINE__)

# #endif
