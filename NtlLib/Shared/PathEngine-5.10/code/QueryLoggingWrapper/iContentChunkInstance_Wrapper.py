# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/QueryLoggingWrapper/iContentChunkInstance_Wrapper.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/QueryLoggingWrapper/iContentChunkInstance_Wrapper.cpp` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from iContentChunkInstance_Wrapper import *  # noqa: F403 (it is fine)
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from AllWrappers import *  # noqa: F403 (it is fine)
void
def destroy(self):
    queryCount = gLogger.methodEntry(11, 0, self)
    gLogger.methodEntry_Completed()
    _target.destroy()
    gLogger.methodExit(11, 0, queryCount, self)
    gLogger.methodExit_Completed()

iContentChunk*
def getContentChunk(self):
    queryCount = gLogger.methodEntry(11, 1, self)
    gLogger.methodEntry_Completed()
    result = _target.getContentChunk()
    ExtractWrapper<iContentChunk_Wrapper>(result)
    gLogger.methodExit(11, 1, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

const iFaceVertexMesh*
def getGroundPointer(self):
    queryCount = gLogger.methodEntry(11, 2, self)
    gLogger.methodEntry_Completed()
    result = _target.getGroundPointer()
    gLogger.methodExit(11, 2, queryCount, self)
    gLogger.methodExit_Completed()
    return result

const iAnchorsAndPinnedShapes*
def getAnchorsAndShapesPointer(self):
    queryCount = gLogger.methodEntry(11, 3, self)
    gLogger.methodEntry_Completed()
    result = _target.getAnchorsAndShapesPointer()
    gLogger.methodExit(11, 3, queryCount, self)
    gLogger.methodExit_Completed()
    return result

void
def addAnchorsAndShapes(self, mesh, idPrefix, numberOfTerrainLayers):
    queryCount = gLogger.methodEntry(11, 4, self)
    gLogger.log(mesh)
    gLogger.log(idPrefix)
    gLogger.log(numberOfTerrainLayers)
    gLogger.methodEntry_Completed()
    _target.addAnchorsAndShapes(ExtractWrapped<iMesh_Wrapper>(mesh), idPrefix, numberOfTerrainLayers)
    gLogger.methodExit(11, 4, queryCount, self)
    gLogger.methodExit_Completed()

void
def getHorizontalRange(self, result):
    queryCount = gLogger.methodEntry(11, 5, self)
    gLogger.methodEntry_Completed()
    _target.getHorizontalRange(result)
    gLogger.methodExit(11, 5, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()

tSigned32
def numberOfConnectingEdges(self):
    queryCount = gLogger.methodEntry(11, 6, self)
    gLogger.methodEntry_Completed()
    result = _target.numberOfConnectingEdges()
    gLogger.methodExit(11, 6, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def getConnectingEdgeGeometry(self, connectingEdgeIndex, startX, startY, startZ, endX, endY, endZ):
    queryCount = gLogger.methodEntry(11, 7, self)
    gLogger.log(connectingEdgeIndex)
    gLogger.methodEntry_Completed()
    _target.getConnectingEdgeGeometry(connectingEdgeIndex, startX, startY, startZ, endX, endY, endZ)
    gLogger.methodExit(11, 7, queryCount, self)
    gLogger.log(startX)
    gLogger.log(startY)
    gLogger.log(startZ)
    gLogger.log(endX)
    gLogger.log(endY)
    gLogger.log(endZ)
    gLogger.methodExit_Completed()

bool
def edgesCanConnect(self, connectingEdgeOnThis, targetInstance, connectingEdgeOnTarget):
    queryCount = gLogger.methodEntry(11, 8, self)
    gLogger.log(connectingEdgeOnThis)
    gLogger.log(targetInstance)
    gLogger.log(connectingEdgeOnTarget)
    gLogger.methodEntry_Completed()
    result = _target.edgesCanConnect(connectingEdgeOnThis, ExtractWrapped<iContentChunkInstance_Wrapper>(targetInstance), connectingEdgeOnTarget)
    gLogger.methodExit(11, 8, queryCount, self)
    gLogger.log(result)
    gLogger.methodExit_Completed()
    return result

void
def makeEdgeConnection(self, connectingEdgeOnThis, targetInstance, connectingEdgeOnTarget):
    queryCount = gLogger.methodEntry(11, 9, self)
    gLogger.log(connectingEdgeOnThis)
    gLogger.log(targetInstance)
    gLogger.log(connectingEdgeOnTarget)
    gLogger.methodEntry_Completed()
    _target.makeEdgeConnection(connectingEdgeOnThis, ExtractWrapped<iContentChunkInstance_Wrapper>(targetInstance), connectingEdgeOnTarget)
    gLogger.methodExit(11, 9, queryCount, self)
    gLogger.methodExit_Completed()
def destroy_APIObjectWrapper(self) -> None:
    del self
