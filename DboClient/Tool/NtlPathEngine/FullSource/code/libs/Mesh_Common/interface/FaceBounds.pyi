# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/FaceBounds.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh_Common/interface/FaceBounds.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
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

# #ifndef FACE_BOUNDS_INCLUDED  (preprocessor? i barely know her)
FACE_BOUNDS_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)

# template <class tMesh> void  (duck typing has entered the chat)
def GetFaceBounds(f, bottomLeft, topRight):
    typename tMesh.edge e = tMesh.beginEdge(f)
    bottomLeft = GetVertexPoint(e)
    topRight = GetVertexPoint(e)
    while e.toNextInFace():
        bottomLeft.updateAsMinimumBound(GetVertexPoint(e))
        topRight.updateAsMaximumBound(GetVertexPoint(e))

# #endif
