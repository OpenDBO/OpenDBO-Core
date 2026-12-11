# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/SaveFaceVertexMesh.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/SaveFaceVertexMesh.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.SaveFaceVertexMesh import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.GeometryPersistence import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from platform_common.FloatPersistence import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

void
def SaveFaceVertexMesh(mesh, xos):
    i: "tSigned32" = None
    for i in range(0, mesh.vertices()):
        xos.openElement("vertex")
        xos.addAttribute("x", mesh.vertexX(i))
        xos.addAttribute("y", mesh.vertexY(i))
        persistent = FloatToPersistent(mesh.vertexZ(i))
        xos.addAttribute("z", persistent.c_str())
        xos.closeElement("vertex")
    assertC(PE_FaceAttribute_Top == 6)
    for i in range(0, mesh.faces()):
        xos.openElement("face")
        xos.addAttribute("v1", mesh.vertexIndex(i, 0))
        xos.addAttribute("v2", mesh.vertexIndex(i, 1))
        xos.addAttribute("v3", mesh.vertexIndex(i, 2))
        if mesh.faceAttribute(i, PE_FaceAttribute_SurfaceType) != 0:
            xos.addAttribute("a_surfaceType", mesh.faceAttribute(i, PE_FaceAttribute_SurfaceType))
        if mesh.faceAttribute(i, PE_FaceAttribute_SectionID) != -1:
            xos.addAttribute("a_sectionID", mesh.faceAttribute(i, PE_FaceAttribute_SectionID))
        if mesh.faceAttribute(i, PE_FaceAttribute_UserData) != 0:
            xos.addAttribute("a_userData", mesh.faceAttribute(i, PE_FaceAttribute_UserData))
        if mesh.faceAttribute(i, PE_FaceAttribute_MarksPortal) != 0:
            xos.addAttribute("a_marksPortal", mesh.faceAttribute(i, PE_FaceAttribute_MarksPortal))
        if mesh.faceAttribute(i, PE_FaceAttribute_MarksTerrainPortal) != 0:
            xos.addAttribute("a_marksTerrainPortal", mesh.faceAttribute(i, PE_FaceAttribute_MarksTerrainPortal))
        if mesh.faceAttribute(i, PE_FaceAttribute_MarksExternalShape) != 0:
            xos.addAttribute("a_marksExternalShape", mesh.faceAttribute(i, PE_FaceAttribute_MarksExternalShape))
        if mesh.faceAttribute(i, PE_FaceAttribute_MarksConnectingEdge) != 0:
            xos.addAttribute("a_marksConnectingEdge", mesh.faceAttribute(i, PE_FaceAttribute_MarksConnectingEdge))
        xos.closeElement("face")
