# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/MeshPair/SaveMappingTo2D.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/MeshPair/SaveMappingTo2D.cpp` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from interface.SaveMappingTo2D import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ElementIndexing import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

void
def SaveMappingTo2D(verticesIn3D, mesh, os):
    i: "tSigned32" = None
    os.openElement("mappingTo2D")

    list targetIndex(mesh.vertices())
        numberOfAdditionalVertices = 0
        for i in range(0, mesh.vertices()):
            elementIndex = mesh.vertAt(i).getElementOn3DIndex()
            type: "bMeshElement.eType" = None
            subIndex: "tSigned32" = None
            TypeAndSubIndexForElementIndex(elementIndex, type, subIndex)
            if type == bMeshElement.VERTEX:
                targetIndex[i] = subIndex
            else:
                if numberOfAdditionalVertices == 0:
                    os.openElement("verts")
                os.openElement("vert")
                os.addAttribute("targetElement", elementIndex)
                os.addAttribute("x", mesh.vertAt(i).getPoint().getX())
                os.addAttribute("y", mesh.vertAt(i).getPoint().getY())
                os.closeElement("vert")
                targetIndex[i] = verticesIn3D + numberOfAdditionalVertices
                numberOfAdditionalVertices += 1
        if numberOfAdditionalVertices:
            os.closeElement("verts")

    i = 0
    while 1:
        f = mesh.faceAt(i)
        if f.isExternal():
            break
        os.openElement("poly")
        e = tMesh.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            os.openElement("edge")
            oss: "std.ostringstream" = None
            os.addAttribute("startVert", targetIndex[e.vertex().index()])
            connection = e.twin().face().index()
            if connection < i:
                os.addAttribute("connection", connection)
            os.closeElement("edge")
        while e.toNextInFace():
            os.closeElement("poly")

        i += 1
    os.closeElement("mappingTo2D")
