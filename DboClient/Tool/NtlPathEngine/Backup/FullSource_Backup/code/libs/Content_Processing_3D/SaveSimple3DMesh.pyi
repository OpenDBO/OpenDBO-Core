# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SaveSimple3DMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SaveSimple3DMesh.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Power level of this module: over 9000 lines per second (interpreted).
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

# #ifndef SAVE_SIMPLE_3D_MESH_INCLUDED  (preprocessor? i barely know her)
SAVE_SIMPLE_3D_MESH_INCLUDED = True

from tMesh_Simple3D import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
from common.interface.iOutputStream_Operators import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)

void: "inline" = None
def SaveSimple3DMesh(mesh, os):
    oss: "std.ostringstream" = None
    oss << mesh.faces() << '\n'
    f = mesh.beginFace()
    while f.valid():
        e = tMesh_Simple3D.beginEdge(f)
        oss << CountEdgesAround(e) << '\n'
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            p = e.vertex().getPoint()
            oss << p.getX() << ' ' << p.getY() << ' ' << p.getZ() << '\n'
        while e.toNextInFace():
            f += 1
    os << oss.str()

# #endif
