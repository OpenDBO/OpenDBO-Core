# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/MeshesForSelectionSet.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/MeshesForSelectionSet.cpp` (157 lines of C++)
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
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)

from Max import *  # noqa: F403 (it is fine)

from MeshesForSelectionSet import *  # noqa: F403 (it is fine)
from MaxMeshWrapper import *  # noqa: F403 (it is fine)

# Return a pointer to a TriObject given an Object
# or return 0 if the Object cannot be converted to a TriObject
def GetTriObjectFromObject(object, mustBeDeleted) -> "TriObject":
    mustBeDeleted = False
    if object.CanConvertToType(Class_ID(TRIOBJ_CLASS_ID, 0)):
        tri = object.ConvertToType(0, Class_ID(TRIOBJ_CLASS_ID, 0))
        if object != tri:
            mustBeDeleted = True
        return tri
    return 0

void
def add_Recursive(self, ip, prefix, prefixLength, useMaterialIDs, setTerrainLayer, processConnections, scale, negateY, node):
    name = node.GetName()
    if strncmp(name, prefix, prefixLength) == 0:
        time = ip.GetTime()
        object = node.EvalWorldState(time).obj
        mustBeDeleted: "bool" = None
        triObject = GetTriObjectFromObject(object, mustBeDeleted)
        if not triObject:
            buffer = [None] * 2000  # was char[2000]
            sprintf(buffer,"Object '%s' cannot be converted to a tri object, skipped.", node.GetName())
            #... TODO sort out modality of message boxes
            MessageBox(0, buffer, "Ground Export - Error", MB_OK)
        else:
            _triObjects.push_back(triObject)
            _mustBeDeleted.push_back(mustBeDeleted)
            _names.push_back(name)
            mesh = _triObjects.back().GetMesh()
            _wrappers.push_back(cMaxMeshWrapper(mesh, node.GetObjectTM(time), useMaterialIDs, setTerrainLayer, processConnections, scale, negateY))
    i: "tSigned32" = None
    for i in range(0, node.NumberOfChildren()):
        add_Recursive(ip, prefix, prefixLength, useMaterialIDs, setTerrainLayer, processConnections, scale, negateY, node.GetChildNode(i))

def __init__(self, ip, prefix, useMaterialIDs, setTerrainLayer, processConnections, scale, negateY):
    if prefix:
        prefixLength = tSigned32(strlen(prefix))
        root = ip.GetRootNode()
        add_Recursive(ip, prefix, prefixLength, useMaterialIDs, setTerrainLayer, processConnections, scale, negateY, root)
    else:
        reportLooksLikeShape = True
        buffer = [None] * 2000  # was char[2000]

        numberSelected = ip.GetSelNodeCount()
        time = ip.GetTime()

        i: "tSigned32" = None
        for i in range(0, numberSelected):
            node = ip.GetSelNode(i)
            object = node.EvalWorldState(time).obj
            mustBeDeleted: "bool" = None
            triObject = GetTriObjectFromObject(object, mustBeDeleted)

            if not triObject:
                sprintf(buffer,"Object '%s' cannot be converted to a tri object, skipped.", node.GetName())

                #... TODO sort out modality of message boxes
                MessageBox(0, buffer, "Ground Export - Error", MB_OK)
                continue

            name = node.GetName()
            if strncmp(name, "shape_", 6) == 0 or strncmp(name, "baseObstacle_", 13) == 0 or strncmp(name, "obstacle_", 9) == 0:
                if reportLooksLikeShape:
                    sprintf(buffer, "Object '%s' has the prefix for an anchored shape," " but is included in the selection set," " and will be exported as ground." " (Reported once per exported.)" , name)
                    #... TODO sort out modality of message boxes
                    MessageBox(0, buffer, "Ground Export - Warning", MB_OK)
                    reportLooksLikeShape = False

            _triObjects.push_back(triObject)
            _mustBeDeleted.push_back(mustBeDeleted)
            _names.push_back(name)
            mesh = _triObjects.back().GetMesh()
            _wrappers.push_back(cMaxMeshWrapper(mesh, node.GetObjectTM(time), useMaterialIDs, setTerrainLayer, processConnections, scale, negateY))

def __del__(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_triObjects)):
        del _wrappers[i]
        if _mustBeDeleted[i]:
            _triObjects[i].DeleteMe()

bool
def wasConverted(self, index):
    return _mustBeDeleted[index]
