# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iContentChunk_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/iContentChunk_Wrapper.cpp` (136 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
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

from iContentChunk_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
void
def destroy(self):
    queryCount = gLogger.methodEntry(10, 0, self)
    gLogger.methodEntry_Completed()
    _target.destroy()
    gLogger.methodExit(10, 0, queryCount, self)
    gLogger.methodExit_Completed()

bool
def preValidate(self, maximumScale, translationRange):
    queryCount = gLogger.methodEntry(10, 1, self)
    gLogger.log(maximumScale)
    gLogger.log(translationRange)
    gLogger.methodEntry_Completed()
    result = _target.preValidate(maximumScale, translationRange)
    gLogger.methodExit(10, 1, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def save(self, outputStream):
    queryCount = gLogger.methodEntry(10, 2, self)
    gLogger.methodEntry_Completed()
    _target.save(outputStream)
    gLogger.methodExit(10, 2, queryCount, self)
    gLogger.methodExit_Completed()

iContentChunkInstance*
def instantiate(self, rotation, scale, translationX, translationY, translationZ, sectionID):
    queryCount = gLogger.methodEntry(10, 3, self)
    gLogger.log(rotation)
    gLogger.log(scale)
    gLogger.log(translationX)
    gLogger.log(translationY)
    gLogger.log(translationZ)
    gLogger.log(sectionID)
    gLogger.methodEntry_Completed()
    result = _target.instantiate(rotation, scale, translationX, translationY, translationZ, sectionID)
    result = WrapNew<iContentChunkInstance_Wrapper>(result)
    gLogger.methodExit(10, 3, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

iContentChunkInstance*
def instantiate_FloatRotateAndScale(self, rotation, scale, translationX, translationY, translationZ, sectionID):
    queryCount = gLogger.methodEntry(10, 4, self)
    gLogger.log(rotation)
    gLogger.log(scale)
    gLogger.log(translationX)
    gLogger.log(translationY)
    gLogger.log(translationZ)
    gLogger.log(sectionID)
    gLogger.methodEntry_Completed()
    result = _target.instantiate_FloatRotateAndScale(rotation, scale, translationX, translationY, translationZ, sectionID)
    result = WrapNew<iContentChunkInstance_Wrapper>(result)
    gLogger.methodExit(10, 4, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def deleteAllInstances(self):
    queryCount = gLogger.methodEntry(10, 5, self)
    gLogger.methodEntry_Completed()
    _target.deleteAllInstances()
    gLogger.methodExit(10, 5, queryCount, self)
    gLogger.methodExit_Completed()

bool
def hasGroundComponent(self):
    queryCount = gLogger.methodEntry(10, 6, self)
    gLogger.methodEntry_Completed()
    result = _target.hasGroundComponent()
    gLogger.methodExit(10, 6, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def hasAnchorsAndShapesComponent(self):
    queryCount = gLogger.methodEntry(10, 7, self)
    gLogger.methodEntry_Completed()
    result = _target.hasAnchorsAndShapesComponent()
    gLogger.methodExit(10, 7, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def numberOfConnectingEdges(self):
    queryCount = gLogger.methodEntry(10, 8, self)
    gLogger.methodEntry_Completed()
    result = _target.numberOfConnectingEdges()
    gLogger.methodExit(10, 8, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result
def destroy_APIObjectWrapper(self) -> None:
    del self
