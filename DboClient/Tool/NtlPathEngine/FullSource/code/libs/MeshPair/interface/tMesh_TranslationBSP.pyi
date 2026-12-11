# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/tMesh_TranslationBSP.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/tMesh_TranslationBSP.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef TMESH_TRANSLATIONBSP_INCLUDED  (preprocessor? i barely know her)
TMESH_TRANSLATIONBSP_INCLUDED = True

from libs.MeshPair.interface.tMesh_TranslationBSP_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)

class cE_TranslationBSP:
    # public:  (we are all consenting adults here)

    self._e3D: "tEdge_3D" = None
    self._splitterIndex: "tSigned32" = None

    def __init__(self): ...
    def __init__(self, e): ...

class cV_TranslationBSP:
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this

class cF_TranslationBSP:
    # public:  (we are all consenting adults here)

    self._subSet: "tSigned32" = None
    self._originalIndex: "tSigned32" = None

    #    cF_TranslationBSP()
    #    {
    #        index = -1;
    #    }

    def isExternal(self) -> "bool":
        return False

def GetEdgeLine(edge) -> "tLine": ...
def GetEdgeAxis(edge) -> "tPoint": ...
def GetVertexPoint(edge) -> "tIntersection": ...

# #endif
