# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iMeshFederation_Wrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iMeshFederation_Wrapper.cpp` (185 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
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

from iMeshFederation_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
void
def destroy(self):
    queryCount = gLogger.methodEntry(12, 0, self)
    gLogger.methodEntry_Completed()
    _target.destroy()
    gLogger.methodExit(12, 0, queryCount, self)
    gLogger.methodExit_Completed()

void
def save(self, format, outputStream):
    queryCount = gLogger.methodEntry(12, 1, self)
    gLogger.log(format)
    gLogger.methodEntry_Completed()
    _target.save(format, outputStream)
    gLogger.methodExit(12, 1, queryCount, self)
    gLogger.methodExit_Completed()

tSigned32
def size(self):
    queryCount = gLogger.methodEntry(12, 2, self)
    gLogger.methodEntry_Completed()
    result = _target.size()
    gLogger.methodExit(12, 2, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

bool
def coordinatesAreInsideRange(self, x, y):
    queryCount = gLogger.methodEntry(12, 3, self)
    gLogger.log(x)
    gLogger.log(y)
    gLogger.methodEntry_Completed()
    result = _target.coordinatesAreInsideRange(x, y)
    gLogger.methodExit(12, 3, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

tSigned32
def tileForQuery(self, queryStartX, queryStartY):
    queryCount = gLogger.methodEntry(12, 4, self)
    gLogger.log(queryStartX)
    gLogger.log(queryStartY)
    gLogger.methodEntry_Completed()
    result = _target.tileForQuery(queryStartX, queryStartY)
    gLogger.methodExit(12, 4, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def getTileCentre(self, tileIndex, centreX, centreY):
    queryCount = gLogger.methodEntry(12, 5, self)
    gLogger.log(tileIndex)
    gLogger.methodEntry_Completed()
    _target.getTileCentre(tileIndex, centreX, centreY)
    gLogger.methodExit(12, 5, queryCount, self)
    gLogger.log(centreX)
    gLogger.log(centreY)
    gLogger.methodExit_Completed()

void
def getHandledRegion_World(self, tileIndex, result):
    queryCount = gLogger.methodEntry(12, 6, self)
    gLogger.log(tileIndex)
    gLogger.methodEntry_Completed()
    _target.getHandledRegion_World(tileIndex, result)
    gLogger.methodExit(12, 6, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()

void
def getRepresentedRegion_World(self, tileIndex, result):
    queryCount = gLogger.methodEntry(12, 7, self)
    gLogger.log(tileIndex)
    gLogger.methodEntry_Completed()
    _target.getRepresentedRegion_World(tileIndex, result)
    gLogger.methodExit(12, 7, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()

void
def getHandledRegion_Local(self, tileIndex, result):
    queryCount = gLogger.methodEntry(12, 8, self)
    gLogger.log(tileIndex)
    gLogger.methodEntry_Completed()
    _target.getHandledRegion_Local(tileIndex, result)
    gLogger.methodExit(12, 8, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()

void
def getRepresentedRegion_Local(self, tileIndex, result):
    queryCount = gLogger.methodEntry(12, 9, self)
    gLogger.log(tileIndex)
    gLogger.methodEntry_Completed()
    _target.getRepresentedRegion_Local(tileIndex, result)
    gLogger.methodExit(12, 9, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()

cPosition
def translatePosition(self, fromTileIndex, fromMesh, toTileIndex, toMesh, fromPosition):
    queryCount = gLogger.methodEntry(12, 10, self)
    gLogger.log(fromTileIndex)
    gLogger.log(fromMesh)
    gLogger.log(toTileIndex)
    gLogger.log(toMesh)
    gLogger.log(fromPosition)
    gLogger.methodEntry_Completed()
    result = _target.translatePosition(fromTileIndex, ExtractWrapped<const iMesh_Wrapper>(fromMesh), toTileIndex, ExtractWrapped<const iMesh_Wrapper>(toMesh), fromPosition)
    gLogger.methodExit(12, 10, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def getRepresentedRegionsOverlapped(self, queryRegion, resultsBuffer, numberOverlapped):
    queryCount = gLogger.methodEntry(12, 11, self)
    gLogger.log(queryRegion)
    gLogger.methodEntry_Completed()
    _target.getRepresentedRegionsOverlapped(queryRegion, resultsBuffer, numberOverlapped)
    gLogger.methodExit(12, 11, queryCount, self)
    gLogger.logLongVector(resultsBuffer, numberOverlapped)
    gLogger.methodExit_Completed()

iMesh*
def buildTileMeshFromContent(self, tileIndex, instancePointers, numberOfInstances, options, os):
    queryCount = gLogger.methodEntry(12, 12, self)
    gLogger.log(tileIndex)
    gLogger.logContentChunkInstanceVector(instancePointers, numberOfInstances)
    gLogger.log(options)
    gLogger.methodEntry_Completed()
    result = _target.buildTileMeshFromContent(tileIndex, instancePointers, numberOfInstances, options, os)
    result = WrapNew<iMesh_Wrapper>(result)
    gLogger.methodExit(12, 12, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result
def destroy_APIObjectWrapper(self) -> None:
    del self
