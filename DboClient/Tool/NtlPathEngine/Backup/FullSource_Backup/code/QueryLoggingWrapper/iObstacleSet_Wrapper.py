# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iObstacleSet_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iObstacleSet_Wrapper.cpp` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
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

from iObstacleSet_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
void
def destroy(self):
    queryCount = gLogger.methodEntry(5, 0, self)
    gLogger.methodEntry_Completed()
    _target.destroy()
    gLogger.methodExit(5, 0, queryCount, self)
    gLogger.methodExit_Completed()

void
def addAgent(self, agent):
    queryCount = gLogger.methodEntry(5, 1, self)
    gLogger.log(agent)
    gLogger.methodEntry_Completed()
    _target.addAgent(ExtractWrapped<iAgent_Wrapper>(agent))
    gLogger.methodExit(5, 1, queryCount, self)
    gLogger.methodExit_Completed()

void
def removeAgent(self, agent):
    queryCount = gLogger.methodEntry(5, 2, self)
    gLogger.log(agent)
    gLogger.methodEntry_Completed()
    _target.removeAgent(ExtractWrapped<iAgent_Wrapper>(agent))
    gLogger.methodExit(5, 2, queryCount, self)
    gLogger.methodExit_Completed()

tSigned32
def getNumberOfAgents(self):
    queryCount = gLogger.methodEntry(5, 3, self)
    gLogger.methodEntry_Completed()
    result = _target.getNumberOfAgents()
    gLogger.methodExit(5, 3, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iAgent*
def getAgent(self, index):
    queryCount = gLogger.methodEntry(5, 4, self)
    gLogger.log(index)
    gLogger.methodEntry_Completed()
    result = _target.getAgent(index)
    ExtractWrapper<iAgent_Wrapper>(result)
    gLogger.methodExit(5, 4, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def includes(self, agent):
    queryCount = gLogger.methodEntry(5, 5, self)
    gLogger.log(agent)
    gLogger.methodEntry_Completed()
    result = _target.includes(ExtractWrapped<iAgent_Wrapper>(agent))
    gLogger.methodExit(5, 5, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def size(self):
    queryCount = gLogger.methodEntry(5, 6, self)
    gLogger.methodEntry_Completed()
    result = _target.size()
    gLogger.methodExit(5, 6, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def empty(self):
    queryCount = gLogger.methodEntry(5, 7, self)
    gLogger.methodEntry_Completed()
    result = _target.empty()
    gLogger.methodExit(5, 7, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def updateCollisionPreprocessFor(self, shape):
    queryCount = gLogger.methodEntry(5, 8, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    _target.updateCollisionPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape))
    gLogger.methodExit(5, 8, queryCount, self)
    gLogger.methodExit_Completed()

void
def updatePathfindingPreprocessFor(self, shape):
    queryCount = gLogger.methodEntry(5, 9, self)
    gLogger.log(shape)
    gLogger.methodEntry_Completed()
    _target.updatePathfindingPreprocessFor(ExtractWrapped<iShape_Wrapper>(shape))
    gLogger.methodExit(5, 9, queryCount, self)
    gLogger.methodExit_Completed()
def destroy_APIObjectWrapper(self) -> None:
    del self
