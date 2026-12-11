# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/MeshLOSPreprocess.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/MeshLOSPreprocess.cpp` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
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
from MeshLOSPreprocess import *  # noqa: F403 (it is fine)
from LineCollidesWithTriangle import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)

void
def GenerateMeshLOSPreprocess(mesh, result):
    result.clear()
    f = mesh.beginFace()
    while f.valid() and not f.isExternal():
        e = tMesh_3D.beginEdge(f)
        v1 = GetVertexPoint3F(e)
        v2 = GetVertexPoint3F(e.next())
        v3 = GetVertexPoint3F(e.next().next())
        result.push_back(nLineCollidesWithTriangle.cTriPreprocess(v1, v2, v3))
        f += 1
    while f.valid():
        assertD(f.isExternal())
        f += 1

bool
def LineCollidesWithMesh(line, meshPreprocess, faceIndex):
    i: "size_t" = None
    for i in range(0, meshPreprocess.size()):
        if nLineCollidesWithTriangle.lineCollidesWithTriangle(meshPreprocess[i], line):
            faceIndex = tSigned32(i)
            return True
    return False

bool
def RayCollidesWithMesh(line, meshPreprocess, faceIndex, fractionAlong):
    i: "size_t" = None
    faceIndex = -1
    for i in range(0, meshPreprocess.size()):
        candidateFraction: "float" = None
        if nLineCollidesWithTriangle.rayCollidesWithTriangle(meshPreprocess[i], line, candidateFraction):
            if faceIndex == -1 or candidateFraction < fractionAlong:
                faceIndex = tSigned32(i)
                fractionAlong = candidateFraction
    return faceIndex != -1
void
def GetFacesObstructingLine(line, meshPreprocess, appendTo):
    i: "size_t" = None
    for i in range(0, meshPreprocess.size()):
        if nLineCollidesWithTriangle.lineCollidesWithTriangle(meshPreprocess[i], line):
            appendTo.push_back(tSigned32(i))
