# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/MeshCheckSum.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/MeshCheckSum.cpp` (36 lines of C++)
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
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.MeshCheckSum import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from common.interface.iOutputStream_Operators import *  # noqa: F403 (it is fine)

void
def GenerateMeshCheckSum(mesh_const, os):
    mesh = tMesh&(mesh_const)  #... support const meshes
    e = mesh.beginEdge()
    os << mesh.faces()
    os << mesh.edges()
    os << mesh.vertices()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        os << e.index()
        if e.twin().valid():
            os << e.twin().index()
        os << GetVertexPoint(e).getX()
        os << GetVertexPoint(e).getY()
    while e.toNextInMesh():
        pass  # TODO(snake): port the rest of this
