# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iContentChunkInstance_Wrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iContentChunkInstance_Wrapper.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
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

# #ifndef QUERY_LOGGING_WRAPPER_ICONTENTCHUNKINSTANCE_WRAPPER_INCLUDED  (preprocessor? i barely know her)
QUERY_LOGGING_WRAPPER_ICONTENTCHUNKINSTANCE_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

class iContentChunkInstance_Wrapper(iContentChunkInstance, iAPIObjectWrapper):
    # public:  (we are all consenting adults here)

    tWrapped = iContentChunkInstance

    self._target: "iContentChunkInstance" = None

    def interfaceIndex(self) -> "tSigned32":
        return 11

    void
    def destroy(self): ...

    iContentChunk*
    def getContentChunk(self): ...

    const iFaceVertexMesh*
    def getGroundPointer(self): ...

    const iAnchorsAndPinnedShapes*
    def getAnchorsAndShapesPointer(self): ...

    void
    def addAnchorsAndShapes(self, mesh, idPrefix, numberOfTerrainLayers): ...

    void
    def getHorizontalRange(self, result): ...

    tSigned32
    def numberOfConnectingEdges(self): ...

    void
    def getConnectingEdgeGeometry(self, connectingEdgeIndex, startX, startY, startZ, endX, endY, endZ): ...

    bool
    def edgesCanConnect(self, connectingEdgeOnThis, targetInstance, connectingEdgeOnTarget): ...

    void
    def makeEdgeConnection(self, connectingEdgeOnThis, targetInstance, connectingEdgeOnTarget): ...

    def destroy_APIObjectWrapper(self) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

# #endif
