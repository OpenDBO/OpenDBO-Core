# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/OffMeshConnections.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/OffMeshConnections.cpp` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.OffMeshConnections import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.Mesh2DPersistence import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)

# ** not currently used **
#cOffMeshConnections::cOffMeshConnections(iXMLInputStream& is, const cMeshIndex<tMesh>& index)
#{
#    const char* next;
#    is.openElement("endPoints");
#    next = is.peekNextElement();
#    while(next && strcmp(next, "endPoint") == 0)
#    {
#        const char *const* attributes = is.openNextElement();
#        const char* value = GetValueForAttribute(attributes, "position");
#        _endPoints.push_back(PositionFromString(index, value));
#        is.closeElement();
#        next = is.peekNextElement();
#    }
#    is.closeElement();
#    is.openElement("connections");
#    next = is.peekNextElement();
#    while(next && strcmp(next, "connection") == 0)
#    {
#        _connections.push_back(cOffMeshConnection());
#        const char *const* attributes = is.openNextElement();
#        _connections.back().fromEndPoint = ValueAsLong(attributes, "from");
#        _connections.back().toEndPoint = ValueAsLong(attributes, "to");
#        _connections.back().penalty = ValueAsLong(attributes, "penalty");
#        is.closeElement();
#        next = is.peekNextElement();
#    }
#    is.closeElement();
#
#  // _connectionsPerEndPoint is rebuilt
#    _connectionsPerEndPoint.resize(_endPoints.size());
#    tSigned32 i;
#    for(i = 0; i != SizeL(_connections); ++i)
#    {
#        _connectionsPerEndPoint[_connections[i].fromEndPoint].push_back(i);
#    }
#}

void
def save(self, os):
    os.openElement("endPoints")
    i: "tSigned32" = None
    for i in range(0, SizeL(_endPoints)):
        os.openElement("endPoint")
        asString = PositionToString(_endPoints[i])
        os.addAttribute("position", asString.c_str())
        os.closeElement("endPoint")
    os.closeElement("endPoints")
    os.openElement("connections")
    for i in range(0, SizeL(_connections)):
        os.openElement("connection")
        os.addAttribute("from", _connections[i].fromEndPoint)
        os.addAttribute("to", _connections[i].toEndPoint)
        os.addAttribute("penalty", _connections[i].penalty)
        os.closeElement("connection")
    os.closeElement("connections")

tSigned32
def addEndPoint(self, position):
    index = tSigned32(_endPoints.size())
    _endPoints.push_back(position)
    _connectionsPerEndPoint.push_back(list())
    return index

tSigned32
def addConnection(self, from, to, penalty):
    index = tSigned32(_connections.size())
    _connections.push_back(cOffMeshConnection())
    _connections.back().fromEndPoint = from
    _connections.back().toEndPoint = to
    _connections.back().penalty = penalty
    _connectionsPerEndPoint[from].push_back(index)
    return index

tSigned32
def lookupConnection(self, from, to):
    v = _connectionsPerEndPoint[from]
    i: "size_t" = None
    for i in range(0, v.size()):
        connection = _connections[v[i]]
        if connection.toEndPoint == to:
            return v[i]
    return -1
