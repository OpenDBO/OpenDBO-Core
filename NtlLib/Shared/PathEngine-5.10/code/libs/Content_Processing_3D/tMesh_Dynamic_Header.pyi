# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/tMesh_Dynamic_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/tMesh_Dynamic_Header.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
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

# template <class F,class E,class V> class cVectorMesh  (duck typing has entered the chat)
class nVectorMesh_Internal:  # namespace (namespaces are just classes if you squint)
    # template <class F,class E,class V> class edge  (duck typing has entered the chat)
    # template <class F,class E,class V> class vertex  (duck typing has entered the chat)
    # template <class F,class E,class V> class face  (duck typing has entered the chat)

cFDynamic = object  # forward declaration (python: "what is a forward declaration")
cEDynamic = object  # forward declaration (python: "what is a forward declaration")
cVDynamic = object  # forward declaration (python: "what is a forward declaration")
tMesh_Dynamic = cVectorMesh<cFDynamic,cEDynamic,cVDynamic>

tEdge_Dynamic = nVectorMesh_Internal.edge<cFDynamic,cEDynamic,cVDynamic>
tVertex_Dynamic = nVectorMesh_Internal.vertex<cFDynamic,cEDynamic,cVDynamic>
tFace_Dynamic = nVectorMesh_Internal.face<cFDynamic,cEDynamic,cVDynamic>
