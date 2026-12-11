# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport_Maya/GetBufferFromResource.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport_Maya/GetBufferFromResource.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from GetBufferFromResource import *  # noqa: F403 (it is fine)

bool
def GetBufferFromResource(module, type, id, result):
    handle = FindResource(module, MAKEINTRESOURCE(id), type)
    if handle == None:
        return False

    length = SizeofResource(module, handle)
    result.resize(length)

    global = LoadResource(module, handle)
    ptr = LockResource(global)

    memcpy(result.front(), ptr, length)
    return True
