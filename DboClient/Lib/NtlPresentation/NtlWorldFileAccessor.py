# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldFileAccessor.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldFileAccessor.cpp` (667 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldField import *  # noqa: F403 (it is fine)

from NtlPLWorldDecal import *  # noqa: F403 (it is fine)
from NtlPLDecalVolume import *  # noqa: F403 (it is fine)
from NtlPLDojo import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)

from NtlWorldFileAccessor import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifndef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Skip_Sector(self, pFile) -> "RwInt32":
    Skip_Material(pFile)
    Skip_Heightfield(pFile)
    Skip_Diffuse(pFile)
    Skip_Doodads(pFile)
    Skip_Water(pFile)
    Skip_Shadow(pFile)
    Skip_Effects(pFile)
    Skip_SE(pFile)
    # CZ-SS
    #Skip_SS(pFile);
    Skip_SectorCull(pFile)
    Skip_TileTransparency(pFile)
    Skip_Shoreline(pFile)
    Skip_Decal(pFile)
    Skip_Plant(pFile)
    Skip_WorldLight(pFile)
    Skip_Occluder(pFile)
    Skip_HeatHazeObject(pFile)
    Skip_LightObject(pFile)
    Skip_Dojo(pFile)

    return .ftell(pFile)

def Skip_SectorIndoor(self, pFile) -> "RwInt32":
    Skip_DoodadsIndoor(pFile)
    Skip_Water(pFile)
    Skip_Shadow(pFile)
    Skip_Effects(pFile)
    Skip_SE(pFile)
    # CZ-SS
    #Skip_SS(pFile);
    Skip_SectorCull(pFile)
    Skip_TileTransparency(pFile)
    Skip_Shoreline(pFile)
    Skip_Decal(pFile)
    Skip_Plant(pFile)
    Skip_WorldLight(pFile)
    Skip_Occluder(pFile)
    Skip_HeatHazeObject(pFile)
    Skip_LightObject(pFile)
    Skip_DecalVolume(pFile)
    Skip_GameProperty(pFile)
    Skip_Dojo(pFile)

    return .ftell(pFile)

def Skip_Material(self, pFile) -> "RwInt32":
    TmpBool: "RwBool" = None

    .fseek(pFile, (len(RwChar) * rwTEXTUREBASENAMELENGTH) + (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8), SEEK_CUR)

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        .fread(TmpBool, len(RwBool), 1, pFile)

        if TmpBool:
            .fseek(pFile, len(RwChar) * rwTEXTUREBASENAMELENGTH, SEEK_CUR)
            .fread(TmpBool, len(RwBool), 1, pFile)

            if TmpBool:
                .fseek(pFile, (len(RwChar) * rwTEXTUREBASENAMELENGTH) + (len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum), SEEK_CUR)

            .fseek(pFile, (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8), SEEK_CUR)

    return .ftell(pFile)

def Skip_Heightfield(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwV3d) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, SEEK_CUR)

    return .ftell(pFile)

def Skip_Diffuse(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwRGBA) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, SEEK_CUR)

    return .ftell(pFile)

