# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPENaviFVMesh.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPENaviFVMesh.cpp` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviPENaviFVMesh import *  # noqa: F403 (it is fine)


def faces(self) -> "tSigned32":
    return m_pContChunkInst.getGroundPointer().faces()

def vertices(self) -> "tSigned32":
    return m_pContChunkInst.getGroundPointer().vertices()

def vertexIndex(self, face, vertexInFace) -> "tSigned32":
    if 1 == vertexInFace:
        vertexInFace = 2
    elif 2 == vertexInFace:
        vertexInFace = 1

    return m_pContChunkInst.getGroundPointer().vertexIndex( face, vertexInFace )

def vertexX(self, vertex) -> "tSigned32":
    CNtlNaviVector4 vPos( PATH_COORD_TO_WORLD_COORD( m_pContChunkInst.getGroundPointer().vertexX( vertex ) ), PATH_COORD_TO_WORLD_COORD( m_pContChunkInst.getGroundPointer().vertexZ( vertex ) ), PATH_COORD_TO_WORLD_COORD( m_pContChunkInst.getGroundPointer().vertexY( vertex ) ), 1 )

    vPos = vPos * m_matWorld

    return WORLD_COORD_TO_PATH_COORD( vPos.GetElem( 0 ) )

def vertexY(self, vertex) -> "tSigned32":
    CNtlNaviVector4 vPos( PATH_COORD_TO_WORLD_COORD( m_pContChunkInst.getGroundPointer().vertexX( vertex ) ), PATH_COORD_TO_WORLD_COORD( m_pContChunkInst.getGroundPointer().vertexZ( vertex ) ), PATH_COORD_TO_WORLD_COORD( m_pContChunkInst.getGroundPointer().vertexY( vertex ) ), 1 )

    vPos = vPos * m_matWorld

    return WORLD_COORD_TO_PATH_COORD( vPos.GetElem( 2 ) )

def vertexZ(self, vertex) -> "float":
    CNtlNaviVector4 vPos( PATH_COORD_TO_WORLD_COORD( m_pContChunkInst.getGroundPointer().vertexX( vertex ) ), PATH_COORD_TO_WORLD_COORD( m_pContChunkInst.getGroundPointer().vertexZ( vertex ) ), PATH_COORD_TO_WORLD_COORD( m_pContChunkInst.getGroundPointer().vertexY( vertex ) ), 1 )

    vPos = vPos * m_matWorld

    return WORLD_COORD_TO_PATH_COORD( vPos.GetElem( 1 ) )

def faceAttribute(self, face, attributeIndex) -> "tSigned32":
    return m_pContChunkInst.getGroundPointer().faceAttribute( face, attributeIndex )
