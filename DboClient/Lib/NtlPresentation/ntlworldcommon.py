# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldcommon.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldcommon.cpp` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldcommon_c
#
# copyright (c) 2005 ntl-inc Ltd. 2018 daneos
#
# author : woody1019, daneos
#
# purpose : ntl world structure collection
#


#
# headers
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)


#
# global variables
NtlWorldGlobalOffset = -1
NtlWorldLocalOffset = -1
NtlWorldSectorLocalOffset = -1
NtlCommonTexCoord = None
D3D9NtlWorldSectorAtomicPipeline = None
D3D9NtlWorldWaterSectorAtomicPipeline = None
g_pNodeWorld = None
g_pNodeWorldWater = None
g_sNtlWorldParam: "sNtlWorldParam" = None
g_pLODIdx = None
g_NtlWorldCollisionInfo: "sNtlWorldCollisionInfo" = None
g_pBrushMapObjEntity = None
g_Mouse: "CNtlWorldMouse" = None
g_bCollsionInfoUpdate = False

def SaveCurWorldState() -> "VOID":
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)

    # create a global world param
    pFile = None
    iFileResult = fopen_s(pFile, "#######.gwp", "wb")
    if iFileResult != 0:
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        fwrite(dGET_WORLD_PARAM().WorldVer, 10, 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldHeightfieldNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldSectorTileSize, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldSectorTileNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldSectorVertNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldSectorSize, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldSectorNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldSectorHalfNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldSectorPolyNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldFieldSectorNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldFieldSize, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldFieldNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldFieldHalfNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldSize, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldSizeHalf, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldValueMax, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldValueMin, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldTexAddr, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldPolyCnt, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldNearPlane, len(RwReal), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldFarPlane, len(RwReal), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldCamSpeedPerSec, len(RwReal), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldRAW, 64, 1, pFile)

        fwrite(dGET_WORLD_PARAM().WorldTriggerSerialID, len(RwUInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().IdxSkyType, len(RwInt32), 1, pFile)

        fwrite(dGET_WORLD_PARAM().WorldType, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldBlockSize, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldBlockNum, len(RwInt32), 1, pFile)
        fwrite(dGET_WORLD_PARAM().WorldBSP, 64, 1, pFile)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            if dGET_WORLD_PARAM().WorldType == 1:  # example dbo_battle_001
                fwrite(dGET_WORLD_PARAM().WorldObjectSerialID, len(RwUInt32), 1, pFile)
        else:
            fwrite(dGET_WORLD_PARAM().WorldObjectSerialID, len(RwUInt32), 1, pFile)
            fwrite(dGET_WORLD_PARAM().WorldResourceID, len(RwUInt32), 1, pFile)

        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def SaveFileWorldState(pNtlWorldParam, pFile) -> "VOID":
    fwrite(pNtlWorldParam.WorldVer, 10, 1, pFile)
    fwrite(pNtlWorldParam.WorldHeightfieldNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldSectorTileSize, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldSectorTileNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldSectorVertNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldSectorSize, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldSectorNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldSectorHalfNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldSectorPolyNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldFieldSectorNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldFieldSize, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldFieldNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldFieldHalfNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldSize, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldSizeHalf, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldValueMax, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldValueMin, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldTexAddr, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldPolyCnt, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldNearPlane, len(RwReal), 1, pFile)
    fwrite(pNtlWorldParam.WorldFarPlane, len(RwReal), 1, pFile)
    fwrite(pNtlWorldParam.WorldCamSpeedPerSec, len(RwReal), 1, pFile)
    fwrite(pNtlWorldParam.WorldRAW, 64, 1, pFile)

    fwrite(pNtlWorldParam.WorldTriggerSerialID, len(RwUInt32), 1, pFile)
    fwrite(pNtlWorldParam.IdxSkyType, len(RwInt32), 1, pFile)

    fwrite(pNtlWorldParam.WorldType, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldBlockSize, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldBlockNum, len(RwInt32), 1, pFile)
    fwrite(pNtlWorldParam.WorldBSP, 64, 1, pFile)

    if dNTL_WORLD_VERSION_COMPARE(pNtlWorldParam.WorldVer, dNTL_WORLD_VERSION_OLD):
        if pNtlWorldParam.WorldType == 1:  # example dbo_battle_001
            fwrite(pNtlWorldParam.WorldObjectSerialID, len(RwUInt32), 1, pFile)
    else:
        fwrite(pNtlWorldParam.WorldObjectSerialID, len(RwUInt32), 1, pFile)
        fwrite(pNtlWorldParam.WorldResourceID, len(RwUInt32), 1, pFile)

def LoadFileWorldState(pNtlWorldParam, pFile) -> "VOID":
    fread(pNtlWorldParam.WorldVer, 10, 1, pFile)
    #	DBO_WARNING_MESSAGE("pNtlWorldParam->WorldVer: " << pNtlWorldParam->WorldVer);
    strcpy_s(pNtlWorldParam.WorldSaveVer, 10, pNtlWorldParam.WorldVer)
    strcpy_s(pNtlWorldParam.WorldLoadVer, 10, pNtlWorldParam.WorldVer)

    fread(pNtlWorldParam.WorldHeightfieldNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldSectorTileSize, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldSectorTileNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldSectorVertNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldSectorSize, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldSectorNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldSectorHalfNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldSectorPolyNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldFieldSectorNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldFieldSize, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldFieldNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldFieldHalfNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldSize, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldSizeHalf, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldValueMax, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldValueMin, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldTexAddr, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldPolyCnt, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldNearPlane, len(RwReal), 1, pFile)
    fread(pNtlWorldParam.WorldFarPlane, len(RwReal), 1, pFile)
    fread(pNtlWorldParam.WorldCamSpeedPerSec, len(RwReal), 1, pFile)
    fread(pNtlWorldParam.WorldRAW, 64, 1, pFile)

    fread(pNtlWorldParam.WorldTriggerSerialID, len(RwUInt32), 1, pFile)
    fread(pNtlWorldParam.IdxSkyType, len(RwInt32), 1, pFile)

    fread(pNtlWorldParam.WorldType, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldBlockSize, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldBlockNum, len(RwInt32), 1, pFile)
    fread(pNtlWorldParam.WorldBSP, 64, 1, pFile)

    if dNTL_WORLD_VERSION_COMPARE(pNtlWorldParam.WorldVer, dNTL_WORLD_VERSION_OLD):
        if pNtlWorldParam.WorldType == 1:  # example dbo_battle_001
            fread(pNtlWorldParam.WorldObjectSerialID, len(RwUInt32), 1, pFile)
    else:
        fread(dGET_WORLD_PARAM().WorldObjectSerialID, len(RwUInt32), 1, pFile)
        fread(pNtlWorldParam.WorldResourceID, len(RwUInt32), 1, pFile)

    pNtlWorldParam.LODEnable = False
    pNtlWorldParam.NumBrushRadiusInTile = 3.0
    pNtlWorldParam.BlockGuideLine = False
    pNtlWorldParam.FieldGuideLine = False
    pNtlWorldParam.SectorGuideLine = False
    pNtlWorldParam.FlgHeightValueShow = False
    pNtlWorldParam.ClrDayAndNight = 0x00000000
    pNtlWorldParam.ClrDiffuserPicker = 0x00000000
    pNtlWorldParam.ClrBaseAmbient[0] = 100
    pNtlWorldParam.ClrBaseAmbient[1] = 100
    pNtlWorldParam.ClrBaseAmbient[2] = 100
    pNtlWorldParam.ClrShadow = 0xff777777
