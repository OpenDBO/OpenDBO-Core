# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iPath_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iPath_Wrapper.cpp` (130 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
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

from iPath_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
void
def destroy(self):
    queryCount = gLogger.methodEntry(6, 0, self)
    gLogger.methodEntry_Completed()
    _target.destroy()
    gLogger.methodExit(6, 0, queryCount, self)
    gLogger.methodExit_Completed()

tSigned32
def size(self):
    queryCount = gLogger.methodEntry(6, 1, self)
    gLogger.methodEntry_Completed()
    result = _target.size()
    gLogger.methodExit(6, 1, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

cPosition
def position(self, pointIndex):
    queryCount = gLogger.methodEntry(6, 2, self)
    gLogger.log(pointIndex)
    gLogger.methodEntry_Completed()
    result = _target.position(pointIndex)
    gLogger.methodExit(6, 2, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def connectionIndex(self, segmentIndex):
    queryCount = gLogger.methodEntry(6, 3, self)
    gLogger.log(segmentIndex)
    gLogger.methodEntry_Completed()
    result = _target.connectionIndex(segmentIndex)
    gLogger.methodExit(6, 3, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

const cPosition*
def getPositionArray(self):
    queryCount = gLogger.methodEntry(6, 4, self)
    gLogger.methodEntry_Completed()
    result = _target.getPositionArray()
    gLogger.methodExit(6, 4, queryCount, self)
    gLogger.methodExit_Completed()
    return result

const tSigned32*
def getConnectionIndexArray(self):
    queryCount = gLogger.methodEntry(6, 5, self)
    gLogger.methodEntry_Completed()
    result = _target.getConnectionIndexArray()
    gLogger.methodExit(6, 5, queryCount, self)
    gLogger.methodExit_Completed()
    return result

tUnsigned32
def getLength(self):
    queryCount = gLogger.methodEntry(6, 6, self)
    gLogger.methodEntry_Completed()
    result = _target.getLength()
    gLogger.methodExit(6, 6, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iCollisionInfo*
def advanceAlong(self, shape, distance, context, precisionX, precisionY):
    queryCount = gLogger.methodEntry(6, 7, self)
    gLogger.log(shape)
    gLogger.log(distance)
    gLogger.log(context)
    gLogger.methodEntry_Completed()
    result = _target.advanceAlong(ExtractWrapped<iShape_Wrapper>(shape), distance, ExtractWrapped<iCollisionContext_Wrapper>(context), precisionX, precisionY)
    result = WrapNew<iCollisionInfo_Wrapper>(result)
    gLogger.methodExit(6, 7, queryCount, self)
    gLogger.log(precisionX)
    gLogger.log(precisionY)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def renderOnGround(self, originX, originY, callBack):
    queryCount = gLogger.methodEntry(6, 8, self)
    gLogger.log(originX)
    gLogger.log(originY)
    gLogger.methodEntry_Completed()
    _target.renderOnGround(originX, originY, callBack)
    gLogger.methodExit(6, 8, queryCount, self)
    gLogger.methodExit_Completed()
def destroy_APIObjectWrapper(self) -> None:
    del self
