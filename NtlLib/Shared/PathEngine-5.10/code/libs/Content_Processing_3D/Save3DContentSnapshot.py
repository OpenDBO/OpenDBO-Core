# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/Save3DContentSnapshot.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/Save3DContentSnapshot.cpp` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.Save3DContentSnapshot import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.SaveFaceVertexMesh import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.Version import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.StandardXMLOutputStream import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.TokenisedXMLOutputStream import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

void: "static" = None
def SaveSolidObjects(solidObjects, xos):
    i: "tSigned32" = None
    for i in range(0, solidObjects.numberOfConvexSolids()):
        xos.openElement("convexSolid")
        j: "tSigned32" = None
        for j in range(0, solidObjects.convexSolid_Points(i)):
            tSigned32 x, y, z
            solidObjects.convexSolid_Point(i, j, x, y, z)
            xos.openElement("point")
            xos.addAttribute("x", x)
            xos.addAttribute("y", y)
            xos.addAttribute("z", z)
            xos.closeElement("point")
        xos.closeElement("convexSolid")

void: "static" = None
def DoSave(meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, xos):
    xos.openElement("content")
    xos.addAttribute("majorRelease", MajorRelease())
    xos.addAttribute("minorRelease", MinorRelease())
    xos.addAttribute("fileType", "3DContent")
    xos.addAttribute("extrudeHeight", extrudeHeight)
    xos.addAttribute("maxStepHeight", maxStepHeight)
    xos.addAttribute("maxSlope", maxSlope)
    xos.openElement("options")
    xos.addAttributes(options)
    xos.closeElement("options")
    i: "tSigned32" = None
    for i in range(0, numberOfMeshObjects):
        xos.openElement("mesh")
        SaveFaceVertexMesh(*meshObjectPointers[i], xos)
        xos.closeElement("mesh")
    if solidObjects:
        xos.openElement("solidObjects")
        SaveSolidObjects(*solidObjects, xos)
        xos.closeElement("solidObjects")
    xos.closeElement("content")

void
def Save3DContentSnapshot(meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, format, os):
    if strcmp(format, "xml") == 0:
        cStandardXMLOutputStream xos(*os)
        DoSave(meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, xos)
    else:
        INTERFACE_ASSERT(strcmp(format, "tok") == 0)
        enumerator: "cElementAndAttributeEnumerator" = None
        DoSave(meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, enumerator)
        enumerator.writeTo(*os)
        cTokenisedXMLOutputStream xos(enumerator, *os)
        DoSave(meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, xos)
