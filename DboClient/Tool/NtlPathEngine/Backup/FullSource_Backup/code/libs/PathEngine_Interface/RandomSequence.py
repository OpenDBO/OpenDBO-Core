# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/RandomSequence.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/RandomSequence.cpp` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from RandomSequence import *  # noqa: F403 (it is fine)

def __init__(self):
    _seed = 0

tSigned32
def getSeed(self):
    return _seed
void
def setSeed(self, value):
    _seed = value
tSigned32
def random15(self):
    _seed = _seed * tSigned32(214013) + tSigned32(2531011)  #... platform dependant?
    return (_seed >> 16) & 0x7fff
tSigned32
def random31(self):
    result = random15()
    result <<= 15
    result ^= random15()
    result <<= 1
    result ^= random15()
    return result
