# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/OffMeshConnections.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/OffMeshConnections.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef OFF_MESH_CONNECTIONS_INCLUDED  (preprocessor? i barely know her)
OFF_MESH_CONNECTIONS_INCLUDED = True

from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)

iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")

class cOffMeshConnection:
    # public:  (we are all consenting adults here)

    tSigned32 fromEndPoint, toEndPoint
    self.penalty: "tSigned32" = None

class cOffMeshConnections:
    self._endPoints: "list" = None
    self._connections: "list" = None
    list > _connectionsPerEndPoint

    # prevent copying and assignment
    def __init__(self, cOffMeshConnections): ...
    self.operator = (const cOffMeshConnections&)

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    #    cOffMeshConnections(iXMLInputStream& is, const cMeshIndex<tMesh>& index);

    def save(self, os) -> None: ...

    def clear(self) -> None:
        _endPoints.clear()
        _connections.clear()
        _connectionsPerEndPoint.clear()
    def empty(self) -> "bool":
        return _endPoints.empty()

    def addEndPoint(self, cInternalPosition) -> "tSigned32": ...
    def addConnection(self, from, to, penalty) -> "tSigned32": ...

    def lookupConnection(self, from, to) -> "tSigned32": ...

    def numberOfEndPoints(self) -> "tSigned32":
        return tSigned32(_endPoints.size())
    def numberOfConnections(self) -> "tSigned32":
        return tSigned32(_connections.size())
    def connectionsFromEndPoint(self, from) -> "tSigned32":
        return SizeL(_connectionsPerEndPoint[from])
    def connectionFromEndPoint(self, from, index, to, penalty) -> None:
        c = _connections[_connectionsPerEndPoint[from][index]]
        to = c.toEndPoint
        penalty = c.penalty

    def refEndPoint(self, index) -> "cInternalPosition":
        return _endPoints[index]

    def refEndPoints(self) -> "list":
        return _endPoints

    def refConnection(self, index) -> "cOffMeshConnection":
        return _connections[index]

# #endif
