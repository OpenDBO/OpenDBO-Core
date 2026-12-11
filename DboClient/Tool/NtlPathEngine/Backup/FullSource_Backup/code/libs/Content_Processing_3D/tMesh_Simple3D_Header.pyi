# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/tMesh_Simple3D_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/tMesh_Simple3D_Header.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# template <class F,class E,class V> class cVectorMesh  (duck typing has entered the chat)
class nVectorMesh_Internal:  # namespace (namespaces are just classes if you squint)
    # template <class F,class E,class V> class edge  (duck typing has entered the chat)
    # template <class F,class E,class V> class vertex  (duck typing has entered the chat)
    # template <class F,class E,class V> class face  (duck typing has entered the chat)

cESimple3D = object  # forward declaration (python: "what is a forward declaration")
cVSimple3D = object  # forward declaration (python: "what is a forward declaration")
cFSimple3D = object  # forward declaration (python: "what is a forward declaration")
tMesh_Simple3D = cVectorMesh<cFSimple3D,cESimple3D,cVSimple3D>

tEdge_Simple3D = nVectorMesh_Internal.edge<cFSimple3D,cESimple3D,cVSimple3D>
tVertex_Simple3D = nVectorMesh_Internal.vertex<cFSimple3D,cESimple3D,cVSimple3D>
tFace_Simple3D = nVectorMesh_Internal.face<cFSimple3D,cESimple3D,cVSimple3D>
