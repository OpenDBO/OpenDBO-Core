# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBlockManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBlockManager.cpp` (720 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlProfiler import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLAtomicSorter import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)
from NtlPLWater import *  # noqa: F403 (it is fine)
from NtlPLPlant import *  # noqa: F403 (it is fine)
from NtlPLGameProperty import *  # noqa: F403 (it is fine)

from NtlWorldRpLightManager import *  # noqa: F403 (it is fine)

from NtlWorldBlockManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldLTManager import *  # noqa: F403 (it is fine)
from NtlOccluderManager import *  # noqa: F403 (it is fine)

from NtlPLDecal import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)

from NtlPLCollision import *  # noqa: F403 (it is fine)
from NtlPLRenderGeometry import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_iWorldBlockSize(0)
    ,m_iWorldBlockNum(0)
,m_iOldBlockIdx(-1)
,m_iNewBlockIdx(-1)
,m_fAnotherBlockVariationTime(RwRealMINVAL)
,m_pWorldFieldProp(None)
,m_pWorldBlockProp(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self, iWorldSize, iWorldBlockSize) -> None:
    NTL_SPROFILE("CNtlWorldBlockMananger::Init")

    m_iWorldBlockSize = iWorldBlockSize
    m_iWorldBlockNum = iWorldSize / iWorldBlockSize

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    NTL_ASSERT(m_iWorldBlockNum * m_iWorldBlockSize == iWorldSize, " BlockNum * BlockSize != WorldSize")
    # #endif

    m_pWorldFieldProp = NTL_NEW sNTL_FIELD_PROP [m_iWorldBlockNum * m_iWorldBlockNum]
    m_pWorldBlockProp = NTL_NEW sNTL_BLOCK_PROP [m_iWorldBlockNum * m_iWorldBlockNum]

    NTL_EPROFILE()

def Free(self) -> None:
    NTL_SPROFILE("CNtlWorldBlockMananger::Free")

    NTL_ARRAY_DELETE(m_pWorldBlockProp)
    NTL_ARRAY_DELETE(m_pWorldFieldProp)

    NTL_EPROFILE()

def Update(self, fElapsed, vPos, eDir) -> None:
    UpdateAnotherBlock(fElapsed, vPos, eDir)

def UpdateAnotherBlock(self, fElapsed, vPos, eDir) -> None:
    if m_fAnotherBlockVariationTime > 0.0:
        m_fAnotherBlockVariationTime -= fElapsed
        if m_fAnotherBlockVariationTime < 0.0:
            # Send MapName Message
            sNtlFieldProp: "sNTL_FIELD_PROP" = None
            GetAFieldProp(vPos, sNtlFieldProp)

            if not _stricmp(sNtlFieldProp._Name, "null") or not _stricmp(sNtlFieldProp._Name, ""):
                m_CurMapNameIdx = 0xffffffff
            else:
                CurTblIdx = TBLIDX(atoi(sNtlFieldProp._Name))

                if m_CurMapNameIdx == 0xffffffff:
                    m_CurMapNameIdx = CurTblIdx
                    CNtlPLEventGenerator.OnMapNameChange(m_CurMapNameIdx)
                else:
                    if m_CurMapNameIdx != CurTblIdx:
                        m_CurMapNameIdx = CurTblIdx
                        CNtlPLEventGenerator.OnMapNameChange(m_CurMapNameIdx)

            # Send Block Changed Message
            CNtlPLEventGenerator.IsAnotherBlockChanged(sNtlFieldProp)

            return

    iBlockIdx = GetBlockIdx(vPos)
    if iBlockIdx == -1:
        return

    m_iNewBlockIdx = iBlockIdx
    if m_iOldBlockIdx == m_iNewBlockIdx:
        return
    m_iOldBlockIdx = m_iNewBlockIdx

    SetAnotherBlock((eDir == eC or eDir == ePORTAL ? 0.0001 : dFIELD_EFFECT_SWITCHING_TIME))

    # Send Block Changed Message Without Delay
    NtlFieldProp: "sNTL_FIELD_PROP" = None
    GetAFieldProp(vPos, NtlFieldProp)
    CNtlPLEventGenerator.IsAnotherBlockChangedWithoutDelay(NtlFieldProp)

