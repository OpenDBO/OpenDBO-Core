# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/LoadBaseMesh.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/LoadBaseMesh.cpp` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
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
from LoadBaseMesh import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.LoadedFaceVertexMesh import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParseXML import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.DocumentHandler import *  # noqa: F403 (it is fine)
from platform_common.LoadSaveBinary import *  # noqa: F403 (it is fine)

iFaceVertexMesh*
def LoadBaseMesh(type):
    fileName = "..\\resource\\content3D\\"
    fileName.append(type)
    fileName.append(".tok")
    buffer: "list" = None
    LoadBinary(fileName.c_str(), buffer)
    if buffer.empty():
        Error("Fatal", "Failed to load buffer for a mesh object.")
        return 0
    loadedMesh = cLoadedFaceVertexMesh
    cNestedHandler meshHandler(*loadedMesh, "mesh")
    cDocumentHandler documentHandler(meshHandler, "content")
    parsedOK = ParseTokenisedXML(buffer[0], tUnsigned32(buffer.size()), documentHandler)
    if not parsedOK:
        Error("Fatal", "Failed to parse buffer for a mesh object.")
    if loadedMesh.faces() == 0:
        Error("NonFatal", "Loaded mesh object has no faces.")
    return loadedMesh
