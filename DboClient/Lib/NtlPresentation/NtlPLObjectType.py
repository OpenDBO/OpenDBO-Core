# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLObjectType.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLObjectType.cpp` (483 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

from NtlPLWorldState import *  # noqa: F403 (it is fine)

from NtlPLPlanet import *  # noqa: F403 (it is fine)
from NtlPLObjectType import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RWWorld import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pPLObject(NULL)

def __del__(self):
    m_pPLObject = None

def Create(self, pPLObject) -> None:
    m_pPLObject = CNtlPLObject(pPLObject)

def Destroy(self) -> None:
    m_pPLObject = None

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def LoadFromFile(self, pFile) -> "RwBool":
    return True

def SaveIntoFile(self, pFile) -> "RwBool":
    return True

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pNtlObjectProp(NULL)
    ,m_fObjectPropVariationRestTime(dMINI_INDOOR_EFFECT_SWITCHING_TIME)

def __del__(self):
    NTL_DELETE(m_pNtlObjectProp)

def Create(self, pPLObject) -> None:
    CNtlPLObjectType.Create(pPLObject)

    if m_pNtlObjectProp == None:
        m_pNtlObjectProp = NTL_NEW sNTL_OBJECT_PROP(False)

def Destroy(self) -> None:
    NTL_DELETE(m_pNtlObjectProp)

    CNtlPLObjectType.Destroy()

def Update(self, fElapsed) -> None:
    if not m_pNtlObjectProp or CNtlPLWorldState.GetActiveMiniIndoor() != m_pPLObject:
        m_fObjectPropVariationRestTime = dMINI_INDOOR_EFFECT_SWITCHING_TIME

        return

    # WorldState에서 한번 처리 해도 될 것 같다.
    if m_fObjectPropVariationRestTime == dMINI_INDOOR_EFFECT_SWITCHING_TIME:
        # send change world space without delay
        CNtlPLEventGenerator.IsAnotherObjectChangedWithoutDelay(m_pNtlObjectProp)

    if m_fObjectPropVariationRestTime > 0.0:
        m_fObjectPropVariationRestTime -= fElapsed
        if m_fObjectPropVariationRestTime < 0.0:
            # send change world space with delay
            CNtlPLEventGenerator.IsAnotherObjectChanged(m_pNtlObjectProp)

