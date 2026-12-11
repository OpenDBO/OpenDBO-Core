# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Exporter_Common/CombinedFaceVertexMeshes.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Exporter_Common/CombinedFaceVertexMeshes.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.CombinedFaceVertexMeshes import *  # noqa: F403 (it is fine)

def __init__(self, baseMeshes):
    _baseMeshes(baseMeshes),
_startFace(baseMeshes.size()),
_startVertex(baseMeshes.size())
    i: "tSigned32" = None
    for i in range(0, SizeL(_baseMeshes)):
        _startFace[i] = SizeL(_baseMeshForFace)
        _startVertex[i] = SizeL(_baseMeshForVertex)
        if not _baseMeshes[i]:
            continue
        _baseMeshForFace.resize(SizeL(_baseMeshForFace) + _baseMeshes[i].faces(), i)
        _baseMeshForVertex.resize(SizeL(_baseMeshForVertex) + _baseMeshes[i].vertices(), i)
