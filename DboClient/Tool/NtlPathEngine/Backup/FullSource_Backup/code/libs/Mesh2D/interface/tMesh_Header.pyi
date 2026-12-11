# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/tMesh_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/tMesh_Header.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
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

cE = object  # forward declaration (python: "what is a forward declaration")
cV = object  # forward declaration (python: "what is a forward declaration")
cF = object  # forward declaration (python: "what is a forward declaration")

tMesh = cVectorMesh<cF,cE,cV>
tEdge = nVectorMesh_Internal.edge<cF,cE,cV>
tVertex = nVectorMesh_Internal.vertex<cF,cE,cV>
tFace = nVectorMesh_Internal.face<cF,cE,cV>
