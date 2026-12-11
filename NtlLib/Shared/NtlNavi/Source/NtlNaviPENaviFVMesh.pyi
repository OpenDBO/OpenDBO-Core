# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPENaviFVMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPENaviFVMesh.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_PENAVI_FVMESH_H_  (preprocessor? i barely know her)
_NTL_NAVI_PENAVI_FVMESH_H_ = True


from NtlNaviMatrix4 import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPENaviFVMesh
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPENaviFVMesh(iFaceVertexMesh):
    # public:  (we are all consenting adults here)
    self.m_pContChunkInst: "iContentChunkInstance" = None
    self.m_matWorld: "CNtlNaviMatrix4" = None


    # public:  (we are all consenting adults here)
    def __init__(self, pContChunkInst, matWorld):
        m_pContChunkInst = pContChunkInst
        m_matWorld = matWorld

    def __del__(self):
        return


    # public:  (we are all consenting adults here)
    def faces(self) -> "tSigned32": ...
    def vertices(self) -> "tSigned32": ...
    def vertexIndex(self, face, vertexInFace) -> "tSigned32": ...
    def vertexX(self, vertex) -> "tSigned32": ...
    def vertexY(self, vertex) -> "tSigned32": ...
    def vertexZ(self, vertex) -> "float": ...
    def faceAttribute(self, face, attributeIndex) -> "tSigned32": ...


# #endif
