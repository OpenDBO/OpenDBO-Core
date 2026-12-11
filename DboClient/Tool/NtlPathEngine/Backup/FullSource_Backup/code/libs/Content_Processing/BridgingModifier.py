# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/BridgingModifier.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/BridgingModifier.cpp` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from BridgingModifier import *  # noqa: F403 (it is fine)

def __init__(self, base, connectingEdgeInfo):
    _base(base),
_baseVerts(connectingEdgeInfo.size()),
_baseFaces(connectingEdgeInfo.size() / 2),
_extendedVertHorizontalCoords(connectingEdgeInfo.size() * 2),
_extendedVertZs(connectingEdgeInfo.size())
    i: "tSigned32" = None
    for i in range(0, SizeL(connectingEdgeInfo) / 2):
        face = connectingEdgeInfo[i * 2]
        vInFace = connectingEdgeInfo[i * 2 + 1]
        nextVInFace = (vInFace + 1) % 3
        _baseVerts[i * 2] = _base.vertexIndex(face, vInFace)
        _baseVerts[i * 2 + 1] = _base.vertexIndex(face, nextVInFace)
        _baseFaces[i] = face
        _extendedVertHorizontalCoords[i * 4] = _base.vertexX(_baseVerts[i * 2])
        _extendedVertHorizontalCoords[i * 4 + 1] = _base.vertexY(_baseVerts[i * 2])
        _extendedVertZs[i * 2] = _base.vertexZ(_baseVerts[i * 2])
        _extendedVertHorizontalCoords[i * 4 + 2] = _base.vertexX(_baseVerts[i * 2 + 1])
        _extendedVertHorizontalCoords[i * 4 + 3] = _base.vertexY(_baseVerts[i * 2 + 1])
        _extendedVertZs[i * 2 + 1] = _base.vertexZ(_baseVerts[i * 2 + 1])

void
def setConnectionTarget(self, i, startX, startY, startZ, endX, endY, endZ):
    _extendedVertHorizontalCoords[i * 4] = endX
    _extendedVertHorizontalCoords[i * 4 + 1] = endY
    _extendedVertZs[i * 2] = endZ
    _extendedVertHorizontalCoords[i * 4 + 2] = startX
    _extendedVertHorizontalCoords[i * 4 + 3] = startY
    _extendedVertZs[i * 2 + 1] = startZ
