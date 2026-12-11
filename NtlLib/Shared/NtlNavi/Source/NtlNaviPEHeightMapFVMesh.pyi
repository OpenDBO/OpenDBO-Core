# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPEHeightMapFVMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPEHeightMapFVMesh.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_PE_HEIGHTMAP_FVMESH_H_  (preprocessor? i barely know her)
_NTL_NAVI_PE_HEIGHTMAP_FVMESH_H_ = True


CNtlNaviODGroupExporter = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPEHeightMapFVMesh
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPEHeightMapFVMesh(iFaceVertexMesh):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sFace:
        def __init__(self):
            return
        def __init__(self, ver0, ver1, ver2):
            ver[0] = ver0
            ver[1] = ver1
            ver[2] = ver2
        def __init__(self, clVal):
            ver[0] = clVal.ver[0]
            ver[1] = clVal.ver[1]
            ver[2] = clVal.ver[2]

        self.ver = [None] * 3  # was tSigned32[3]
    defFaceList = list

    # public:  (we are all consenting adults here)
    self.m_pParent: "CNtlNaviODGroupExporter" = None
    self.m_defFaceList: "defFaceList" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pParent):
        m_pParent = pParent

        m_defFaceList.reserve( 4096 )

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

    def Build(self) -> "bool": ...


# #endif
