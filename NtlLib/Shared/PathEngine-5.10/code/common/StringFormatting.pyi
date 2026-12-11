# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/StringFormatting.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/StringFormatting.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from common.CLib.string import *  # noqa: F403 (it is fine)

class nStringFormatting:  # namespace (namespaces are just classes if you squint)

    tSigned32: "inline" = None
    bufferSize_Long()
        return 12
    inline char*
    format_Long(tSigned32 value, char* buffer)
        if value == -2147483647 - 1:
            negativeMax = "-2147483648"
            i: "tSigned32" = None
            for i in range(0, 12):
                buffer[i] = negativeMax[i]
            return buffer
        magnitude = value
        if magnitude < 0:
            magnitude = -magnitude
        ptr = buffer + 11
        *ptr -= 1 = 0
        while magnitude >= 10:
            digit = char(magnitude % 10)
            *ptr -= 1 = '0' + digit
            magnitude /= 10
        *ptr = '0' + char(magnitude)
        if value < 0:
            ptr -= 1
            *ptr = '-'
        return ptr
