# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldField.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldField.cpp` (487 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
#  ntlworldfield.cpp
#
#  copyright (c) 2005 ntl Ltd.
#
#  author : woody1019
#
#  purpose : manage field
#
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# headers
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldfieldinfo import *  # noqa: F403 (it is fine)
from NtlWorldfield import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLSky import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CNtlWorldField :
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_pProp = None

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ~CNtlWorldField :
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __del__(self):
    Free()

def Init(self, Pos) -> None:
    NTL_FUNCTION("CNtlWorldField::Init")

    m_SPos = Pos

    SetTexAttrDefault()

    NTL_RETURNVOID()

def SetTexAttrDefault(self) -> "VOID":
    .ZeroMemory(m_TexAttr, len(sCUR_FIELD_TEX_INFO))
    .sprintf_s(m_TexAttr.BLT.StrName, dGET_WORLD_PARAM().WorldTexAddr, "NTL")
    .sprintf_s(m_TexAttr.DLT[0].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    .sprintf_s(m_TexAttr.DLT[1].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    .sprintf_s(m_TexAttr.DLT[2].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    .sprintf_s(m_TexAttr.DLT[3].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    .sprintf_s(m_TexAttr.DLT[4].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    m_TexAttr.BLT.AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[0].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[1].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[2].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[3].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[4].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr

def CreateFieldInMemory(self, FieldIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldField::CreateFieldInMemory")

    m_pProp = NTL_NEW sNTL_FIELD_PROP

    NTL_RETURN(True)

def CreateFieldFromFile(self, FieldIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldField::CreateFieldFromFile")

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")

    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

    pFile = None

    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_TERRAIN:
        chPackPatch = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
        strcpy_s(chPackPatch, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "\\")
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "fields")
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "\\")
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "\\")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfpf%d", FieldIdx)

        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

        sPackFileData: "SPackResFileData" = None
        bPack = GetNtlResourcePackManager().LoadTerrain(chPackPatch, sPackFileData)
        if bPack:
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            pFile = GetNtlResourcePackManager().OpenEntryFile(sPackFileData)
    else:
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfpf%d", FieldIdx)

        .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    if pFile == None:
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        NTL_RETURN(False)
    else:
        m_pProp = NTL_NEW sNTL_FIELD_PROP

        iTileNumInField = (dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldFieldSectorNum) * (dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldFieldSectorNum)

        GetNtlWorldFieldInfo().FieldNameLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldBitPropLoadFromFile(pFile, m_pProp, iTileNumInField)
        GetNtlWorldFieldInfo().FieldFogLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldSkyLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldRealLightLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldBGMLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldBloomLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldPlanetLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldSpecularLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldWorldMaterialLoadFromFile(pFile, m_pProp, iTileNumInField)
        GetNtlWorldFieldInfo().FieldColorLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldWeatherLoadFromFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldHeatHazeLoadFromFile(pFile, m_pProp)

        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    NTL_RETURN(True)

def DeleteFieldInMemory(self, FieldIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldField::DeleteFieldInMemory")

    SetTexAttrDefault()

    NTL_DELETE(m_pProp)

    NTL_RETURN(True)

def DeleteFieldIntoFile(self, FieldIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldField::DeleteFieldIntoFile")

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")

    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

    pFile = None
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfpf%d", FieldIdx)
    if .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        NTL_RETURN(False)
    else:
        iTileNumInField = (dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldFieldSectorNum) * (dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldFieldSectorNum)

        GetNtlWorldFieldInfo().FieldNameSaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldBitPropSaveIntoFile(pFile, m_pProp, iTileNumInField)
        GetNtlWorldFieldInfo().FieldFogSaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldSkySaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldRealLightSaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldBGMSaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldBloomSaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldPlanetSaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldSpecularSaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldWorldMaterialSaveIntoFile(pFile, m_pProp, iTileNumInField)
        GetNtlWorldFieldInfo().FieldColorSaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldWeatherSaveIntoFile(pFile, m_pProp)
        GetNtlWorldFieldInfo().FieldHeatHazeSaveIntoFile(pFile, m_pProp)

        .fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    NTL_RETURN(True)

def Free(self) -> None:
    NTL_FUNCTION("CNtlWorldField::Free")

    NTL_RETURNVOID()

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CNtlWorldField :
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_pProp = None

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ~CNtlWorldField :
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __del__(self):
    Free()

def Init(self, Pos) -> None:
    NTL_FUNCTION("CNtlWorldField::Init")

    m_SPos = Pos

    SetTexAttrDefault()

    NTL_RETURNVOID()

def SetTexAttrDefault(self) -> "VOID":
    .ZeroMemory(m_TexAttr, len(sCUR_FIELD_TEX_INFO))
    .sprintf_s(m_TexAttr.BLT.StrName, dGET_WORLD_PARAM().WorldTexAddr, "NTL")
    .sprintf_s(m_TexAttr.DLT[0].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    .sprintf_s(m_TexAttr.DLT[1].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    .sprintf_s(m_TexAttr.DLT[2].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    .sprintf_s(m_TexAttr.DLT[3].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    .sprintf_s(m_TexAttr.DLT[4].StrName, dGET_WORLD_PARAM().WorldTexAddr, "not registered")
    m_TexAttr.BLT.AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[0].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[1].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[2].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[3].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr
    m_TexAttr.DLT[4].AngTexAdd = dGET_WORLD_PARAM().WorldTexAddr

def CreateFieldInMemory(self, FieldIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldField::CreateFieldInMemory")

    m_pProp = NTL_NEW sNTL_FIELD_PROP

    NTL_RETURN(True)

def CreateFieldFromFile(self, FieldIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldField::CreateFieldFromFile")

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")

    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

    pFile = None

    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_TERRAIN:
        chPackPatch = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
        strcpy_s(chPackPatch, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "\\")
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "fields")
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "\\")
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)
        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, "\\")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfpf%d", FieldIdx)

        strcat_s(chPackPatch, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

        sPackFileData: "SPackResFileData" = None
        bPack = GetNtlResourcePackManager().LoadTerrain(chPackPatch, sPackFileData)
        if bPack:
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            pFile = GetNtlResourcePackManager().OpenEntryFile(sPackFileData)
    else:
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfpf%d", FieldIdx)

        .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    if pFile == None:
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        NTL_RETURN(False)
    else:
        #
        # WorldFileFormat - FieldProperty
        # Field Property를 File로부터 Load 하는 부분 이다.

        m_pProp = NTL_NEW sNTL_FIELD_PROP

        fread(m_pProp._Name, 64, 1, pFile)
        fread(m_pProp._pBitProp, len(DWORD) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2), 1, pFile)
        fread(m_pProp._FogColor, len(RwRGBA), 1, pFile)
        fread(m_pProp._FogCamPlane[0], len(RwReal), 1, pFile)
        fread(m_pProp._FogCamPlane[1], len(RwReal), 1, pFile)
        fread(m_pProp._BaseSkyMode, len(RwInt32), 1, pFile)
        fread(m_pProp._RGBSkyColor[0], len(RwRGBA), 1, pFile)
        fread(m_pProp._RGBSkyColor[1], len(RwRGBA), 1, pFile)
        fread(m_pProp._RGBSkyColor[2], len(RwRGBA), 1, pFile)
        fread(m_pProp._BaseSkyTexName, len(RwChar) * 10, 1, pFile)
        fread(m_pProp._BaseSkySpeed, len(RwReal), 1, pFile)
        fread(m_pProp._BlendedTexName[0], len(RwChar) * 10, 1, pFile)
        fread(m_pProp._BlendedTexName[1], len(RwChar) * 10, 1, pFile)
        fread(m_pProp._BlendedTexSpeed[0], len(RwReal), 1, pFile)
        fread(m_pProp._BlendedTexSpeed[1], len(RwReal), 1, pFile)
        fread(m_pProp._ClrLightAmbient, len(RwRGBAReal), 1, pFile)

        for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
            fread(m_pProp._ClrLightDirectional[i], len(RwRGBAReal), 1, pFile)
            fread(m_pProp._AngLightDirectional[i], len(RwV3d), 1, pFile)
            if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
                fseek(pFile, len(RwRGBAReal), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)
                fseek(pFile, len(RwRGBAReal), SEEK_CUR)
                fseek(pFile, len(RwV3d), SEEK_CUR)
                break

        fread(m_pProp._IdxBGMTbl, len(RwInt32), 1, pFile)
        fread(m_pProp._IdxEnvTbl, len(RwInt32), 1, pFile)
        for i in range(0, 5):
            fread(m_pProp._IdxShareTbl[i], len(RwInt32), 1, pFile)

        fread(m_pProp._MonoPower, len(RwReal), 1, pFile)

        for i in range(0, dNTLPL_PLANET_MAX_CNT):
            fread(m_pProp._NtlPlanet[i], len(sNTL_PLANET), 1, pFile)

        fread(m_pProp._NtlSpecular, len(sNTL_SPECULAR), 1, pFile)
        fread(m_pProp._pMaterialProp, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2), 1, pFile)
        fread(m_pProp._FieldColor, len(RwRGBA), 1, pFile)
        fread(m_pProp._IdxWeather, len(RwInt32) * 5, 1, pFile)
        fread(m_pProp._NtlHeatHaze, len(sNTL_HEATHAZE), 1, pFile)

        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    NTL_RETURN(True)

def DeleteFieldInMemory(self, FieldIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldField::DeleteFieldInMemory")

    SetTexAttrDefault()

    NTL_DELETE(m_pProp)

    NTL_RETURN(True)

def DeleteFieldIntoFile(self, FieldIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldField::DeleteFieldIntoFile")

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")

    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

    pFile = None
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfpf%d", FieldIdx)
    if .fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
        NTL_RETURN(False)
    else:
        #
        # WorldFileFormat - FieldProperty
        # Field Property를 File로 Save 하는 부분 이다.
        fwrite(m_pProp._Name, 64, 1, pFile)
        fwrite(m_pProp._pBitProp, len(DWORD) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2), 1, pFile)
        fwrite(m_pProp._FogColor, len(RwRGBA), 1, pFile)
        fwrite(m_pProp._FogCamPlane[0], len(RwReal), 1, pFile)
        fwrite(m_pProp._FogCamPlane[1], len(RwReal), 1, pFile)
        fwrite(m_pProp._BaseSkyMode, len(RwInt32), 1, pFile)
        fwrite(m_pProp._RGBSkyColor[0], len(RwRGBA), 1, pFile)
        fwrite(m_pProp._RGBSkyColor[1], len(RwRGBA), 1, pFile)
        fwrite(m_pProp._RGBSkyColor[2], len(RwRGBA), 1, pFile)
        fwrite(m_pProp._BaseSkyTexName, len(RwChar) * 10, 1, pFile)
        fwrite(m_pProp._BaseSkySpeed, len(RwReal), 1, pFile)
        fwrite(m_pProp._BlendedTexName[0], len(RwChar) * 10, 1, pFile)
        fwrite(m_pProp._BlendedTexName[1], len(RwChar) * 10, 1, pFile)
        fwrite(m_pProp._BlendedTexSpeed[0], len(RwReal), 1, pFile)
        fwrite(m_pProp._BlendedTexSpeed[1], len(RwReal), 1, pFile)
        fwrite(m_pProp._ClrLightAmbient, len(RwRGBAReal), 1, pFile)

        for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
            fwrite(m_pProp._ClrLightDirectional[i], len(RwRGBAReal), 1, pFile)
            fwrite(m_pProp._AngLightDirectional[i], len(RwV3d), 1, pFile)

        fwrite(m_pProp._IdxBGMTbl, len(RwInt32), 1, pFile)
        fwrite(m_pProp._IdxEnvTbl, len(RwInt32), 1, pFile)
        for i in range(0, 5):
            fwrite(m_pProp._IdxShareTbl[i], len(RwInt32), 1, pFile)

        fwrite(m_pProp._MonoPower, len(RwReal), 1, pFile)

        for i in range(0, dNTLPL_PLANET_MAX_CNT):
            fwrite(m_pProp._NtlPlanet[i], len(sNTL_PLANET), 1, pFile)

        fwrite(m_pProp._NtlSpecular, len(sNTL_SPECULAR), 1, pFile)
        fwrite(m_pProp._pMaterialProp, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2), 1, pFile)
        fwrite(m_pProp._FieldColor, len(RwRGBA), 1, pFile)
        fwrite(m_pProp._IdxWeather, len(RwInt32) * 5, 1, pFile)
        fwrite(m_pProp._NtlHeatHaze, len(sNTL_HEATHAZE), 1, pFile)

        .fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    NTL_RETURN(True)

def Free(self) -> None:
    NTL_FUNCTION("CNtlWorldField::Free")

    NTL_RETURNVOID()

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