def SetObjectProperty(self, sNtlFieldProp, eNtlFieldPropID) -> None:
    match eNtlFieldPropID:
        case eNFP_NAME:
            strcpy_s(m_pNtlObjectProp._Name, sNtlFieldProp._Name)

            break
        case eNFP_BITPROP:
            break
        case eNFP_FOG:
            m_pNtlObjectProp._FogColor.red = sNtlFieldProp._FogColor.red
            m_pNtlObjectProp._FogColor.green = sNtlFieldProp._FogColor.green
            m_pNtlObjectProp._FogColor.blue = sNtlFieldProp._FogColor.blue
            m_pNtlObjectProp._FogCamPlane[0] = sNtlFieldProp._FogCamPlane[0]
            m_pNtlObjectProp._FogCamPlane[1] = sNtlFieldProp._FogCamPlane[1]

            break
        case eNFP_SKY:
            m_pNtlObjectProp._BaseSkyMode = sNtlFieldProp._BaseSkyMode
            memcpy(m_pNtlObjectProp._RGBSkyColor[0], sNtlFieldProp._RGBSkyColor[0], len(RwRGBA))
            memcpy(m_pNtlObjectProp._RGBSkyColor[1], sNtlFieldProp._RGBSkyColor[1], len(RwRGBA))
            memcpy(m_pNtlObjectProp._RGBSkyColor[2], sNtlFieldProp._RGBSkyColor[2], len(RwRGBA))

            m_pNtlObjectProp._NewSkyValue = sNtlFieldProp._NewSkyValue  # new

            strcpy_s(m_pNtlObjectProp._BaseSkyTexName, sNtlFieldProp._BaseSkyTexName)
            m_pNtlObjectProp._BaseSkySpeed = sNtlFieldProp._BaseSkySpeed
            strcpy_s(m_pNtlObjectProp._BlendedTexName[0], sNtlFieldProp._BlendedTexName[0])
            strcpy_s(m_pNtlObjectProp._BlendedTexName[1], sNtlFieldProp._BlendedTexName[1])
            m_pNtlObjectProp._BlendedTexSpeed[0] = sNtlFieldProp._BlendedTexSpeed[0]
            m_pNtlObjectProp._BlendedTexSpeed[1] = sNtlFieldProp._BlendedTexSpeed[1]

            break
        case eNFP_LIGHT:
            .CopyMemory(m_pNtlObjectProp._ClrLightAmbient, sNtlFieldProp._ClrLightAmbient, len(RwRGBAReal))
            for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
                .CopyMemory(m_pNtlObjectProp._ClrLightDirectional[i], sNtlFieldProp._ClrLightDirectional[i], len(RwRGBAReal))
                .CopyMemory(m_pNtlObjectProp._AngLightDirectional[i], sNtlFieldProp._AngLightDirectional[i], len(RwV3d))
            break
        case eNFP_SOUND:
            m_pNtlObjectProp._IdxBGMTbl = sNtlFieldProp._IdxBGMTbl
            m_pNtlObjectProp._IdxEnvTbl = sNtlFieldProp._IdxEnvTbl
            for i in range(0, 5):
                m_pNtlObjectProp._IdxShareTbl[i] = sNtlFieldProp._IdxEnvTbl
            break

        case eNFP_BLOOM:
            m_pNtlObjectProp._MonoPower = sNtlFieldProp._MonoPower

            break
        case eNFP_PLANET:
            m_pNtlObjectProp._NtlPlanet[0] = sNtlFieldProp._NtlPlanet[0]
            m_pNtlObjectProp._NtlPlanet[1] = sNtlFieldProp._NtlPlanet[1]
            m_pNtlObjectProp._NtlPlanet[2] = sNtlFieldProp._NtlPlanet[2]

            break
        case eNFP_SPECULAR:
            m_pNtlObjectProp._NtlSpecular = sNtlFieldProp._NtlSpecular

            break
        case eNFP_MATERIALPROP:
            break
        case eNFP_FIELDCOLOR:
            m_pNtlObjectProp._FieldColor = sNtlFieldProp._FieldColor

            break
        case eNFP_WEATHER:
            for i in range(0, 5):
                m_pNtlObjectProp._IdxWeather[i] = sNtlFieldProp._IdxWeather[i]

            break
        case eNFP_FIELDHEATHAZE:
            m_pNtlObjectProp._NtlHeatHaze = sNtlFieldProp._NtlHeatHaze

            break

    CNtlPLWorldState.InitSpace()

def SetObjectProperty(self, sNtlFieldProp) -> "RwBool":
    if m_pNtlObjectProp:
        *m_pNtlObjectProp = sNtlFieldProp

        return True
    return False

def GetObjectProperty(self, sNtlFieldProp) -> "RwBool":
    if m_pNtlObjectProp:
        sNtlFieldProp = *m_pNtlObjectProp

        return True
    return False

