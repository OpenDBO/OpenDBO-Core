# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/ToAndFromByteBuffer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/ToAndFromByteBuffer.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PLATFORM_COMMON_TOANDFROMBYTEBUFFER_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON_TOANDFROMBYTEBUFFER_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)

void: "inline" = None
def SignedToByteBuffer(value, tokenSize, bufferPtr):
    match tokenSize:
        case _:
            invalid()
        case 1:
            asChar = char(value)
            assertD(value == asChar)
            *bufferPtr = asChar
            break
        case 2:
            asShort = short(value)
            assertD(value == asShort)
            *bufferPtr = asShort
            break
        case 4:
            *bufferPtr = value
            break
void: "inline" = None
def UnsignedToByteBuffer(value, tokenSize, bufferPtr):
    match tokenSize:
        case _:
            invalid()
        case 1:
            asChar = char(value)
            assertD(value == asChar)
            *bufferPtr = asChar
            break
        case 2:
            asShort = short(value)
            assertD(value == asShort)
            *bufferPtr = asShort
            break
        case 4:
            *bufferPtr = value
            break

tSigned32: "inline" = None
def SignedFromByteBuffer(bufferPtr, tokenSize):
    match tokenSize:
        case _:
            invalid()
        case 1:
            return *(const signed char*)bufferPtr
        case 2:
            return *bufferPtr
        case 4:
            return *bufferPtr
tUnsigned32: "inline" = None
def UnsignedFromByteBuffer(bufferPtr, tokenSize):
    match tokenSize:
        case _:
            invalid()
        case 1:
            return *(const unsigned char*)bufferPtr
        case 2:
            return *(const unsigned short*)bufferPtr
        case 4:
            return *bufferPtr

void: "inline" = None
def FloatToByteBuffer(value, bufferPtr):
    UnsignedToByteBuffer(*(tUnsigned32(value)), 4, bufferPtr)
float: "inline" = None
def FloatFromByteBuffer(bufferPtr):
    ul = UnsignedFromByteBuffer(bufferPtr, 4)
    return *(float(ul))
FLOAT_BYTE_SIZE = 4

# #endif
