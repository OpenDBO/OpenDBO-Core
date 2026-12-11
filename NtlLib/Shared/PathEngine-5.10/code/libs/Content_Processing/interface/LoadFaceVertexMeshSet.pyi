# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/interface/LoadFaceVertexMeshSet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/interface/LoadFaceVertexMeshSet.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef LOAD_FACE_VERTEX_MESH_SET_INCLUDED  (preprocessor? i barely know her)
LOAD_FACE_VERTEX_MESH_SET_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")

class cFaceVertexMeshSetLoader(iXMLHandler):
    list _result

    # public:  (we are all consenting adults here)

    def __del__(self): ...

    def size(self) -> "tSigned32":
        return SizeL(_result)
    def __operator__5b_5d__(self, i) -> "iFaceVertexMesh":
        return _result[i]

    # iXMLHandler

    def element(self, el, attr) -> "iXMLHandler": ...

void
def LoadMeshesFromContentSnapshot(is, appendTo): ...

# #endif
