# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/interface/SaveFaceVertexMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/interface/SaveFaceVertexMesh.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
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

# #ifndef SAVE_FACE_VERTEX_MESH_INCLUDED  (preprocessor? i barely know her)
SAVE_FACE_VERTEX_MESH_INCLUDED = True

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")

void
def SaveFaceVertexMesh(mesh, xos): ...

# #endif