def IsBlockValid(self, vPos) -> "RwBool":
    if vPos.x <= dGET_WORLD_PARAM().WorldValueMax and vPos.z <= dGET_WORLD_PARAM().WorldValueMax and vPos.x >= dGET_WORLD_PARAM().WorldValueMin and vPos.z >= dGET_WORLD_PARAM().WorldValueMin:
        return True

    return False

def IsBlockValid(self, iIdx) -> "RwBool":
    if iIdx < 0 or iIdx > (m_iWorldBlockNum * m_iWorldBlockNum - 1):
        return False
    return True

def GetBlockIdx(self, vPos) -> "RwInt32":
    if not IsBlockValid(vPos):
        return -1

    RetIdx = CNtlMath.GetSafeIdx3D(vPos, dGET_WORLD_PARAM().WorldSizeHalf, m_iWorldBlockSize, m_iWorldBlockNum)

    # 	RwInt32 iWidthNum, iDepthNum;
    # 	RwReal fXBasedOn0 = (RwReal)((RwInt32)vPos.x + dGET_WORLD_PARAM()->WorldSizeHalf);
    # 	RwReal fZBasedOn0 = (RwReal)((RwInt32)vPos.z + dGET_WORLD_PARAM()->WorldSizeHalf);
    # 	iWidthNum = (RwInt32)(fXBasedOn0 / (RwReal)m_iWorldBlockSize);
    # 	iDepthNum = (RwInt32)(fZBasedOn0 / (RwReal)m_iWorldBlockSize);
    #
    # 	RwInt32 RetIdx = iWidthNum + (iDepthNum * m_iWorldBlockNum);

    if not IsBlockValid(RetIdx):
        return -1

    return RetIdx

def SetAnotherBlock(self, fVariationTime) -> None:
    m_fAnotherBlockVariationTime = fVariationTime

def GetAFieldProp(self, Pos, NtlFieldProp) -> "RwBool":
    iIdx = GetBlockIdx(Pos)
    if iIdx == -1:
        return False

    NtlFieldProp = m_pWorldFieldProp[iIdx]
    return True