def LoadFromFile(self, pFile) -> "RwBool":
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

    fread(m_pNtlObjectProp._Name, 64, 1, pFile)
    #fread(pFieldProp->_pBitProp, sizeof(DWORD) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
    fread(m_pNtlObjectProp._FogColor, len(RwRGBA), 1, pFile)
    fread(m_pNtlObjectProp._FogCamPlane[0], len(RwReal), 1, pFile)
    fread(m_pNtlObjectProp._FogCamPlane[1], len(RwReal), 1, pFile)
    fread(m_pNtlObjectProp._BaseSkyMode, len(RwInt32), 1, pFile)
    fread(m_pNtlObjectProp._RGBSkyColor[0], len(RwRGBA), 1, pFile)
    fread(m_pNtlObjectProp._RGBSkyColor[1], len(RwRGBA), 1, pFile)
    fread(m_pNtlObjectProp._RGBSkyColor[2], len(RwRGBA), 1, pFile)

    fread(m_pNtlObjectProp._NewSkyValue, len(RwReal), 1, pFile)

    fread(m_pNtlObjectProp._BaseSkyTexName, len(RwChar) * 10, 1, pFile)
    fread(m_pNtlObjectProp._BaseSkySpeed, len(RwReal), 1, pFile)
    fread(m_pNtlObjectProp._BlendedTexName[0], len(RwChar) * 10, 1, pFile)
    fread(m_pNtlObjectProp._BlendedTexName[1], len(RwChar) * 10, 1, pFile)
    fread(m_pNtlObjectProp._BlendedTexSpeed[0], len(RwReal), 1, pFile)
    fread(m_pNtlObjectProp._BlendedTexSpeed[1], len(RwReal), 1, pFile)
    fread(m_pNtlObjectProp._ClrLightAmbient, len(RwRGBAReal), 1, pFile)

    for j in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
        fread(m_pNtlObjectProp._ClrLightDirectional[j], len(RwRGBAReal), 1, pFile)
        fread(m_pNtlObjectProp._AngLightDirectional[j], len(RwV3d), 1, pFile)
        #break;

    fread(m_pNtlObjectProp._IdxBGMTbl, len(RwInt32), 1, pFile)
    fread(m_pNtlObjectProp._IdxEnvTbl, len(RwInt32), 1, pFile)
    for j in range(0, 5):
        fread(m_pNtlObjectProp._IdxShareTbl[j], len(RwInt32), 1, pFile)

    fread(m_pNtlObjectProp._MonoPower, len(RwReal), 1, pFile)

    for j in range(0, dNTLPL_PLANET_MAX_CNT):
        fread(m_pNtlObjectProp._NtlPlanet[j], len(sNTL_PLANET), 1, pFile)

    fread(m_pNtlObjectProp._NtlSpecular, len(sNTL_SPECULAR), 1, pFile)
    #fread(pFieldProp->_pMaterialProp, sizeof(BYTE) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
    fread(m_pNtlObjectProp._FieldColor, len(RwRGBA), 1, pFile)
    fread(m_pNtlObjectProp._IdxWeather, len(RwInt32) * 5, 1, pFile)
    fread(m_pNtlObjectProp._NtlHeatHaze, len(sNTL_HEATHAZE), 1, pFile)

    return True

