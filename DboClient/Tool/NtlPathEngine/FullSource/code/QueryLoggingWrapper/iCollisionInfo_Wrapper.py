# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iCollisionInfo_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iCollisionInfo_Wrapper.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from iCollisionInfo_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
void
def destroy(self):
    queryCount = gLogger.methodEntry(7, 0, self)
    gLogger.methodEntry_Completed()
    _target.destroy()
    gLogger.methodExit(7, 0, queryCount, self)
    gLogger.methodExit_Completed()

void
def getCollidingLine(self, coords):
    queryCount = gLogger.methodEntry(7, 1, self)
    gLogger.methodEntry_Completed()
    _target.getCollidingLine(coords)
    gLogger.methodExit(7, 1, queryCount, self)
    gLogger.logCollidingLine(coords)
    gLogger.methodExit_Completed()

iAgent*
def getCollidingAgent(self):
    queryCount = gLogger.methodEntry(7, 2, self)
    gLogger.methodEntry_Completed()
    result = _target.getCollidingAgent()
    ExtractWrapper<iAgent_Wrapper>(result)
    gLogger.methodExit(7, 2, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result
def destroy_APIObjectWrapper(self) -> None:
    del self
