# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_common/Directory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_common/Directory.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PLATFORM_COMMON__DIRECTORY_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON__DIRECTORY_INCLUDED = True

from common.STL.string import *  # noqa: F403 (it is fine)

inline str
def WorkingDirectory():
    return ""
inline str
def ResourceRootDirectory():
    return "..\\"
inline str
def ResultsDirectory():
    return "..\\..\\"

STATIC_STRING_FOR_FILE_IN_WORKING_DIRECTORY = lambda fileName: fileName

char: "inline" = None
def PathSeparator():
    return '\\'

# #endif
