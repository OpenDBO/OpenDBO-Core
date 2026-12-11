# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/SplitArgs.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/SplitArgs.cpp` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from SplitArgs import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI

bool: "static" = None
def IsWhiteSpace(c):
    return c == ' ' or c == '\t'

void
def SplitArgs(str, argV, argC):
    ptr: "char" = None
    argLen: "tSigned32" = None
    i: "int" = None

    ptr = str
    while IsWhiteSpace(*ptr):
        ptr += 1
    str = ptr

    argC = 0
    while *ptr:
        argC += 1
        while *ptr and not IsWhiteSpace(*ptr):
            ptr += 1
        while IsWhiteSpace(*ptr):
            ptr += 1

    if not argC:
        return

    argV = char*[argC]

    ptr = str
    for i in range(0, argC):
        argLen = 1
        while ptr[argLen] and not IsWhiteSpace(ptr[argLen]):
            argLen += 1
        argV[i] = char [argLen + 1]
        strncpy(argV[i], ptr, argLen)
        argV[i][argLen] = 0
        ptr += argLen
        while IsWhiteSpace(*ptr):
            ptr += 1
void
def DeleteArgs(argV, argC):
    i: "int" = None
    if argC == 0:
        return
    for i in range(0, argC):
        del argV[i]
    del argV
