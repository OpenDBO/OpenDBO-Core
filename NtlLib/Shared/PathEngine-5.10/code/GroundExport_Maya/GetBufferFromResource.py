# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/GetBufferFromResource.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/GetBufferFromResource.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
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