def SetAFieldProp(self, Pos, NtlFieldProp, NtlFieldPropID) -> "RwBool":
    iIdx = GetBlockIdx(Pos)
    if iIdx == -1:
        return False

    match NtlFieldPropID:
        case eNFP_NAME:
            strcpy_s(m_pWorldFieldProp[iIdx]._Name, NtlFieldProp._Name)

            break
        case eNFP_BITPROP:
            #::CopyMemory(m_pWorldFieldProp[iIdx]._pBitProp, NtlFieldProp._pBitProp, sizeof(DWORD) * NumSectorTile);

            break
        case eNFP_FOG:
            m_pWorldFieldProp[iIdx]._FogColor.red = NtlFieldProp._FogColor.red
            m_pWorldFieldProp[iIdx]._FogColor.green = NtlFieldProp._FogColor.green
            m_pWorldFieldProp[iIdx]._FogColor.blue = NtlFieldProp._FogColor.blue
            m_pWorldFieldProp[iIdx]._FogCamPlane[0] = NtlFieldProp._FogCamPlane[0]
            m_pWorldFieldProp[iIdx]._FogCamPlane[1] = NtlFieldProp._FogCamPlane[1]

            break
        case eNFP_SKY:
            m_pWorldFieldProp[iIdx]._BaseSkyMode = NtlFieldProp._BaseSkyMode
            memcpy(m_pWorldFieldProp[iIdx]._RGBSkyColor[0], NtlFieldProp._RGBSkyColor[0], len(RwRGBA))
            memcpy(m_pWorldFieldProp[iIdx]._RGBSkyColor[1], NtlFieldProp._RGBSkyColor[1], len(RwRGBA))
            memcpy(m_pWorldFieldProp[iIdx]._RGBSkyColor[2], NtlFieldProp._RGBSkyColor[2], len(RwRGBA))

            m_pWorldFieldProp[iIdx]._NewSkyValue = NtlFieldProp._NewSkyValue  # new

            strcpy_s(m_pWorldFieldProp[iIdx]._BaseSkyTexName, NtlFieldProp._BaseSkyTexName)
            m_pWorldFieldProp[iIdx]._BaseSkySpeed = NtlFieldProp._BaseSkySpeed
            strcpy_s(m_pWorldFieldProp[iIdx]._BlendedTexName[0], NtlFieldProp._BlendedTexName[0])
            strcpy_s(m_pWorldFieldProp[iIdx]._BlendedTexName[1], NtlFieldProp._BlendedTexName[1])
            m_pWorldFieldProp[iIdx]._BlendedTexSpeed[0] = NtlFieldProp._BlendedTexSpeed[0]
            m_pWorldFieldProp[iIdx]._BlendedTexSpeed[1] = NtlFieldProp._BlendedTexSpeed[1]

            break
        case eNFP_LIGHT:
            .CopyMemory(m_pWorldFieldProp[iIdx]._ClrLightAmbient, NtlFieldProp._ClrLightAmbient, len(RwRGBAReal))

            for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
                .CopyMemory(m_pWorldFieldProp[iIdx]._ClrLightDirectional[i], NtlFieldProp._ClrLightDirectional[i], len(RwRGBAReal))
                .CopyMemory(m_pWorldFieldProp[iIdx]._AngLightDirectional[i], NtlFieldProp._AngLightDirectional[i], len(RwV3d))

            break
        case eNFP_SOUND:
            m_pWorldFieldProp[iIdx]._IdxBGMTbl = NtlFieldProp._IdxBGMTbl
            m_pWorldFieldProp[iIdx]._IdxEnvTbl = NtlFieldProp._IdxEnvTbl
            for i in range(0, 5):
                m_pWorldFieldProp[iIdx]._IdxShareTbl[i] = NtlFieldProp._IdxShareTbl[i]
            break

        case eNFP_BLOOM:
            m_pWorldFieldProp[iIdx]._MonoPower = NtlFieldProp._MonoPower

            break
        case eNFP_PLANET:
            m_pWorldFieldProp[iIdx]._NtlPlanet[0] = NtlFieldProp._NtlPlanet[0]
            m_pWorldFieldProp[iIdx]._NtlPlanet[1] = NtlFieldProp._NtlPlanet[1]
            m_pWorldFieldProp[iIdx]._NtlPlanet[2] = NtlFieldProp._NtlPlanet[2]

            break
        case eNFP_SPECULAR:
            m_pWorldFieldProp[iIdx]._NtlSpecular = NtlFieldProp._NtlSpecular

            break
        case eNFP_MATERIALPROP:
            #::CopyMemory(m_pWorldFieldProp[iIdx]._pMaterialProp, NtlFieldProp._pMaterialProp, sizeof(BYTE) * NumSectorTile);

            break
        case eNFP_FIELDCOLOR:
            m_pWorldFieldProp[iIdx]._FieldColor = NtlFieldProp._FieldColor

            break
        case eNFP_WEATHER:
            for i in range(0, 5):
                m_pWorldFieldProp[iIdx]._IdxWeather[i] = NtlFieldProp._IdxWeather[i]

            break
        case eNFP_FIELDHEATHAZE:
            m_pWorldFieldProp[iIdx]._NtlHeatHaze = NtlFieldProp._NtlHeatHaze

            break

    SaveProperty(iIdx)
    SetAnotherBlock()

    return True

def GetABlockProp(self, Pos, NtlBlockProp) -> "RwBool":
    iIdx = GetBlockIdx(Pos)
    if iIdx == -1:
        return False

    NtlBlockProp = m_pWorldBlockProp[iIdx]
    return True

