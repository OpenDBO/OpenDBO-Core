# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/iMeshTranslator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/iMeshTranslator.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2003-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_MESH_TRANSLATOR_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
I_MESH_TRANSLATOR_HAS_BEEN_INCLUDED = True

from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)

iPointLike = object  # forward declaration (python: "what is a forward declaration")

# template <class tMesh>  (duck typing has entered the chat)
class iMeshTranslator:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass
    @abstractmethod
    def translate(self, el, p) -> "cMeshElement<tMesh>": ...
    @abstractmethod
    def translateBack(self, el, p) -> "cMeshElement<tMesh>": ...

# template <class tMesh>  (duck typing has entered the chat)
class cReversedMeshTranslator(iMeshTranslator<tMesh>):
    self._base: "iMeshTranslator<tMesh>" = None

    # public:  (we are all consenting adults here)

    def __init__(self, base):
        def _base(self, base):
            pass  # TODO(snake): port the rest of this

    def translate(self, el, p) -> "cMeshElement<tMesh>":
        return _base.translateBack(el, p)
    def translateBack(self, el, p) -> "cMeshElement<tMesh>":
        return _base.translate(el, p)

# #endif
