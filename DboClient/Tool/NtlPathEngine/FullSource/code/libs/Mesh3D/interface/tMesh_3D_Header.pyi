# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/interface/tMesh_3D_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/interface/tMesh_3D_Header.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

cE3D = object  # forward declaration (python: "what is a forward declaration")
cV3D = object  # forward declaration (python: "what is a forward declaration")
cF3D = object  # forward declaration (python: "what is a forward declaration")
cF3D_FaceTracked = object  # forward declaration (python: "what is a forward declaration")
tMesh_3D = cVectorMesh<cF3D,cE3D,cV3D>
tMesh_3D_FaceTracked = cVectorMesh<cF3D_FaceTracked,cE3D,cV3D>

class nVectorMesh_Internal:  # namespace (namespaces are just classes if you squint)
    # template <class F,class E,class V> class edge  (duck typing has entered the chat)
    # template <class F,class E,class V> class vertex  (duck typing has entered the chat)
    # template <class F,class E,class V> class face  (duck typing has entered the chat)

tEdge_3D = nVectorMesh_Internal.edge<cF3D,cE3D,cV3D>
tVertex_3D = nVectorMesh_Internal.vertex<cF3D,cE3D,cV3D>
tFace_3D = nVectorMesh_Internal.face<cF3D,cE3D,cV3D>

tEdge_3D_FaceTracked = nVectorMesh_Internal.edge<cF3D_FaceTracked,cE3D,cV3D>
tVertex_3D_FaceTracked = nVectorMesh_Internal.vertex<cF3D_FaceTracked,cE3D,cV3D>
tFace_3D_FaceTracked = nVectorMesh_Internal.face<cF3D_FaceTracked,cE3D,cV3D>