def Skip_Doodads(self, pFile) -> "RwInt32":
    #RwInt32 SkipRange;
    EnableFlag: "RwBool" = None
    TmpObjNum: "RwInt32" = None
    .fread(TmpObjNum, 1, len(RwInt32), pFile)

    for i in range(0, TmpObjNum):
        .fseek(pFile, (len(RwChar) * 128), SEEK_CUR)  # Obj. Name
        .fseek(pFile, (len(RwV3d) * 3), SEEK_CUR)  # Scaling, Rotation, Translation

        uiObjectType: "RwUInt32" = None
        .fread(uiObjectType, 1, len(RwUInt32), pFile)
        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)
            .fseek(pFile, iPropertyRange, SEEK_CUR)

        .fseek(pFile, (len(RwUInt32)), SEEK_CUR)  # trigger obj serial id
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        .fseek(pFile, (len(RwUInt32)), SEEK_CUR)  # object serial id
        # #endif
        .fseek(pFile, (len(DWORD)), SEEK_CUR)  # object name index
        .fseek(pFile, (len(RwReal)), SEEK_CUR)  # visibility distance
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable trigger
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable selection
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable alterable
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable portal
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable p.e. collision
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # shadow prop

        # 		SkipRange = (sizeof(RwChar) * 128) +	// Obj. Name
        # 			(sizeof(RwV3d) * 3) +		// Scaling, Rotation, Translation
        # 			(sizeof(RwUInt32)) +		// trigger obj serial id
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        # 			(sizeof(RwUInt32)) +		// object serial id
        # #endif
        # 			(sizeof(DWORD)) +			// object name index
        # 			(sizeof(RwReal)) +			// visibility distance
        # 			(sizeof(RwBool)) +			// enable trigger
        # 			(sizeof(RwBool)) +			// enable selection
        # 			(sizeof(RwBool)) +			// enable alterable
        # 			(sizeof(RwBool)) +			// enable portal
        # 			(sizeof(RwBool)) +			// enable p.e. collision
        # 			(sizeof(RwBool));			// shadow prop
        #
        # 		::fseek(pFile, SkipRange, SEEK_CUR);

        # PS Map Size
        PSAtomicCnt = 0
        .fread(PSAtomicCnt, len(RwInt32), 1, pFile)

        for j in range(0, PSAtomicCnt):
            # Map name
            .fseek(pFile, len(RwChar) * rwTEXTUREBASENAMELENGTH, SEEK_CUR)

            # Frustum view window extent
            .fseek(pFile, len(RwReal), SEEK_CUR)

            # Light matrices
            .fseek(pFile, len(RwMatrix), SEEK_CUR)

            # Map size
            Size = 0
            .fread(Size, len(RwInt32), 1, pFile)
            .fseek(pFile, len(DWORD) * Size * Size, SEEK_CUR)

        # milepost
        .fread(EnableFlag, len(RwBool), 1, pFile)
        if EnableFlag:
            .fseek(pFile, len(RwUInt32), SEEK_CUR)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        fread(iLightObjectNum, len(RwInt32), 1, pFile)

        for j in range(0, iLightObjectNum):
            fseek(pFile, len(RwChar) * MAX_ATTR_BONE_NAME, SEEK_CUR)

            fseek(pFile, len(RpLightType), SEEK_CUR)
            fseek(pFile, len(RwBool), SEEK_CUR)

            fseek(pFile, len(RwV3d), SEEK_CUR)

            fseek(pFile, len(RwV3d), SEEK_CUR)
            fseek(pFile, len(RwRGBAReal), SEEK_CUR)
            fseek(pFile, len(RwReal), SEEK_CUR)
            fseek(pFile, len(RwReal), SEEK_CUR)

            fseek(pFile, len(RwBool), SEEK_CUR)
            fseek(pFile, len(RwBool), SEEK_CUR)

    return .ftell(pFile)

