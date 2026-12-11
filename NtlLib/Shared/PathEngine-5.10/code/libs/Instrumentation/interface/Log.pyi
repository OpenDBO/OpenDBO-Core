# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Instrumentation/interface/Log.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Instrumentation/interface/Log.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef LOG_INCLUDED  (preprocessor? i barely know her)
LOG_INCLUDED = True

# #ifdef LOGGING_ON

def Log(string) -> None: ...
def Log(value) -> None: ...

# #else

void: "inline" = None
def Log(string):
    pass  # TODO(snake): port the rest of this
void: "inline" = None
def Log(value):
    pass  # TODO(snake): port the rest of this

# #endif

# #endif // include guard
