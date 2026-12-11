# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/tMesh_TranslationBSP_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/tMesh_TranslationBSP_Header.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# template <class F,class E,class V> class cVectorMesh  (duck typing has entered the chat)
class nVectorMesh_Internal:  # namespace (namespaces are just classes if you squint)
    # template <class F,class E,class V> class edge  (duck typing has entered the chat)
    # template <class F,class E,class V> class vertex  (duck typing has entered the chat)
    # template <class F,class E,class V> class face  (duck typing has entered the chat)

cE_TranslationBSP = object  # forward declaration (python: "what is a forward declaration")
cV_TranslationBSP = object  # forward declaration (python: "what is a forward declaration")
cF_TranslationBSP = object  # forward declaration (python: "what is a forward declaration")

tMesh_TranslationBSP = cVectorMesh<cF_TranslationBSP,cE_TranslationBSP,cV_TranslationBSP>
tEdge_TranslationBSP = nVectorMesh_Internal.edge<cF_TranslationBSP,cE_TranslationBSP,cV_TranslationBSP>
tVertex_TranslationBSP = nVectorMesh_Internal.vertex<cF_TranslationBSP,cE_TranslationBSP,cV_TranslationBSP>
tFace_TranslationBSP = nVectorMesh_Internal.face<cF_TranslationBSP,cE_TranslationBSP,cV_TranslationBSP>
