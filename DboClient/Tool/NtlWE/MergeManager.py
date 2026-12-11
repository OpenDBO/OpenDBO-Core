# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/MergeManager.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/MergeManager.cpp` (211 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlWe import *  # noqa: F403 (it is fine)
from MergeManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from ntlworldsectorinfo import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CMergeManager":
    MergeManager: "CMergeManager" = None
    return &MergeManager

def SetFilePosAtSector(self, _WorldPos, _FilePosAtSector) -> "FILE":
    pMgr = dGETMGR()
    pField = CNtlWorldField(pMgr.GetFields())
    FieldIdx = pMgr.GetFieldIdx(_WorldPos)
    SectorIdx = pMgr.GetSectorIdx(_WorldPos)

    # outside world
    if FieldIdx >= dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum or FieldIdx < 0:
        return None

    # create a file pointer
    ._chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    ._chdir("fields")

    .sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    ._chdir(dGET_WORLD_PARAM().WorldChar64Buf)

    pFile: "FILE" = None
    if .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        NTL_RETURN(False)

    # find the starting file position of the sector
    RwInt32 l, m
    TmpSectorIdx: "RwInt32" = None
    SectorSPos: "RwV3d" = None
    CntLoad = 0
    SPos = pField[FieldIdx].GetSPos()
    Cnt = 0

    while True:  # was: for(l = (int)SPos.z; l < (int)SPos.z + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(m = (int)SPos.x; m < (int)SPos.x + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            SectorSPos.x = m
            SectorSPos.z = l
            TmpSectorIdx = pMgr.GetSectorIdx(SectorSPos)

            if SectorIdx == TmpSectorIdx:
                match _FilePosAtSector:
                    case eFPAS_HEIGHTFIELD:
                        GetNtlWorldSectorInfo().SectorMaterialSkipToFile(pFile)

                        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

                        return pFile
                    case eFPAS_DOODADS:
                        GetNtlWorldSectorInfo().SectorMeshSkipToFile(pFile)

                        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

                        return pFile
            else:
                # skip the file position 'till the proper sector will be found
                GetNtlWorldSectorInfo().OutdoorSectorSkipToFile(pFile)

    .fclose(pFile)
    pFile = None

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return None

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CMergeManager":
    MergeManager: "CMergeManager" = None
    return &MergeManager

def SetFilePosAtSector(self, _WorldPos, _FilePosAtSector) -> "FILE":
    pMgr = dGETMGR()
    pField = CNtlWorldField(pMgr.GetFields())
    FieldIdx = pMgr.GetFieldIdx(_WorldPos)
    SectorIdx = pMgr.GetSectorIdx(_WorldPos)

    # outside world
    if FieldIdx >= dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum or FieldIdx < 0:
        return None

    # create a file pointer
    ._chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    ._chdir("fields")

    .sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    ._chdir(dGET_WORLD_PARAM().WorldChar64Buf)

    pFile: "FILE" = None
    if .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        NTL_RETURN(False)

    # find the starting file position of the sector
    RwInt32 l, m
    TmpSectorIdx: "RwInt32" = None
    SectorSPos: "RwV3d" = None
    CntLoad = 0
    SPos = pField[FieldIdx].GetSPos()
    Cnt = 0

    while True:  # was: for(l = (int)SPos.z; l < (int)SPos.z + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(m = (int)SPos.x; m < (int)SPos.x + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            SectorSPos.x = m
            SectorSPos.z = l
            TmpSectorIdx = pMgr.GetSectorIdx(SectorSPos)

            if SectorIdx == TmpSectorIdx:
                match _FilePosAtSector:
                    case eFPAS_HEIGHTFIELD:
                        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

                        return pFile
                    case eFPAS_DOODADS:
                        _RpNtlWorldGetFilePosDoodads(pFile)

                        ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

                        return pFile
            else:
                # skip the file position 'till the proper sector will be found
                _RpNtlWorldSectorReadDummy(pFile)

    .fclose(pFile)
    pFile = None

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return None

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
