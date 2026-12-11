# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/Mesh2DPersistence.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/Mesh2DPersistence.cpp` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.Mesh2DPersistence import *  # noqa: F403 (it is fine)
from interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

void
def EdgeFromString(mesh, str, result):
    ptr: "char" = None
    edgeIndex = strtol(str,ptr,10)
    assertD(*ptr==0)
    result = mesh.edgeAt(edgeIndex)
void
def FaceFromString(mesh, str, result):
    ptr: "char" = None
    faceIndex = strtol(str,ptr,10)
    assertD(*ptr==0)
    result = mesh.faceAt(faceIndex)

void
def EntryInfoFromString(mesh, str, e, fromVertex):
    ptr: "char" = None
    edgeIndex = strtol(str, ptr, 10)
    assertD(edgeIndex >= 0)
    e = mesh.edgeAt(edgeIndex)
    assertD(*ptr == ':')
    str = ptr + 1
    if strcmp("EDGE", str) == 0:
        fromVertex = False
    else:
        assertD(not strcmp("FROM_VERTEX", str))
        fromVertex = True
def ExitInfoFromString(mesh, str, e, toVertex) -> None:
    ptr: "char" = None
    edgeIndex = strtol(str, ptr, 10)
    assertD(edgeIndex >= 0)
    e = mesh.edgeAt(edgeIndex)
    assertD(*ptr == ':')
    str = ptr + 1
    if strcmp("EDGE", str) == 0:
        toVertex = False
    else:
        assertD(not strcmp("TO_VERTEX", str))
        toVertex = True

str
def PositionToString(p):
    oss: "std.ostringstream" = None
    oss << p.f.index() << ':' << p.p.getX() << ',' << p.p.getY()
    return oss.str()

cInternalPosition
def PositionFromString(mesh, str):
    fIndex: "tSigned32" = None
    ptr: "char" = None
    fIndex = strtol(str, ptr, 10)
    assertD(*ptr == ':')
    str = ptr + 1
    tSigned32 x, y
    x = strtol(str, ptr, 10)
    assertD(*ptr==',')
    str = ptr + 1
    y = strtol(str, ptr, 10)
    assertD(*ptr == 0)
    return cInternalPosition(mesh.faceAt(fIndex), tPoint(x, y, WORLD_RANGE))
