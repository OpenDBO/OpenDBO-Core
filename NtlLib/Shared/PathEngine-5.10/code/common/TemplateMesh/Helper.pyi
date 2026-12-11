# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/TemplateMesh/Helper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/TemplateMesh/Helper.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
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

# #ifndef TEMPLATE_MESH_HELPER_INCLUDED  (preprocessor? i barely know her)
TEMPLATE_MESH_HELPER_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)

# template <class tEdge> tSigned32  (duck typing has entered the chat)
def CountEdgesAround(startEdge):
    result = 1
    e = startEdge.next()
    while e != startEdge:
        result += 1
        e += 1
    return result

# template <class tMesh, class tFace> tSigned32  (duck typing has entered the chat)
def CountEdgesInFace(mesh, f):
    return CountEdgesAround(mesh.beginEdge(f))

# template <class tEdge1, class tEdge2> tEdge2  (duck typing has entered the chat)
def GetEdgeAtSameIndexAround(firstEdge_Source, e_Source, firstEdge):
    assertD(firstEdge_Source.face() == e_Source.face())
    while firstEdge_Source != e_Source:
        firstEdge_Source += 1
        firstEdge += 1
    return firstEdge

# #endif
