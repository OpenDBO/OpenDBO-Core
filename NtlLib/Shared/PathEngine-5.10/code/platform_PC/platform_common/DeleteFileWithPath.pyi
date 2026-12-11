# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_common/DeleteFileWithPath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_common/DeleteFileWithPath.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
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

# #ifndef PLATFORM_COMMON__DELETE_FILE_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON__DELETE_FILE_INCLUDED = True

from common.interface.Error import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI

void: "inline" = None
def DeleteFileWithPath(path):
    returnCode = remove(path)
    if returnCode != 0:
        attributes = [None] * 3  # was char[3]
        attributes[0] = "path"
        attributes[1] = path
        attributes[2] = 0
        Error("Fatal", "Failed to delete a file.", attributes)

# #endif
