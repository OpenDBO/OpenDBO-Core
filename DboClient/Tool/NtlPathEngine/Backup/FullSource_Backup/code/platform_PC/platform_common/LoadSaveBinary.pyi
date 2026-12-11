# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/LoadSaveBinary.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/LoadSaveBinary.h` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef LOAD_SAVE_BINARY_INCLUDED  (preprocessor? i barely know her)
LOAD_SAVE_BINARY_INCLUDED = True

from common.interface.Error import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI

bool: "inline" = None
def FileExists(fileName):
    fp = fopen(fileName, "rb")
    if not fp:
        return False
    failed = fclose(fp)
    assertD(not failed)
    return True

void: "inline" = None
def LoadBinary(fileName, buffer):
    buffer.clear()
    fp = fopen(fileName, "rb")
    if not fp:
        attributes = [None] * 3  # was char[3]
        attributes[0] = "fileName"
        attributes[1] = fileName
        attributes[2] = 0
        Error("NonFatal", "LoadBinary: Failed to open file. Returning empty buffer.", attributes)
        return
        failed: "int" = None
        failed = fseek(fp, 0, SEEK_END)
        assertD(not failed)
        sizeL = ftell(fp)
        assertD(sizeL >= 0)  # -1 indicates error
        buffer.resize(sizeL)
        failed = fseek(fp, 0, SEEK_SET)
        assertD(not failed)
    if not buffer.empty():
        amountRead = fread(buffer.front(), 1, buffer.size(), fp)
        assertD(amountRead == buffer.size())
    failed = fclose(fp)
    assertD(not failed)

# caller must delete [] the returned buffer
inline char*
def LoadBinary_AllocatedBuffer(fileName, size):
    size = 0
    fp = fopen(fileName, "rb")
    if not fp:
        attributes = [None] * 3  # was char[3]
        attributes[0] = "fileName"
        attributes[1] = fileName
        attributes[2] = 0
        Error("NonFatal", "LoadBinary_AllocatedBuffer: Failed to open file. Returning 0.", attributes)
        return 0

    fseek(fp, 0, SEEK_END)
    size = ftell(fp)
    fseek(fp, 0, SEEK_SET)

    buffer = char[size + 1]
    fread(buffer, 1, size, fp)
    buffer[size] = 0
    fclose(fp)

    return buffer

bool: "inline" = None
def SaveBinary(fileName, buffer, bufferSize):
    fp = fopen(fileName, "wb")
    if not fp:
        attributes = [None] * 3  # was char[3]
        attributes[0] = "fileName"
        attributes[1] = fileName
        attributes[2] = 0
        Error("NonFatal", "SaveBinary: Failed to open file. Returning failure.", attributes)
        return False
    if bufferSize > 0:
        amountWritten = tSigned32(fwrite(buffer, 1, bufferSize, fp))
        if amountWritten != bufferSize:
            attributes = [None] * 3  # was char[3]
            attributes[0] = "fileName"
            attributes[1] = fileName
            attributes[2] = 0
            Error("NonFatal", "SaveBinary: Failed writing file.", attributes)
            fclose(fp)
            return False
    failure = fclose(fp)
    if failure:
        attributes = [None] * 3  # was char[3]
        attributes[0] = "fileName"
        attributes[1] = fileName
        attributes[2] = 0
        Error("NonFatal", "SaveBinary: Failed closing file.", attributes)
        return False
    return True

bool: "inline" = None
def SaveBinary(fileName, buffer):
    if buffer.empty():
        return SaveBinary(fileName, 0, tUnsigned32(buffer.size()))
    return SaveBinary(fileName, buffer.front(), tUnsigned32(buffer.size()))

# #endif
