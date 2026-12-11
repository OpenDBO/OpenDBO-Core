# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/ConnectionsMap.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/ConnectionsMap.cpp` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from ConnectionsMap import *  # noqa: F403 (it is fine)
from VerticalEdgeCollapses import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

tSigned32
def vertexIndex(self, mesh):
    return mesh.vertexIndex(_face, _indexInFace)

def __init__(self, mesh):
    _edgeIsConnected(mesh.faces() * 3, False)

void
def addFaceConnections(self, mesh, faceIndex):
    i: "tSigned32" = None
    for i in range(0, 3):
        cFaceVertexEdge e(faceIndex, i)

        assertD(not _edgeIsConnected[e.index()])
        _edgeIsConnected.setBit(e.index(), True)

        key = e.vp(mesh)
        if e.ownsVP(mesh):
            _map[key].first.push_back(e)
        else:
            _map[key].second.push_back(e)

void
def disconnectAll(self, vp):
    connections = _map[vp]
    i: "tSigned32" = None
    for i in range(0, SizeL(connections.first)):
        assertD(_edgeIsConnected[connections.first[i].index()])
        _edgeIsConnected.setBit(connections.first[i].index(), False)
    connections.first.clear()
    for i in range(0, SizeL(connections.second)):
        assertD(_edgeIsConnected[connections.second[i].index()])
        _edgeIsConnected.setBit(connections.second[i].index(), False)
    connections.second.clear()

void
def disconnectSingle(self, toDisconnect, mesh):
    assertD(_edgeIsConnected[toDisconnect.index()])
    _edgeIsConnected.setBit(toDisconnect.index(), False)
    i: "tSigned32" = None
    connections = _map[toDisconnect.vp(mesh)]
    if toDisconnect.ownsVP(mesh):
        for i in range(0, SizeL(connections.first)):
            if connections.first[i] == toDisconnect:
                connections.first[i] = connections.first.back()
                connections.first.pop_back()
                return
    else:
        for i in range(0, SizeL(connections.second)):
            if connections.second[i] == toDisconnect:
                connections.second[i] = connections.second.back()
                connections.second.pop_back()
                return
    invalid()

#const std::vector<cFaceVertexEdge>&
#cConnectionsMap::lookupReturnConnections(const cFaceVertexEdge& edge, const iFaceVertexMesh& mesh) const
#{
#    const tEdgeConnections& connections = lookupConnections(edge.vp(mesh));
#    tSigned32 i;
#    for(i = 0; i < connections.first.size(); ++i)
#    {
#        if(connections.first[i] == edge)
#        {
#            return connections.second;
#        }
#    }
#    for(i = 0; i < connections.second.size(); ++i)
#    {
#        if(connections.second[i] == edge)
#        {
#            return connections.first;
#        }
#    }
#  // the edge got disconnected from it's vertex pair
#    return _noConnectionsVector;
#}

bool
def connectionIsNonManifold(self, edge, mesh):
    if not _edgeIsConnected[edge.index()]:
        return False
    connections = lookupConnections(edge.vp(mesh))
    return connections.first.size() > 1 or connections.second.size() > 1

cFaceVertexEdge
def twin(self, edge, mesh):
    assertD(not connectionIsNonManifold(edge, mesh))
    if not _edgeIsConnected[edge.index()]:
        return cFaceVertexEdge()
    connections = _map[edge.vp(mesh)]
    if edge.ownsVP(mesh):
        if connections.second.empty():
            return cFaceVertexEdge()
        return connections.second.front()
    else:
        if connections.first.empty():
            return cFaceVertexEdge()
        return connections.first.front()
