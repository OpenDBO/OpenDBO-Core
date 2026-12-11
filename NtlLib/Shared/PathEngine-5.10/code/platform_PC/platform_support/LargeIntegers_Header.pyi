# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_support/LargeIntegers_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_support/LargeIntegers_Header.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef LARGE_INTEGERS_HEADER_INCLUDED  (preprocessor? i barely know her)
LARGE_INTEGERS_HEADER_INCLUDED = True

class cLargeInteger2:
    # public:  (we are all consenting adults here)

    self.digits = [None] * 3  # was tUnsigned32[3]

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, value): ...

class cLargeInteger4:
    # public:  (we are all consenting adults here)

    self.digits = [None] * 5  # was tUnsigned32[5]

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, value): ...
    def __init__(self, value): ...

# #endif
