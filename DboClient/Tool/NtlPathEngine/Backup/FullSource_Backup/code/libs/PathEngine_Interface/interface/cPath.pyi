# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cPath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cPath.h` (177 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from i_pathengine import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.PathSegmentInterpolator import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from common.Containers.ReplacementList import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)
from platform_common.Mutex import *  # noqa: F403 (it is fine)

cShape = object  # forward declaration (python: "what is a forward declaration")
cMesh = object  # forward declaration (python: "what is a forward declaration")
cCollisionContext = object  # forward declaration (python: "what is a forward declaration")
iCollisionInfo = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cPool  (duck typing has entered the chat)
cMutex = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")
iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")

class cPath(iPath):
    self._mutex: "cMutex" = None  # applied on external interface
    self._mesh: "cMesh" = None
    cList_NoSize<cPath*>.iterator _heldNode

    self._size: "tSigned32" = None
    self._startOffset: "tSigned32" = None
    self._internalPositions: "list" = None
    self._points: "list" = None
    self._connectionIndices: "list" = None

    # these are only kept valid when _size > 1
    self._length: "tSigned32" = None
    #    cPosition _originalStart;
    self._segmentInterpolator: "cPathSegmentInterpolator" = None
    self._distanceFromOriginalStart: "float" = None

    #    bool _toggleApproximationDirection;

    def init_common(self) -> None: ...

    # support for path pool

    self._poolIndex: "tSigned32" = None
    # friend class cPool<cPath>  (python has no friends)
    def setPoolIndex(self, value) -> None:
        _poolIndex = value
    def getPoolIndex(self) -> "tSigned32":
        return _poolIndex

    def getAdvanceInfo(self, distance, reachesNextPoint, exactlyOnLine, point1, point2) -> "float": ...
    def pop_front(self) -> None: ...
    def advancePoint0To(self, p, distanceAdvanced) -> None: ...

    void
    def finaliseAdvance(self, newPosition, distance, precisionX, precisionY): ...
    void
    def finaliseAdvance(self, newPosition, distance, precisionX, precisionY): ...

    # public:  (we are all consenting adults here)

    self._wrapper: "iAPIObjectWrapper" = None

    def __init__(self): ...
    def __del__(self): ...

    # initialisation (or reinitialisation)

    def attachToMesh(self, mesh, heldNode) -> None:
        assertD(_mesh == 0)
        _mesh = mesh
        assertD(_heldNode.isInvalid())
        _heldNode = heldNode

    def init(self, singlePoint) -> None: ...

    # the vector is swapped in by these initialisers
    def init(self, points, connectionIndices) -> None: ...

    def init(self, positionsBuffer, connectionIndicesBuffer, pathSize) -> None: ...
    def init_Reversed(self, positionsBuffer, connectionIndicesBuffer, pathSize) -> None: ...

    def load(self, is, rootAttributes) -> None: ...

    # iPath

    def destroy(self) -> None: ...
    def size(self) -> "tSigned32": ...
    def position(self, pointIndex) -> "cPosition": ...
    def connectionIndex(self, segmentIndex) -> "tSigned32": ...
    def getPositionArray(self) -> "cPosition": ...
    def getConnectionIndexArray(self) -> "tSigned32": ...
    def getLength(self) -> "tUnsigned32": ...
    def advanceAlong(self, shape, distance, context, precisionX, precisionY) -> "iCollisionInfo": ...
    def renderOnGround(self, originX, originY, callBack) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

    #=========

    self.operator = =(cPath& rhs)
    bool operator!=(cPath& rhs)
        return not ((*self) == rhs)

    #    void append(const cInternalPosition& p);
    #    void replaceEnd(tSigned32 replaceFromIndex, const std::vector<cInternalPosition>& pathToAppend, tUnsigned32 pathToAppendLength);
    #    void replaceEnd(tSigned32 replaceFromIndex, const std::list<std::pair<tFace, tPoint> >& pathToAppend);
    #    void replaceStart(tSigned32 replaceToIndex, const std::list<std::pair<tFace, tPoint> >& pathToPrepend);

    def internalPosition(self, pointindex) -> "cInternalPosition":
        return _internalPositions[_startOffset+pointindex]

    #    tSigned32 getIndexForEndUnwind(const tPoint& newEndPoint);
    #    tSigned32 getIndexForStartUnwind(const tPoint& newStartPoint);

    def curved(self, shape, context, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2, result) -> None: ...

    def getPrecisionXY(self, x, y) -> None: ...

    def convert(self, appendTo) -> None: ...

    def save(self, os) -> None: ...

    def majorVersion(self) -> "tSigned32": ...
    def minorVersion(self) -> "tSigned32": ...

def FromI(ptr) -> "cPath":
    return cPath(ptr)

def Destroy(ptr) -> None:
    ptr.destroy()
