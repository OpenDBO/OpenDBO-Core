# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_support/LargeIntegers_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_support/LargeIntegers_Header.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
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
