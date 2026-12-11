# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iTerrainCallBack_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iTerrainCallBack_Wrapper.cpp` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from iTerrainCallBack_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
float
def getHeightAt(self, x, y):
    queryCount = gLogger.methodEntry(8, 0, _target)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.methodEntry_Completed()
    result = _target.getHeightAt(x, y)
    gLogger.methodExit(8, 0, queryCount, _target)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

float
def getHeightAtWithPrecision(self, x, y, precisionX, precisionY):
    queryCount = gLogger.methodEntry(8, 1, _target)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.log(precisionX)
    gLogger.log(precisionY)
    gLogger.methodEntry_Completed()
    result = _target.getHeightAtWithPrecision(x, y, precisionX, precisionY)
    gLogger.methodExit(8, 1, queryCount, _target)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result
def destroy_APIObjectWrapper(self) -> None:
    del self
