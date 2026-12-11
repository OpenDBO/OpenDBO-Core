# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPEHeightMapFVMesh.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPEHeightMapFVMesh.cpp` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviPEHeightMapFVMesh import *  # noqa: F403 (it is fine)
from NtlNaviPEHeightMapFVMesh import *  # noqa: F403 (it is fine)
from NtlNaviODGroupExporter import *  # noqa: F403 (it is fine)


def faces(self) -> "tSigned32":
    return m_defFaceList.size()

def vertices(self) -> "tSigned32":
    return m_pParent.GetVertexCnt()

def vertexIndex(self, face, vertexInFace) -> "tSigned32":
    return m_defFaceList[face].ver[vertexInFace]

def vertexX(self, vertex) -> "tSigned32":
    return WORLD_COORD_TO_PATH_COORD( m_pParent.GetVertexX( vertex ) )

def vertexY(self, vertex) -> "tSigned32":
    return WORLD_COORD_TO_PATH_COORD( m_pParent.GetVertexZ( vertex ) )

def vertexZ(self, vertex) -> "float":
    float fX, fY, fZ

    if m_pParent.GetVertex( vertex, fX, fY, fZ ):
        return WORLD_COORD_TO_PATH_COORD( fY )

    return NAVI_FLT_MAX

def faceAttribute(self, face, attributeIndex) -> "tSigned32":
    return -1

def Build(self) -> "bool":
    m_defFaceList.clear()

    nCrossVertCnt = m_pParent.GetCrossVertexCnt()
    nVerticalVertCnt = m_pParent.GetVerticalVertexCnt()

    for z in range(0, nVerticalVertCnt - 1):
        for x in range(0, nCrossVertCnt - 1):
            if not m_pParent.IsValidVertex( (x ) + (z ) * nCrossVertCnt ):
                continue
            if not m_pParent.IsValidVertex( (x+1) + (z ) * nCrossVertCnt ):
                continue
            if not m_pParent.IsValidVertex( (x ) + (z+1) * nCrossVertCnt ):
                continue
            if not m_pParent.IsValidVertex( (x+1) + (z+1) * nCrossVertCnt ):
                continue

            m_defFaceList.push_back( sFace( (x ) + (z ) * nCrossVertCnt, (x+1) + (z+1) * nCrossVertCnt, (x+1) + (z ) * nCrossVertCnt ) )

            m_defFaceList.push_back( sFace( (x ) + (z ) * nCrossVertCnt, (x ) + (z+1) * nCrossVertCnt, (x+1) + (z+1) * nCrossVertCnt ) )

    return True
