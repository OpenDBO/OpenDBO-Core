# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/LoadFaceVertexMeshSet.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/LoadFaceVertexMeshSet.cpp` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from interface.LoadFaceVertexMeshSet import *  # noqa: F403 (it is fine)
from interface.LoadedFaceVertexMesh import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.XMLInputStreamToHandler import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)

def __del__(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_result)):
        del _result[i]

iXMLHandler*
def element(self, el, attr):
    if strcmp(el, "mesh") == 0:
        m = cLoadedFaceVertexMesh
        _result.push_back(m)
        return m
    return 0

void: "static" = None
def LoadFaceVertexMeshSet(is, appendTo):
    nextElement = is.peekNextElement()
    while nextElement:
        if strcmp(nextElement, "mesh") == 0:
            const char *const* attributes = is.openNextElement()
            mesh = cLoadedFaceVertexMesh()
            ok = XMLInputStreamToHandler(is, attributes, *mesh)
            assertD(ok)
            is.closeElement()
            appendTo.push_back(mesh)
        else:
            is.skipNextElement()
        nextElement = is.peekNextElement()

void
def LoadMeshesFromContentSnapshot(is, appendTo):
    const char *const* attributes = is.openElement("content")
    LoadFaceVertexMeshSet(is, appendTo)
    is.closeElement()
