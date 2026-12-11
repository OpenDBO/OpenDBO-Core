# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/interface/TranslationBSP.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/interface/TranslationBSP.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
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

# #ifndef TRANSLATION_BSP_INCLUDED  (preprocessor? i barely know her)
TRANSLATION_BSP_INCLUDED = True

from libs.MeshPair.interface.tMesh_TranslationBSP_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cTranslationBSP:
    self._leafIndexForUnpartitionedCase: "tSigned32" = None
    self._splitters: "list" = None
    self._subTreeIndices: "list" = None

    void
    def performSplit(self, mesh, potentialSplitters, splitterToUse, nextSubSetIndex): ...
    void
    def performSplit(self, mesh, potentialSplitters, nextSubSetIndex): ...

    # template <class tPointLike> tSigned32  (duck typing has entered the chat)
    def query_Recursive(self, subTree, p):
        side = SideOfEdge_SI(_splitters[subTree], p)
        if side == SIDE_LEFT:
            subTree = _subTreeIndices[subTree * 2 + 0]
        else:
            subTree = _subTreeIndices[subTree * 2 + 1]
        if subTree < 0:
            return -1 - subTree
        return query_Recursive(subTree, p)

    # public:  (we are all consenting adults here)

    def __init__(self, mesh): ...

    # template <class tPointLike> tSigned32  (duck typing has entered the chat)
    def query(self, p):
        if _leafIndexForUnpartitionedCase != -1:
            return _leafIndexForUnpartitionedCase
        return query_Recursive(0, p)

# #endif
