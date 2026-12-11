# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/SaveSourceContent.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/SaveSourceContent.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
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
from interface.SaveSourceContent import *  # noqa: F403 (it is fine)
from interface.SaveFaceVertexMesh import *  # noqa: F403 (it is fine)
from SaveAnchorsAndPinnedShapes import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.Version import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)

void
def SaveSourceContent(meshes, anchorsAndShapes, xos):
    xos.openElement("content")
    xos.addAttribute("majorRelease", MajorRelease())
    xos.addAttribute("minorRelease", MinorRelease())
    xos.addAttribute("fileType", "2DContent")
    i: "tSigned32" = None
    for i in range(0, SizeL(meshes)):
        xos.openElement("mesh")
        SaveFaceVertexMesh(*meshes[i], xos)
        xos.closeElement("mesh")
    if anchorsAndShapes:
        SaveAnchorsAndPinnedShapes(*anchorsAndShapes, xos)
    xos.closeElement("content")

void
def SaveSourceContent(meshes, anchorsAndShapes, xos):
    xos.openElement("content")
    xos.addAttribute("majorRelease", MajorRelease())
    xos.addAttribute("minorRelease", MinorRelease())
    xos.addAttribute("fileType", "2DContent")
    i: "tSigned32" = None
    for i in range(0, SizeL(meshes)):
        xos.openElement("mesh")
        SaveFaceVertexMesh(*meshes[i], xos)
        xos.closeElement("mesh")
    for i in range(0, SizeL(anchorsAndShapes)):
        SaveAnchorsAndPinnedShapes(*anchorsAndShapes[i], xos)
    xos.closeElement("content")
