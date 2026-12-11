# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/MeshLOSPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/MeshLOSPreprocess.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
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

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class nLineCollidesWithTriangle:  # namespace (namespaces are just classes if you squint)
    cTriPreprocess = object  # forward declaration (python: "what is a forward declaration")
    cLinePreprocess = object  # forward declaration (python: "what is a forward declaration")

def GenerateMeshLOSPreprocess(mesh, result) -> None: ...
def LineCollidesWithMesh(line, meshPreprocess, faceIndex) -> "bool": ...
def RayCollidesWithMesh(line, meshPreprocess, faceIndex, fractionAlong) -> "bool": ...
def GetFacesObstructingLine(line, meshPreprocess, appendTo) -> None: ...