def Skip_DoodadsIndoor(self, pFile) -> "RwInt32":
    #RwInt32 SkipRange;
    EnableFlag: "RwBool" = None
    TmpObjNum: "RwInt32" = None
    .fread(TmpObjNum, 1, len(RwInt32), pFile)

    for i in range(0, TmpObjNum):
        .fseek(pFile, (len(RwChar) * 128), SEEK_CUR)  # Obj. Name
        .fseek(pFile, (len(RwV3d) * 3), SEEK_CUR)  # Scaling, Rotation, Translation

        uiObjectType: "RwUInt32" = None
        .fread(uiObjectType, 1, len(RwUInt32), pFile)
        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)
            .fseek(pFile, iPropertyRange, SEEK_CUR)

        .fseek(pFile, (len(RwUInt32)), SEEK_CUR)  # trigger obj serial id
        .fseek(pFile, (len(RwUInt32)), SEEK_CUR)  # object serial id
        .fseek(pFile, (len(DWORD)), SEEK_CUR)  # object name index
        .fseek(pFile, (len(RwReal)), SEEK_CUR)  # visibility distance
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable trigger
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable selection
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable alterable
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable portal
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable p.e. collision
        .fseek(pFile, (len(RwBool)), SEEK_CUR)  # shadow prop

        # 		SkipRange = (sizeof(RwChar) * 128) +	// Obj. Name
        # 			(sizeof(RwV3d) * 3) +		// Scaling, Rotation, Translation
        # 			(sizeof(RwUInt32)) +		// trigger obj serial id
        # 			(sizeof(RwUInt32)) +		// object serial id
        # 			(sizeof(DWORD)) +			// object name index
        # 			(sizeof(RwReal)) +			// visibility distance
        # 			(sizeof(RwBool)) +			// enable trigger
        # 			(sizeof(RwBool)) +			// enable selection
        # 			(sizeof(RwBool)) +			// enable alterable
        # 			(sizeof(RwBool)) +			// enable portal
        # 			(sizeof(RwBool)) +			// enable p.e. collision
        # 			(sizeof(RwBool));			// shadow prop
        #
        # 		::fseek(pFile, SkipRange, SEEK_CUR);

        # PS Map Size
        PSAtomicCnt = 0
        .fread(PSAtomicCnt, len(RwInt32), 1, pFile)

        for j in range(0, PSAtomicCnt):
            # Map name
            .fseek(pFile, len(RwChar) * rwTEXTUREBASENAMELENGTH, SEEK_CUR)

            # Frustum view window extent
            .fseek(pFile, len(RwReal), SEEK_CUR)

            # Light matrices
            .fseek(pFile, len(RwMatrix), SEEK_CUR)

            # Map size
            Size = 0
            .fread(Size, len(RwInt32), 1, pFile)
            .fseek(pFile, len(DWORD) * Size * Size, SEEK_CUR)

        # milepost
        .fread(EnableFlag, len(RwBool), 1, pFile)
        if EnableFlag:
            .fseek(pFile, len(RwUInt32), SEEK_CUR)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        fread(iLightObjectNum, len(RwInt32), 1, pFile)

        for j in range(0, iLightObjectNum):
            fseek(pFile, len(RwChar) * MAX_ATTR_BONE_NAME, SEEK_CUR)

            fseek(pFile, len(RpLightType), SEEK_CUR)
            fseek(pFile, len(RwBool), SEEK_CUR)

            fseek(pFile, len(RwV3d), SEEK_CUR)

            fseek(pFile, len(RwV3d), SEEK_CUR)
            fseek(pFile, len(RwRGBAReal), SEEK_CUR)
            fseek(pFile, len(RwReal), SEEK_CUR)
            fseek(pFile, len(RwReal), SEEK_CUR)

            fseek(pFile, len(RwBool), SEEK_CUR)
            fseek(pFile, len(RwBool), SEEK_CUR)

        # lightmap
        .fseek(pFile, len(RwUInt32), SEEK_CUR)  # uiLtMapObjectFlag
        .fseek(pFile, len(RwUInt32), SEEK_CUR)  # uiLtMapMaterialFlags

        iAtomicCnt: "RwInt32" = None
        .fread(iAtomicCnt, len(RwInt32), 1, pFile)

        for j in range(0, iAtomicCnt):
            bLitmapExisted: "RwBool" = None
            .fread(bLitmapExisted, len(RwBool), 1, pFile)

            if bLitmapExisted:
                .fseek(pFile, len(RwChar) * 64, SEEK_CUR)
                .fseek(pFile, len(RwChar) * 64, SEEK_CUR)

                iUVCnt: "RwInt32" = None
                .fread(iUVCnt, len(RwInt32), 1, pFile)
                .fseek(pFile, len(RwTexCoords) * iUVCnt, SEEK_CUR)

    return .ftell(pFile)

