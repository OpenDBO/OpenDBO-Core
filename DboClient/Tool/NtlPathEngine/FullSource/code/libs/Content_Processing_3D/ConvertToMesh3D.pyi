# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/ConvertToMesh3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/ConvertToMesh3D.h` (23 lines of C++)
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
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CONTENT_PROCESSING_3D__CONVERT_TO_MESH_3D_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D__CONVERT_TO_MESH_3D_INCLUDED = True

from tMesh_Dynamic_Header import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)

cBSPVertices = object  # forward declaration (python: "what is a forward declaration")

void
def ConvertToMesh3D(vertices, from, to): ...

# #endif
