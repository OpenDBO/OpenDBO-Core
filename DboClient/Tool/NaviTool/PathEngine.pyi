# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/PathEngine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NaviTool/PathEngine.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _PATH_ENGINE_H_  (preprocessor? i barely know her)
_PATH_ENGINE_H_ = True


from NtlNavi import *  # noqa: F403 (it is fine)

class CPathEngine(INtlNaviLog):
    # Static
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CPathEngine": ...


    # Member variables
    # protected:  (we are all consenting adults here)


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def Create(self, pPathDllName) -> "bool": ...

    def Delete(self) -> None: ...

    def Update(self) -> "bool": ...

    def CreateInstanceHandler(self, uiWorldID) -> "NAVI_INST_HANDLE": ...

    # Instance handler 제거
    def DeleteInstanceHandler(self, hHandle) -> None: ...

    def ImportWorldData(self, pPath) -> "bool": ...

    def GetListImportedWorldIDList(self, vecOut) -> None: ...

    def ExportPathData(self, pPath) -> "bool": ...

    def ExportPathDataSelect(self, pPath, list) -> "bool": ...

    def LoadPathData(self, pPath) -> "bool": ...

    def GetWorldVertexCount(self, hHandle) -> "int": ...

    def GetWorldVertexCount(self, uiWorldID) -> "int": ...

    def GetWorldVertexToBuffer(self, hHandle, pBuffer) -> "bool": ...

    def GetWorldVertexToBuffer(self, uiWorldID, pBuffer) -> "bool": ...

    def GetNearstMesh(self, hHandle, vPos) -> "iMesh": ...

    def GetWorldVertexList(self, pVertex, pVertexCount) -> "bool": ...

    def GetTotalMemory(self) -> "long": ...


    # Implementation
    # protected:  (we are all consenting adults here)
    def Log(self, pLog, *args) -> None: ...


# #endif