def SaveIntoFile(self, pFile) -> "RwBool":
    # 	GetNtlWorldFieldInfo()->FieldNameSaveIntoFile(pFile, m_pNtlObjectProp);
    # 	//GetNtlWorldFieldInfo()->FieldBitPropSaveIntoFile(pFile, m_pNtlObjectProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldFogSaveIntoFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldSkySaveIntoFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldRealLightSaveIntoFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldBGMSaveIntoFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldBloomSaveIntoFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldPlanetSaveIntoFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldSpecularSaveIntoFile(pFile, m_pNtlObjectProp);
    # 	//GetNtlWorldFieldInfo()->FieldWorldMaterialSaveIntoFile(pFile, m_pNtlObjectProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldColorSaveIntoFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldWeatherSaveIntoFile(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldHeatHazeSaveIntoFile(pFile, m_pNtlObjectProp);

    fwrite(m_pNtlObjectProp._Name, 64, 1, pFile)
    #fwrite(pFieldProp->_pBitProp, sizeof(DWORD) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
    fwrite(m_pNtlObjectProp._FogColor, len(RwRGBA), 1, pFile)
    fwrite(m_pNtlObjectProp._FogCamPlane[0], len(RwReal), 1, pFile)
    fwrite(m_pNtlObjectProp._FogCamPlane[1], len(RwReal), 1, pFile)
    fwrite(m_pNtlObjectProp._BaseSkyMode, len(RwInt32), 1, pFile)
    fwrite(m_pNtlObjectProp._RGBSkyColor[0], len(RwRGBA), 1, pFile)
    fwrite(m_pNtlObjectProp._RGBSkyColor[1], len(RwRGBA), 1, pFile)
    fwrite(m_pNtlObjectProp._RGBSkyColor[2], len(RwRGBA), 1, pFile)

    fwrite(m_pNtlObjectProp._NewSkyValue, len(RwReal), 1, pFile)

    fwrite(m_pNtlObjectProp._BaseSkyTexName, len(RwChar) * 10, 1, pFile)
    fwrite(m_pNtlObjectProp._BaseSkySpeed, len(RwReal), 1, pFile)
    fwrite(m_pNtlObjectProp._BlendedTexName[0], len(RwChar) * 10, 1, pFile)
    fwrite(m_pNtlObjectProp._BlendedTexName[1], len(RwChar) * 10, 1, pFile)
    fwrite(m_pNtlObjectProp._BlendedTexSpeed[0], len(RwReal), 1, pFile)
    fwrite(m_pNtlObjectProp._BlendedTexSpeed[1], len(RwReal), 1, pFile)
    fwrite(m_pNtlObjectProp._ClrLightAmbient, len(RwRGBAReal), 1, pFile)

    for j in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
        fwrite(m_pNtlObjectProp._ClrLightDirectional[j], len(RwRGBAReal), 1, pFile)
        fwrite(m_pNtlObjectProp._AngLightDirectional[j], len(RwV3d), 1, pFile)

    fwrite(m_pNtlObjectProp._IdxBGMTbl, len(RwInt32), 1, pFile)
    fwrite(m_pNtlObjectProp._IdxEnvTbl, len(RwInt32), 1, pFile)
    for j in range(0, 5):
        fwrite(m_pNtlObjectProp._IdxShareTbl[j], len(RwInt32), 1, pFile)

    fwrite(m_pNtlObjectProp._MonoPower, len(RwReal), 1, pFile)

    for j in range(0, dNTLPL_PLANET_MAX_CNT):
        fwrite(m_pNtlObjectProp._NtlPlanet[j], len(sNTL_PLANET), 1, pFile)

    fwrite(m_pNtlObjectProp._NtlSpecular, len(sNTL_SPECULAR), 1, pFile)
    #fwrite(pFieldProp->_pMaterialProp, sizeof(BYTE) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2) * (dGET_WORLD_PARAM()->WorldSectorTileNum * 2), 1, pFile);
    fwrite(m_pNtlObjectProp._FieldColor, len(RwRGBA), 1, pFile)
    fwrite(m_pNtlObjectProp._IdxWeather, len(RwInt32) * 5, 1, pFile)
    fwrite(m_pNtlObjectProp._NtlHeatHaze, len(sNTL_HEATHAZE), 1, pFile)

    return True

def SkipToFile(self, pFile) -> "RwInt32":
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
    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
    len(RwReal) +  #newsky value
    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

    .fseek(pFile, iPropertyRange, SEEK_CUR)

    return ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    #	GetNtlWorldFieldInfo()->FieldNameSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	//GetNtlWorldFieldInfo()->FieldBitPropSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldFogSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldSkySaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldRealLightSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldBGMSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldBloomSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldPlanetSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldSpecularSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	//GetNtlWorldFieldInfo()->FieldWorldMaterialSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldColorSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldWeatherSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldHeatHazeSaveIntoFileFromFileMem(pFile, m_pNtlObjectProp);
    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
    len(RwReal) +  #newsky value
    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

    .fwrite(pFileMem, iPropertyRange, 1, pFile)
    pFileMem += iPropertyRange

    return pFileMem

def SkipToFileMem(self, pFileMem) -> "BYTE":
    #	GetNtlWorldFieldInfo()->FieldNameSkipToFileMem(pFile, m_pNtlObjectProp);
    # 	//GetNtlWorldFieldInfo()->FieldBitPropSkipToFileMem(pFile, m_pNtlObjectProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldFogSkipToFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldSkySkipToFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldRealLightSkipToFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldBGMSkipToFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldBloomSkipToFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldPlanetSkipToFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldSpecularSkipToFileMem(pFile, m_pNtlObjectProp);
    # 	//GetNtlWorldFieldInfo()->FieldWorldMaterialSkipToFileMem(pFile, m_pNtlObjectProp, iTileNumInField);
    # 	GetNtlWorldFieldInfo()->FieldColorSkipToFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldWeatherSkipToFileMem(pFile, m_pNtlObjectProp);
    # 	GetNtlWorldFieldInfo()->FieldHeatHazeSkipToFileMem(pFile, m_pNt
    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
    len(RwReal) +  #newsky value
    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

    pFileMem += iPropertyRange

    return pFileMem

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this