def Skip_Water(self, pFile) -> "RwInt32":
    BooleanFlag: "RwBool" = None
    .fread(BooleanFlag, len(RwBool), 1, pFile)

    if BooleanFlag:
        .fseek(pFile, len(RwReal) + len(RwRGBA) + (len(DWORD) * 2) + (len(RwReal) * 2), SEEK_CUR)

        Size: "RwInt32" = None
        .fread(Size, len(RwInt32), 1, pFile)
        .fseek(pFile, (len(RwReal) * 2) + len(RwInt32), SEEK_CUR)

        .fread(BooleanFlag, len(RwBool), 1, pFile)
        if BooleanFlag:
            .fseek(pFile, len(BYTE) * Size * Size, SEEK_CUR)

    return .ftell(pFile)

def Skip_Shadow(self, pFile) -> "RwInt32":
    BooleanFlag: "RwBool" = None
    .fread(BooleanFlag, len(RwBool), 1, pFile)
    if BooleanFlag:
        .fseek(pFile, len(RwRGBA), SEEK_CUR)

        .fseek(pFile, len(RwReal) + len(RwMatrix), SEEK_CUR)

        Size: "RwInt32" = None
        .fread(Size, len(RwInt32), 1, pFile)
        .fseek(pFile, len(DWORD) * Size * Size, SEEK_CUR)

    return .ftell(pFile)

def Skip_Effects(self, pFile) -> "RwInt32":
    SkipRange: "RwInt32" = None
    TmpObjNum: "RwInt32" = None

    .fread(TmpObjNum, len(RwInt32), 1, pFile)

    for i in range(0, TmpObjNum):
        SkipRange = (len(RwChar) * 128) +  # Obj. Name
        (len(RwV3d) * 3) +  # Scaling, Rotation, Traslation
        (len(RwReal))  # visibility distance

        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def Skip_SE(self, pFile) -> "RwInt32":
    SkipRange: "RwInt32" = None

    NumSound: "RwInt32" = None
    .fread(NumSound, len(RwInt32), 1, pFile)
    for i in range(0, NumSound):
        SkipRange = (len(RwChar) * 32) +  # Obj. Name
        (len(RwReal) * 3) +  # Vol, Radius Min, Max
        (len(RwV3d))  # Translation

        .fseek(pFile, SkipRange, SEEK_CUR)

    # CZ-BGM
    NumSoundBGM: "RwInt32" = None
    .fread(NumSoundBGM, len(RwInt32), 1, pFile)
    for i in range(0, NumSoundBGM):
        SkipRange = (len(RwChar) * 32) +  # Obj. Name
        #(sizeof(RwReal)) +		// Vol
        (len(RwReal)) +  # Radius
        (len(RwV3d))  # Translation

        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

# CZ-SS
# RwInt32 CNtlWorldFileAccessor::Skip_SS(FILE* pFile)
# {
# 	RwInt32 SkipRange;
# 	RwInt32 SSNum;
# 	::fread(&SSNum, sizeof(RwInt32), 1, pFile);
#
# 	for(int i = 0; i < SSNum; ++i)
# 	{
# 		SkipRange = sizeof(RwV3d) +
# 			sizeof(RwV3d) +
# 			sizeof(RwRGBAReal) +
# 			sizeof(RwReal) +
# 			sizeof(RwReal);
#
# 		::fseek(pFile, SkipRange, SEEK_CUR);
# 	}
#
# 	return ::ftell(pFile);
# }

def Skip_SectorCull(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwBool), SEEK_CUR)

    return .ftell(pFile)

def Skip_TileTransparency(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwBool), SEEK_CUR)

    return .ftell(pFile)

def Skip_Shoreline(self, pFile) -> "RwInt32":
    IsShoreline = False
    .fread(IsShoreline, len(RwInt32), 1, pFile)
    if IsShoreline:
        VertNum: "RwInt32" = None
        .fread(VertNum, len(RwInt32), 1, pFile)
        .fseek(pFile, len(RwInt32), SEEK_CUR)
        .fseek(pFile, len(RwChar) * 32, SEEK_CUR)
        .fseek(pFile, len(RwIm3DVertex) * VertNum, SEEK_CUR)

    return .ftell(pFile)