def SetABlockProp(self, Pos, NtlBlockProp, NtlBlockPropID) -> "RwBool":
    iIdx = GetBlockIdx(Pos)
    if iIdx == -1:
        return False

    match NtlBlockPropID:
        case eNBP_GAMEPROP:
            m_pWorldBlockProp[iIdx]._GameProp = NtlBlockProp._GameProp

            break

    SaveProperty(iIdx)
    SetAnotherBlock()

    return True

def LoadProperty(self) -> "RwBool":
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)

    pFile = None
    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_TERRAIN:
        chPackPatch = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
        strcpy_s(chPackPatch, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "\\")
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "wfp")

        sPackFileData: "SPackResFileData" = None
        bPack = GetNtlResourcePackManager().LoadTerrain(chPackPatch, sPackFileData)
        if bPack:
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            pFile = GetNtlResourcePackManager().OpenEntryFile(sPackFileData)
    else:
        .fopen_s(pFile, "wfp", "rb")

    if pFile == None:
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return False

    for i in range(0, m_iWorldBlockNum * m_iWorldBlockNum):
        pFieldProp = &m_pWorldFieldProp[i]
        pBlockProp = &m_pWorldBlockProp[i]

        # 	GetNtlWorldFieldInfo()->FieldNameLoadFromFile(pFile, m_pNtlObjectProp);
        # 	//GetNtlWorldFieldInfo()->FieldBitPropLoadFromFile(pFile, m_pProp, iTileNumInField);
        # 	GetNtlWorldFieldInfo()->FieldFogLoadFromFile(pFile, m_pNtlObjectProp);
        # 	GetNtlWorldFieldInfo()->FieldSkyLoadFromFile(pFile, m_pNtlObjectProp);
        #GetNtlWorldFieldInfo()->FieldRealLightLoadFromFile(pFile, m_pNtlObjectProp);
        # 	GetNtlWorldFieldInfo()->FieldBGMLoadFromFile(pFile, m_pNtlObjectProp);
        # 	GetNtlWorldFieldInfo()->FieldBloomLoadFromFile(pFile, m_pNtlObjectProp);
        # 	GetNtlWorldFieldInfo()->FieldPlanetLoadFromFile(pFile, m_pNtlObjectProp);
        # 	GetNtlWorldFieldInfo()->FieldSpecularLoadFromFile(pFile, m_pNtlObjectProp);
        # 	//GetNtlWorldFieldInfo()->FieldWorldMaterialLoadFromFile(pFile, m_pProp, iTileNumInField);
        # 	GetNtlWorldFieldInfo()->FieldColorLoadFromFile(pFile, m_pNtlObjectProp);
        # 	GetNtlWorldFieldInfo()->FieldWeatherLoadFromFile(pFile, m_pNtlObjectProp);
        # 	GetNtlWorldFieldInfo()->FieldHeatHazeLoadFromFile(pFile, m_pNtlObjectProp);
        # FIELD PROPERTY :: 인도어에서는 TILE PROPERTY를 사용하지 않는다.
        fread(pFieldProp._Name, 64, 1, pFile)
        #fread(pFieldProp->_pBitProp, sizeof(DWORD) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
        fread(pFieldProp._FogColor, len(RwRGBA), 1, pFile)
        fread(pFieldProp._FogCamPlane[0], len(RwReal), 1, pFile)
        fread(pFieldProp._FogCamPlane[1], len(RwReal), 1, pFile)
        fread(pFieldProp._BaseSkyMode, len(RwInt32), 1, pFile)
        fread(pFieldProp._RGBSkyColor[0], len(RwRGBA), 1, pFile)
        fread(pFieldProp._RGBSkyColor[1], len(RwRGBA), 1, pFile)
        fread(pFieldProp._RGBSkyColor[2], len(RwRGBA), 1, pFile)

        fread(pFieldProp._NewSkyValue, len(RwReal), 1, pFile)

        fread(pFieldProp._BaseSkyTexName, len(RwChar) * 10, 1, pFile)
        fread(pFieldProp._BaseSkySpeed, len(RwReal), 1, pFile)
        fread(pFieldProp._BlendedTexName[0], len(RwChar) * 10, 1, pFile)
        fread(pFieldProp._BlendedTexName[1], len(RwChar) * 10, 1, pFile)
        fread(pFieldProp._BlendedTexSpeed[0], len(RwReal), 1, pFile)
        fread(pFieldProp._BlendedTexSpeed[1], len(RwReal), 1, pFile)
        fread(pFieldProp._ClrLightAmbient, len(RwRGBAReal), 1, pFile)

        for j in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
            fread(pFieldProp._ClrLightDirectional[j], len(RwRGBAReal), 1, pFile)
            fread(pFieldProp._AngLightDirectional[j], len(RwV3d), 1, pFile)
            #break;

        fread(pFieldProp._IdxBGMTbl, len(RwInt32), 1, pFile)
        fread(pFieldProp._IdxEnvTbl, len(RwInt32), 1, pFile)
        for j in range(0, 5):
            fread(pFieldProp._IdxShareTbl[j], len(RwInt32), 1, pFile)

        fread(pFieldProp._MonoPower, len(RwReal), 1, pFile)

        for j in range(0, dNTLPL_PLANET_MAX_CNT):
            fread(pFieldProp._NtlPlanet[j], len(sNTL_PLANET), 1, pFile)

        fread(pFieldProp._NtlSpecular, len(sNTL_SPECULAR), 1, pFile)
        #fread(pFieldProp->_pMaterialProp, sizeof(BYTE) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
        fread(pFieldProp._FieldColor, len(RwRGBA), 1, pFile)
        fread(pFieldProp._IdxWeather, len(RwInt32) * 5, 1, pFile)
        fread(pFieldProp._NtlHeatHaze, len(sNTL_HEATHAZE), 1, pFile)

        # BLOCK PROPERTY
        fread(pBlockProp._GameProp, len(RwUInt32), 1, pFile)

    .fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def SaveProperty(self) -> "RwBool":
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)

    pFile = None
    if .fopen_s(pFile, "wfp", "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << "wfp" << ")")
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return False

    for i in range(0, m_iWorldBlockNum * m_iWorldBlockNum):
        pFieldProp = &m_pWorldFieldProp[i]
        pBlockProp = &m_pWorldBlockProp[i]

        # 	GetNtlWorldFieldInfo()->FieldNameSaveIntoFile(pFile, pFieldProp);
        # 	//GetNtlWorldFieldInfo()->FieldBitPropSaveIntoFile(pFile, pFieldProp, iTileNumInField);
        # 	GetNtlWorldFieldInfo()->FieldFogSaveIntoFile(pFile, pFieldProp);
        # 	GetNtlWorldFieldInfo()->FieldSkySaveIntoFile(pFile, pFieldProp);
        # 	GetNtlWorldFieldInfo()->FieldRealLightSaveIntoFile(pFile, pFieldProp);
        # 	GetNtlWorldFieldInfo()->FieldBGMSaveIntoFile(pFile, pFieldProp);
        # 	GetNtlWorldFieldInfo()->FieldBloomSaveIntoFile(pFile, pFieldProp);
        # 	GetNtlWorldFieldInfo()->FieldPlanetSaveIntoFile(pFile, pFieldProp);
        # 	GetNtlWorldFieldInfo()->FieldSpecularSaveIntoFile(pFile, pFieldProp);
        # 	//GetNtlWorldFieldInfo()->FieldWorldMaterialSaveIntoFile(pFile, pFieldProp, iTileNumInField);
        # 	GetNtlWorldFieldInfo()->FieldColorSaveIntoFile(pFile, pFieldProp);
        # 	GetNtlWorldFieldInfo()->FieldWeatherSaveIntoFile(pFile, pFieldProp);
        # 	GetNtlWorldFieldInfo()->FieldHeatHazeSaveIntoFile(pFile, pFieldProp);
        # FIELD PROPERTY :: 인도어에서는 TILE PROPERTY를 사용하지 않는다.
        fwrite(pFieldProp._Name, 64, 1, pFile)
        #fwrite(pFieldProp->_pBitProp, sizeof(DWORD) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
        fwrite(pFieldProp._FogColor, len(RwRGBA), 1, pFile)
        fwrite(pFieldProp._FogCamPlane[0], len(RwReal), 1, pFile)
        fwrite(pFieldProp._FogCamPlane[1], len(RwReal), 1, pFile)
        fwrite(pFieldProp._BaseSkyMode, len(RwInt32), 1, pFile)
        fwrite(pFieldProp._RGBSkyColor[0], len(RwRGBA), 1, pFile)
        fwrite(pFieldProp._RGBSkyColor[1], len(RwRGBA), 1, pFile)
        fwrite(pFieldProp._RGBSkyColor[2], len(RwRGBA), 1, pFile)

        fwrite(pFieldProp._NewSkyValue, len(RwReal), 1, pFile)

        fwrite(pFieldProp._BaseSkyTexName, len(RwChar) * 10, 1, pFile)
        fwrite(pFieldProp._BaseSkySpeed, len(RwReal), 1, pFile)
        fwrite(pFieldProp._BlendedTexName[0], len(RwChar) * 10, 1, pFile)
        fwrite(pFieldProp._BlendedTexName[1], len(RwChar) * 10, 1, pFile)
        fwrite(pFieldProp._BlendedTexSpeed[0], len(RwReal), 1, pFile)
        fwrite(pFieldProp._BlendedTexSpeed[1], len(RwReal), 1, pFile)
        fwrite(pFieldProp._ClrLightAmbient, len(RwRGBAReal), 1, pFile)

        for j in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
            fwrite(pFieldProp._ClrLightDirectional[j], len(RwRGBAReal), 1, pFile)
            fwrite(pFieldProp._AngLightDirectional[j], len(RwV3d), 1, pFile)

        fwrite(pFieldProp._IdxBGMTbl, len(RwInt32), 1, pFile)
        fwrite(pFieldProp._IdxEnvTbl, len(RwInt32), 1, pFile)
        for j in range(0, 5):
            fwrite(pFieldProp._IdxShareTbl[j], len(RwInt32), 1, pFile)

        fwrite(pFieldProp._MonoPower, len(RwReal), 1, pFile)

        for j in range(0, dNTLPL_PLANET_MAX_CNT):
            fwrite(pFieldProp._NtlPlanet[j], len(sNTL_PLANET), 1, pFile)

        fwrite(pFieldProp._NtlSpecular, len(sNTL_SPECULAR), 1, pFile)
        #fwrite(pFieldProp->_pMaterialProp, sizeof(BYTE) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
        fwrite(pFieldProp._FieldColor, len(RwRGBA), 1, pFile)
        fwrite(pFieldProp._IdxWeather, len(RwInt32) * 5, 1, pFile)
        fwrite(pFieldProp._NtlHeatHaze, len(sNTL_HEATHAZE), 1, pFile)

        # BLOCK PROPERTY
        fwrite(pBlockProp._GameProp, len(RwUInt32), 1, pFile)

    .fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def SaveProperty(self, iBlockIdx) -> "RwBool":
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)

    pFile = None
    if .fopen_s(pFile, "wfp", "rb+") != 0:
        DBO_TRACE(False, "file open failed. (" << "wfp" << ")")
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        return False

    pFieldProp = &m_pWorldFieldProp[iBlockIdx]
    pBlockProp = &m_pWorldBlockProp[iBlockIdx]

    #for (int i = 0; i < iBlockIdx; ++i)
    #{
    # fieldprop
    #	GetNtlWorldFieldInfo()->FieldNameSkipToFile(pFile, m_pNtlObjectProp);
    # 	//GetNtlWorldFieldInfo()->FieldBitPropSkipToFile(pFile, m_pNtlObjectProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldFogSkipToFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldSkySkipToFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldRealLightSkipToFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldBGMSkipToFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldBloomSkipToFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldPlanetSkipToFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldSpecularSkipToFile(pFile, m_pNtlObjectProp);
    # 	//GetNtlWorldFieldInfo()->FieldWorldMaterialSkipToFile(pFile, m_pNtlObjectProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldColorSkipToFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldWeatherSkipToFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldHeatHazeSkipToFile(pFile, m_pNtlObjectProp);

    # blockprop
    # fseek(pFile, sizeof(RwUInt32), SEEK_CUR);
    #}



    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
    len(RwReal) +  # new unknown sky value
    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5) +  # FIELDPROP
    len(RwUInt32)  # BLOCKBROP;

    .fseek(pFile, iPropertyRange * iBlockIdx, SEEK_CUR)

    # FIELD PROPERTY :: 인도어에서는 TILE PROPERTY를 사용하지 않는다.
    # 	GetNtlWorldFieldInfo()->FieldNameSaveIntoFile(pFile, pFieldProp);
    # 	//GetNtlWorldFieldInfo()->FieldBitPropSaveIntoFile(pFile, pFieldProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldFogSaveIntoFile(pFile, pFieldProp);
    # 	GetNtlWorldFieldInfo()->FieldSkySaveIntoFile(pFile, pFieldProp);
    # 	GetNtlWorldFieldInfo()->FieldRealLightSaveIntoFile(pFile, pFieldProp);
    # 	GetNtlWorldFieldInfo()->FieldBGMSaveIntoFile(pFile, pFieldProp);
    # 	GetNtlWorldFieldInfo()->FieldBloomSaveIntoFile(pFile, pFieldProp);
    # 	GetNtlWorldFieldInfo()->FieldPlanetSaveIntoFile(pFile, pFieldProp);
    # 	GetNtlWorldFieldInfo()->FieldSpecularSaveIntoFile(pFile, pFieldProp);
    # 	//GetNtlWorldFieldInfo()->FieldWorldMaterialSaveIntoFile(pFile, pFieldProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldColorSaveIntoFile(pFile, pFieldProp);
    # 	GetNtlWorldFieldInfo()->FieldWeatherSaveIntoFile(pFile, pFieldProp);
    # 	GetNtlWorldFieldInfo()->FieldHeatHazeSaveIntoFile(pFile, pFieldProp);
    fwrite(pFieldProp._Name, 64, 1, pFile)
    #fwrite(pFieldProp->_pBitProp, sizeof(DWORD) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
    fwrite(pFieldProp._FogColor, len(RwRGBA), 1, pFile)
    fwrite(pFieldProp._FogCamPlane[0], len(RwReal), 1, pFile)
    fwrite(pFieldProp._FogCamPlane[1], len(RwReal), 1, pFile)
    fwrite(pFieldProp._BaseSkyMode, len(RwInt32), 1, pFile)
    fwrite(pFieldProp._RGBSkyColor[0], len(RwRGBA), 1, pFile)
    fwrite(pFieldProp._RGBSkyColor[1], len(RwRGBA), 1, pFile)
    fwrite(pFieldProp._RGBSkyColor[2], len(RwRGBA), 1, pFile)

    fwrite(pFieldProp._NewSkyValue, len(RwReal), 1, pFile)

    fwrite(pFieldProp._BaseSkyTexName, len(RwChar) * 10, 1, pFile)
    fwrite(pFieldProp._BaseSkySpeed, len(RwReal), 1, pFile)
    fwrite(pFieldProp._BlendedTexName[0], len(RwChar) * 10, 1, pFile)
    fwrite(pFieldProp._BlendedTexName[1], len(RwChar) * 10, 1, pFile)
    fwrite(pFieldProp._BlendedTexSpeed[0], len(RwReal), 1, pFile)
    fwrite(pFieldProp._BlendedTexSpeed[1], len(RwReal), 1, pFile)
    fwrite(pFieldProp._ClrLightAmbient, len(RwRGBAReal), 1, pFile)

    for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
        fwrite(pFieldProp._ClrLightDirectional[i], len(RwRGBAReal), 1, pFile)
        fwrite(pFieldProp._AngLightDirectional[i], len(RwV3d), 1, pFile)

    fwrite(pFieldProp._IdxBGMTbl, len(RwInt32), 1, pFile)
    fwrite(pFieldProp._IdxEnvTbl, len(RwInt32), 1, pFile)
    for i in range(0, 5):
        fwrite(pFieldProp._IdxShareTbl[i], len(RwInt32), 1, pFile)

    fwrite(pFieldProp._MonoPower, len(RwReal), 1, pFile)

    for i in range(0, dNTLPL_PLANET_MAX_CNT):
        fwrite(pFieldProp._NtlPlanet[i], len(sNTL_PLANET), 1, pFile)

    fwrite(pFieldProp._NtlSpecular, len(sNTL_SPECULAR), 1, pFile)
    #fwrite(pFieldProp->_pMaterialProp, sizeof(BYTE) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
    fwrite(pFieldProp._FieldColor, len(RwRGBA), 1, pFile)
    fwrite(pFieldProp._IdxWeather, len(RwInt32) * 5, 1, pFile)
    fwrite(pFieldProp._NtlHeatHaze, len(sNTL_HEATHAZE), 1, pFile)

    # BLOCK PROPERTY
    fwrite(pBlockProp._GameProp, len(RwUInt32), 1, pFile)

    .fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def NtlBlockBBoxGetY(pIntersection, pRpWorldSector, pRpCollisionTriangle, fRatio, pData) -> "RpCollisionTriangle":
    pBBoxBlock = pData

    for i in range(0, 3):
        if pRpCollisionTriangle.vertices[i].y < pBBoxBlock.inf.y:
            pBBoxBlock.inf.y = pRpCollisionTriangle.vertices[i].y
        if pRpCollisionTriangle.vertices[i].y > pBBoxBlock.sup.y:
            pBBoxBlock.sup.y = pRpCollisionTriangle.vertices[i].y
    return pRpCollisionTriangle

