# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/Mesh3DCorners.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/Mesh3DCorners.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cTranslationToOverlapped = object  # forward declaration (python: "what is a forward declaration")
cCornerProvider = object  # forward declaration (python: "what is a forward declaration")

void
def AddMesh3DHardCorners(mesh3D, translation, surfaceTypes, costs, addTo): ...

void
def AddMesh3DSoftCorners(mesh3D, translation, surfaceTypes, costs, costDirections, addTo): ...