def Skip_Decal(self, pFile) -> "RwInt32":
    DecalNum: "RwInt32" = None
    .fread(DecalNum, len(RwInt32), 1, pFile)

    for i in range(0, DecalNum):
        CNtlPLWorldDecal.SkipToFile(pFile)

    return .ftell(pFile)

def Skip_Plant(self, pFile) -> "RwInt32":
    # plant
    iPlantSetNum: "RwInt32" = None
    .fread(iPlantSetNum, len(RwInt32), 1, pFile)
    for i in range(0, iPlantSetNum):
        # skip set id
        .fseek(pFile, len(RwInt32), SEEK_CUR)

        # skip set num
        iPlantObjNum: "RwInt32" = None
        .fread(iPlantObjNum, len(RwInt32), 1, pFile)
        .fseek(pFile, len(RwInt32) * iPlantObjNum, SEEK_CUR)

    return .ftell(pFile)

def Skip_WorldLight(self, pFile) -> "RwInt32":
    SkipRange: "RwInt32" = None

    # WorldLight_Sphere
    iWLSphere: "RwInt32" = None
    fread(iWLSphere, len(RwInt32), 1, pFile)
    for i in range(0, iWLSphere):
        SkipRange = len(RwV3d) + len(RwRGBA) + len(RwReal)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    # WorldLight_Box
    iWLBox: "RwInt32" = None
    fread(iWLBox, len(RwInt32), 1, pFile)
    for i in range(0, iWLBox):
        SkipRange = len(RwV3d) + len(RwRGBA) + len(RwV3d) + len(RwV3d)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def Skip_Occluder(self, pFile) -> "RwInt32":
    SkipRange: "RwInt32" = None
    iOccluderQuad: "RwInt32" = None
    fread(iOccluderQuad, len(RwInt32), 1, pFile)
    for i in range(0, iOccluderQuad):
        SkipRange = len(RwUInt32) + len(RwV3d) + len(RwInt32) + (len(RwChar) * 128) + len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwV3d)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def Skip_HeatHazeObject(self, pFile) -> "RwInt32":
    SkipRange: "RwInt32" = None
    iHeatHaze: "RwInt32" = None
    fread(iHeatHaze, len(RwInt32), 1, pFile)
    for i in range(0, iHeatHaze):
        SkipRange = len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwReal) + len(sNTL_HEATHAZE)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def Skip_LightObject(self, pFile) -> "RwInt32":
    SkipRange: "RwInt32" = None
    iLightObject: "RwInt32" = None
    fread(iLightObject, len(RwInt32), 1, pFile)
    for i in range(0, iLightObject):
        SkipRange = len(RpLightType) + len(RwBool) + len(RwV3d) + len(RwV3d) + len(RwRGBAReal) + len(RwReal) + len(RwReal) + len(RwBool) + len(RwBool)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def Skip_DecalVolume(self, pFile) -> "RwInt32":
    SkipRange: "RwInt32" = None
    iDecalVolume: "RwInt32" = None
    fread(iDecalVolume, len(RwInt32), 1, pFile)
    for i in range(0, iDecalVolume):
        SkipRange = (len(RwChar) * 128) + len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwUInt32)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def Skip_GameProperty(self, pFile) -> "RwInt32":
    SkipRange: "RwInt32" = None
    iGameProperty: "RwInt32" = None
    fread(iGameProperty, len(RwInt32), 1, pFile)
    for i in range(0, iGameProperty):
        SkipRange = len(RwUInt32) + len(RwV3d) + len(RwV3d) + len(RwUInt32)

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def Skip_Dojo(self, pFile) -> "RwInt32":
    SkipRange: "RwInt32" = None
    iDojo: "RwInt32" = None
    fread(iDojo, len(RwInt32), 1, pFile)
    for i in range(0, iDojo):
        SkipRange = len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwInt32) + len(RwReal) + len(RwReal)

        for j in range(0, dPL_DOJO_MAX_LEVEL):
            SkipRange += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            SkipRange += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            SkipRange += len(RwChar) * dPL_DOJO_RES_NAME_LEN

        # skip set id
        .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
