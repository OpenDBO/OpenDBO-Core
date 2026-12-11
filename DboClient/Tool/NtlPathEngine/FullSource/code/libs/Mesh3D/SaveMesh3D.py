# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/SaveMesh3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/SaveMesh3D.cpp` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.SaveMesh3D import *  # noqa: F403 (it is fine)
from interface.tMesh_3D import *  # noqa: F403 (it is fine)
from platform_common.FloatPersistence import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)

void
def SaveMesh3D(mesh, os):
    assertD(not mesh.hasDeadEntries())
    i: "tSigned32" = None
    os.openElement("verts")
    for i in range(0, mesh.vertices()):
        v = mesh.vertAt(i)
        os.openElement("vert")
        os.addAttribute("x", v.getX())
        os.addAttribute("y", v.getY())
        e = tMesh_3D.firstEdge(v)
        if e.getZ() != 0.:
            persistent = FloatToPersistent(e.getZ())
            os.addAttribute("z", persistent.c_str())
        os.closeElement("vert")
    os.closeElement("verts")
    os.openElement("tris")
    for i in range(0, mesh.faces()):
        f = mesh.faceAt(i)
        if f.isExternal():
            break
        os.openElement("tri")
        e = tMesh_3D.beginEdge(f)

        vertexFirstEdge: "tEdge_3D" = None

        os.addAttribute("edge0StartVert", e.vertex().index())
        vertexFirstEdge = tMesh_3D.firstEdge(e.vertex())
        if e.getZ() != vertexFirstEdge.getZ():
            persistent = FloatToPersistent(e.getZ())
            os.addAttribute("edge0StartZ", persistent.c_str())
        if not e.twin().face().isExternal() and e.twin().face().index() < i:
            os.addAttribute("edge0Connection", e.twin().face().index())

        e += 1

        os.addAttribute("edge1StartVert", e.vertex().index())
        vertexFirstEdge = tMesh_3D.firstEdge(e.vertex())
        if e.getZ() != vertexFirstEdge.getZ():
            persistent = FloatToPersistent(e.getZ())
            os.addAttribute("edge1StartZ", persistent.c_str())
        if not e.twin().face().isExternal() and e.twin().face().index() < i:
            os.addAttribute("edge1Connection", e.twin().face().index())

        e += 1

        os.addAttribute("edge2StartVert", e.vertex().index())
        vertexFirstEdge = tMesh_3D.firstEdge(e.vertex())
        if e.getZ() != vertexFirstEdge.getZ():
            persistent = FloatToPersistent(e.getZ())
            os.addAttribute("edge2StartZ", persistent.c_str())
        if not e.twin().face().isExternal() and e.twin().face().index() < i:
            os.addAttribute("edge2Connection", e.twin().face().index())

        os.closeElement("tri")
    os.closeElement("tris")