def GenBlockBBox(self, iBlockIdx) -> "RwBool":
    pBBoxWorld = RpWorldGetBBox(CNtlPLGlobal.m_pRpWorld)
    pBBoxBlock = &m_pWorldBlockProp[iBlockIdx]._BBox
    pBBoxBlock.inf.x = RwReal((iBlockIdx % dGET_WORLD_PARAM().WorldBlockNum) * dGET_WORLD_PARAM().WorldBlockSize - dGET_WORLD_PARAM().WorldSizeHalf)
    pBBoxBlock.inf.y = pBBoxWorld.inf.y
    pBBoxBlock.inf.z = RwReal((iBlockIdx / dGET_WORLD_PARAM().WorldBlockNum) * dGET_WORLD_PARAM().WorldBlockSize - dGET_WORLD_PARAM().WorldSizeHalf)

    pBBoxBlock.sup.x = pBBoxBlock.inf.x + dGET_WORLD_PARAM().WorldBlockSize
    pBBoxBlock.sup.y = pBBoxWorld.sup.y
    pBBoxBlock.sup.z = pBBoxBlock.inf.z + dGET_WORLD_PARAM().WorldBlockSize

    intersection: "RpIntersection" = None
    intersection.type = rpINTERSECTBOX
    intersection.t.box = *pBBoxBlock

    pBBoxBlock.inf.y = RwRealMAXVAL
    pBBoxBlock.sup.y = RwRealMINVAL
    if RpCollisionWorldForAllIntersections(CNtlPLGlobal.m_pRpWorld, intersection, NtlBlockBBoxGetY, pBBoxBlock):
        return True
    return False
