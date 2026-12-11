# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/WrapperManagement.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/WrapperManagement.cpp` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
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
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)

gPathEngineWrapper: "iPathEngine_Wrapper" = None

iPathEngine*
def WrapSingleton(base):
    assertR(base)
    gPathEngineWrapper._target = base
    return &gPathEngineWrapper
iPathEngine*
def ExtractWrappedSingleton():
    return gPathEngineWrapper._target

void
def ExtractWrappers(resultsBuffer, numberOverlapped):
    i: "tSigned32" = None
    for i in range(0, numberOverlapped):
        ExtractWrapper<iAgent_Wrapper>(resultsBuffer[i])
