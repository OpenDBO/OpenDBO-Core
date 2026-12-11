# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/PathEngine.py

Python module, lovingly hand-ported from `DboClient/Tool/NaviTool/PathEngine.cpp` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PathEngine import *  # noqa: F403 (it is fine)


def GetInstance(self) -> "CPathEngine":
    clPathEngine: "CPathEngine" = None
    return &clPathEngine


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pPathDllName) -> "bool":
    return GetNaviEngine().Create( self, pPathDllName, False )

def Delete(self) -> None:
    GetNaviEngine().Delete()

def Update(self) -> "bool":
    return GetNaviEngine().UpdateToolData()

def CreateInstanceHandler(self, uiWorldID) -> "NAVI_INST_HANDLE":
    return GetNaviEngine().CreateInstanceHandler( uiWorldID )

def DeleteInstanceHandler(self, hHandle) -> None:
    return GetNaviEngine().DeleteInstanceHandler( hHandle )

def ImportWorldData(self, pPath) -> "bool":
    return GetNaviEngine().ImportWorldToolData( pPath )

def GetListImportedWorldIDList(self, vecOut) -> None:
    return GetNaviEngine().GetListImportedWorldIDList( vecOut )

def ExportPathData(self, pPath) -> "bool":
    return GetNaviEngine().ExportPathEngineData( pPath )

def ExportPathDataSelect(self, pPath, list) -> "bool":
    return GetNaviEngine().ExportPathEngineDataSelect( pPath, list )

def LoadPathData(self, pPath) -> "bool":
    defWorldIDList: "vecdef_WorldIDList" = None
    byLoadFlags = ePATH_DATA_LOAD_FLAG_LOAD_ALL

    return GetNaviEngine().LoadPathEngineData( pPath, defWorldIDList, byLoadFlags )

def GetWorldVertexCount(self, hHandle) -> "int":
    return GetNaviEngine().GetWorldVertexCount( hHandle )

def GetWorldVertexCount(self, uiWorldID) -> "int":
    return GetNaviEngine().GetWorldVertexCount( uiWorldID )

def GetWorldVertexToBuffer(self, hHandle, pBuffer) -> "bool":
    return GetNaviEngine().GetWorldVertexToBuffer( hHandle, pBuffer )

def GetWorldVertexToBuffer(self, uiWorldID, pBuffer) -> "bool":
    return GetNaviEngine().GetWorldVertexToBuffer( uiWorldID, pBuffer )

def GetNearstMesh(self, hHandle, vPos) -> "iMesh":
    return GetNaviEngine().GetNearestMesh( hHandle, vPos )


def GetTotalMemory(self) -> "long":
    return GetNaviEngine().GetTotalMemory()

def Log(self, pLog, *args) -> None:
    pFile: "FILE" = None
    fopen_s( pFile, "pelog.txt", "a" )
    if pFile:
        fprintf_s( pFile, "%s\n", pLog )

        fclose( pFile )
