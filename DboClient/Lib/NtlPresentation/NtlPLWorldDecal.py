# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldDecal.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldDecal.cpp` (510 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlPLWorldDecal import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetProp(self, _DecalPropParam) -> "VOID":
    strcpy_s(_DecalPropParam._TexName, len(RwChar) * 128, GetName())

    _DecalPropParam._TexAngle = GetRotate()
    _DecalPropParam._TexScale = GetBaseScale()
    _DecalPropParam._SizeX = GetSize().x
    _DecalPropParam._SizeZ = GetSize().z
    _DecalPropParam._VisibilityDist = GetVisibleDist()

    if (GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGUVANIM) and GetUVChunk().fMaxOffset < 0.01:
        _DecalPropParam._UVAniSpeed = GetUVChunk().fVelocity
        _DecalPropParam._UVAniOffset = GetUVChunk().fMaxOffset
        _DecalPropParam._UVAniPatternIdx = 0
        _DecalPropParam._UVAniCheck = True
    elif (GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGUVANIM) and GetUVChunk().fMaxOffset > 0.01:
        _DecalPropParam._UVAniSpeed = GetUVChunk().fVelocity
        _DecalPropParam._UVAniOffset = GetUVChunk().fMaxOffset
        _DecalPropParam._UVAniPatternIdx = 1
        _DecalPropParam._UVAniCheck = True
    elif (GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        RwReal Ang, Gap
        GetRotateActionValue(Ang, Gap)

        _DecalPropParam._UVAniSpeed = Gap
        _DecalPropParam._UVAniOffset = Ang
        _DecalPropParam._UVAniPatternIdx = 2
        _DecalPropParam._UVAniCheck = True
    elif (GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        RwReal StartScale, EndScale, TimeGap
        GetScaleActionValue(StartScale, EndScale, TimeGap)

        _DecalPropParam._UVAniSpeed = TimeGap
        _DecalPropParam._UVAniOffset = EndScale
        _DecalPropParam._UVAniPatternIdx = 3
        _DecalPropParam._UVAniCheck = True
    else:
        _DecalPropParam._UVAniSpeed = -999.0
        _DecalPropParam._UVAniOffset = -999.0
        _DecalPropParam._UVAniPatternIdx = -999
        _DecalPropParam._UVAniCheck = False

    if (GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and not (GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and not (GetEffectFlag() & E_FLAG_DECAL_WATER):
        _DecalPropParam._DecalMode = 0
    elif not (GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and (GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and not (GetEffectFlag() & E_FLAG_DECAL_WATER):
        _DecalPropParam._DecalMode = 1
    elif (GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and (GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and not (GetEffectFlag() & E_FLAG_DECAL_WATER):
        _DecalPropParam._DecalMode = 2
    elif not (GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and (GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and (GetEffectFlag() & E_FLAG_DECAL_WATER):
        _DecalPropParam._DecalMode = 3
    else:
        _DecalPropParam._DecalMode = 999

    _DecalPropParam._RGBA = GetColor()
    _DecalPropParam._Pos = GetPosition()

# VOID CNtlPLWorldDecal::Save(FILE* pFile)
# {
# 	sDECAL_PROP_PARAM DecalPropParam;
# 	GetProp(DecalPropParam);
#
# 	fwrite(&DecalPropParam, sizeof(sDECAL_PROP_PARAM), 1, pFile);
# }
#
def Load(self, _DecalPropParam, pFile) -> "VOID":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
        fread(_DecalPropParam, len(sDECAL_PROP_PARAM), 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0

        fread(uiLength, len(RwUInt32), 1, pFile)
        fread(_DecalPropParam._TexName, len(RwChar) * uiLength, 1 , pFile)
        _DecalPropParam._TexName[uiLength] = '\0'

        fread(_DecalPropParam._TexAngle, len(RwReal), 1 , pFile)
        fread(_DecalPropParam._TexScale, len(RwReal), 1 , pFile)
        fread(_DecalPropParam._SizeX, len(RwReal), 1 , pFile)
        fread(_DecalPropParam._SizeZ, len(RwReal), 1 , pFile)
        fread(_DecalPropParam._VisibilityDist, len(RwReal), 1 , pFile)
        fread(_DecalPropParam._UVAniSpeed, len(RwReal), 1 , pFile)
        fread(_DecalPropParam._UVAniOffset, len(RwReal), 1 , pFile)
        fread(_DecalPropParam._UVAniPatternIdx, len(RwInt32), 1 , pFile)
        fread(_DecalPropParam._UVAniCheck, len(RwBool), 1 , pFile)
        fread(_DecalPropParam._DecalMode, len(RwInt32), 1 , pFile)
        fread(_DecalPropParam._RGBA, len(RwRGBA), 1 , pFile)
        fread(_DecalPropParam._Pos, len(RwV3d), 1 , pFile)

def SaveIntoFile(self, pFile) -> "RwBool":
    DecalPropParam: "sDECAL_PROP_PARAM" = None
    GetProp(DecalPropParam)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        fwrite(DecalPropParam, len(sDECAL_PROP_PARAM), 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        uiLength = strlen(DecalPropParam._TexName)

        fwrite(uiLength, len(RwUInt32), 1, pFile)
        fwrite(DecalPropParam._TexName, len(RwChar) * uiLength, 1 , pFile)

        fwrite(DecalPropParam._TexAngle, len(RwReal), 1 , pFile)
        fwrite(DecalPropParam._TexScale, len(RwReal), 1 , pFile)
        fwrite(DecalPropParam._SizeX, len(RwReal), 1 , pFile)
        fwrite(DecalPropParam._SizeZ, len(RwReal), 1 , pFile)
        fwrite(DecalPropParam._VisibilityDist, len(RwReal), 1 , pFile)
        fwrite(DecalPropParam._UVAniSpeed, len(RwReal), 1 , pFile)
        fwrite(DecalPropParam._UVAniOffset, len(RwReal), 1 , pFile)
        fwrite(DecalPropParam._UVAniPatternIdx, len(RwInt32), 1 , pFile)
        fwrite(DecalPropParam._UVAniCheck, len(RwBool), 1 , pFile)
        fwrite(DecalPropParam._DecalMode, len(RwInt32), 1 , pFile)
        fwrite(DecalPropParam._RGBA, len(RwRGBA), 1 , pFile)
        fwrite(DecalPropParam._Pos, len(RwV3d), 1 , pFile)

    return True

def SkipToFile(self, pFile) -> "RwInt32":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0
        fread(uiLength, len(RwUInt32), 1, pFile)
        fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

        fseek(pFile, len(RwReal), SEEK_CUR)
        fseek(pFile, len(RwReal), SEEK_CUR)
        fseek(pFile, len(RwReal), SEEK_CUR)
        fseek(pFile, len(RwReal), SEEK_CUR)
        fseek(pFile, len(RwReal), SEEK_CUR)
        fseek(pFile, len(RwReal), SEEK_CUR)
        fseek(pFile, len(RwReal), SEEK_CUR)

        fseek(pFile, len(RwInt32), SEEK_CUR)
        fseek(pFile, len(RwBool), SEEK_CUR)
        fseek(pFile, len(RwInt32), SEEK_CUR)
        fseek(pFile, len(RwRGBA), SEEK_CUR)
        fseek(pFile, len(RwV3d), SEEK_CUR)

    return ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        MemSizeExceptPos = (len(RwChar) * 128) +  # TexName[128];
        (len(RwReal) * 7) +  # TexAngle, TexScale, SizeX, SizeZ, VisibilityDist, UVAniSpeed, UVAniOffset
        (len(RwInt32)) +  # UVAniPatternIdx
        (len(RwBool)) +  # UVAniCheck
        (len(RwInt32)) +  # DecalMode
        (len(RwRGBA))  # RGBA

        fwrite(pFileMem, MemSizeExceptPos, 1, pFile)
        pFileMem += MemSizeExceptPos
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        fwrite(pFileMem, (len(RwChar) * uiLength), 1, pFile)
        pFileMem += (len(RwChar) * uiLength)  # TexName[128];

        MemSizeExceptPos = (len(RwReal) * 7) +  # TexAngle, TexScale, SizeX, SizeZ, VisibilityDist, UVAniSpeed, UVAniOffset
        (len(RwInt32)) +  # UVAniPatternIdx
        (len(RwBool)) +  # UVAniCheck
        (len(RwInt32)) +  # DecalMode
        (len(RwRGBA))  # RGBA

        fwrite(pFileMem, MemSizeExceptPos, 1, pFile)
        pFileMem += MemSizeExceptPos

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    return pFileMem

def SkipToFileMem(self, pFileMem) -> "BYTE":
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)

        pFileMem += (len(RwChar) * uiLength)  # TexName[128];

        MemSizeExceptPos = (len(RwReal) * 7) +  # TexAngle, TexScale, SizeX, SizeZ, VisibilityDist, UVAniSpeed, UVAniOffset
        (len(RwInt32)) +  # UVAniPatternIdx
        (len(RwBool)) +  # UVAniCheck
        (len(RwInt32)) +  # DecalMode
        (len(RwRGBA)) +  # RGBA
        (len(RwV3d))  # Pos

        pFileMem += MemSizeExceptPos

    return pFileMem

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetProp(self, _DecalPropParam) -> "VOID":
    _DecalPropParam._TexNameLen = GetNameLen()
    strcpy_s(_DecalPropParam._TexName, len(RwChar) * GetNameLen(), GetName())

    _DecalPropParam._TexAngle = GetRotate()
    _DecalPropParam._TexScale = GetBaseScale()
    _DecalPropParam._SizeX = GetSize().x
    _DecalPropParam._SizeZ = GetSize().z
    _DecalPropParam._VisibilityDist = GetVisibleDist()

    if (GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGUVANIM) and GetUVChunk().fMaxOffset < 0.01:
        _DecalPropParam._UVAniSpeed = GetUVChunk().fVelocity
        _DecalPropParam._UVAniOffset = GetUVChunk().fMaxOffset
        _DecalPropParam._UVAniPatternIdx = 0
        _DecalPropParam._UVAniCheck = True
    elif (GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGUVANIM) and GetUVChunk().fMaxOffset > 0.01:
        _DecalPropParam._UVAniSpeed = GetUVChunk().fVelocity
        _DecalPropParam._UVAniOffset = GetUVChunk().fMaxOffset
        _DecalPropParam._UVAniPatternIdx = 1
        _DecalPropParam._UVAniCheck = True
    elif (GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGPRT2DROTATE):
        RwReal Ang, Gap
        GetRotateActionValue(Ang, Gap)

        _DecalPropParam._UVAniSpeed = Gap
        _DecalPropParam._UVAniOffset = Ang
        _DecalPropParam._UVAniPatternIdx = 2
        _DecalPropParam._UVAniCheck = True
    elif (GetEffectFlag() & rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        RwReal StartScale, EndScale, TimeGap
        GetScaleActionValue(StartScale, EndScale, TimeGap)

        _DecalPropParam._UVAniSpeed = TimeGap
        _DecalPropParam._UVAniOffset = EndScale
        _DecalPropParam._UVAniPatternIdx = 3
        _DecalPropParam._UVAniCheck = True
    else:
        _DecalPropParam._UVAniSpeed = -999.0
        _DecalPropParam._UVAniOffset = -999.0
        _DecalPropParam._UVAniPatternIdx = -999
        _DecalPropParam._UVAniCheck = False

    if (GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and not (GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and not (GetEffectFlag() & E_FLAG_DECAL_WATER):
        _DecalPropParam._DecalMode = 0
    elif not (GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and (GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and not (GetEffectFlag() & E_FLAG_DECAL_WATER):
        _DecalPropParam._DecalMode = 1
    elif (GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and (GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and not (GetEffectFlag() & E_FLAG_DECAL_WATER):
        _DecalPropParam._DecalMode = 2
    elif not (GetEffectFlag() & E_FLAG_DECAL_RENDER_WORLD) and (GetEffectFlag() & E_FLAG_DECAL_RENDER_OBJECT) and (GetEffectFlag() & E_FLAG_DECAL_WATER):
        _DecalPropParam._DecalMode = 3
    else:
        _DecalPropParam._DecalMode = 999

    _DecalPropParam._RGBA = GetColor()
    _DecalPropParam._Pos = GetPosition()

# VOID CNtlPLWorldDecal::Save(FILE* pFile)
# {
# 	sDECAL_PROP_PARAM DecalPropParam;
# 	GetProp(DecalPropParam);
#
# 	fwrite(&DecalPropParam, sizeof(sDECAL_PROP_PARAM), 1, pFile);
# }
#
def Load(self, _DecalPropParam, pFile) -> "VOID":
    uiLength = 0

    fread(uiLength, len(RwUInt32), 1, pFile)
    fread(_DecalPropParam._TexName, len(RwChar) * uiLength, 1, pFile)
    _DecalPropParam._TexName[uiLength] = '\0'

    fread(_DecalPropParam._TexAngle, len(RwReal), 1, pFile)
    fread(_DecalPropParam._TexScale, len(RwReal), 1, pFile)
    fread(_DecalPropParam._SizeX, len(RwReal), 1, pFile)
    fread(_DecalPropParam._SizeZ, len(RwReal), 1, pFile)
    fread(_DecalPropParam._VisibilityDist, len(RwReal), 1, pFile)
    fread(_DecalPropParam._UVAniSpeed, len(RwReal), 1, pFile)
    fread(_DecalPropParam._UVAniOffset, len(RwReal), 1, pFile)
    fread(_DecalPropParam._UVAniPatternIdx, len(RwInt32), 1, pFile)
    fread(_DecalPropParam._UVAniCheck, len(RwBool), 1, pFile)
    fread(_DecalPropParam._DecalMode, len(RwInt32), 1, pFile)
    fread(_DecalPropParam._RGBA, len(RwRGBA), 1, pFile)
    fread(_DecalPropParam._Pos, len(RwV3d), 1, pFile)

def SaveIntoFile(self, pFile) -> "RwBool":
    DecalPropParam: "sDECAL_PROP_PARAM" = None
    GetProp(DecalPropParam)

    uiLength = strlen(DecalPropParam._TexName)

    fwrite(uiLength, len(RwUInt32), 1, pFile)
    fwrite(DecalPropParam._TexName, len(RwChar) * uiLength, 1, pFile)

    fwrite(DecalPropParam._TexAngle, len(RwReal), 1, pFile)
    fwrite(DecalPropParam._TexScale, len(RwReal), 1, pFile)
    fwrite(DecalPropParam._SizeX, len(RwReal), 1, pFile)
    fwrite(DecalPropParam._SizeZ, len(RwReal), 1, pFile)
    fwrite(DecalPropParam._VisibilityDist, len(RwReal), 1, pFile)
    fwrite(DecalPropParam._UVAniSpeed, len(RwReal), 1, pFile)
    fwrite(DecalPropParam._UVAniOffset, len(RwReal), 1, pFile)
    fwrite(DecalPropParam._UVAniPatternIdx, len(RwInt32), 1, pFile)
    fwrite(DecalPropParam._UVAniCheck, len(RwBool), 1, pFile)
    fwrite(DecalPropParam._DecalMode, len(RwInt32), 1, pFile)
    fwrite(DecalPropParam._RGBA, len(RwRGBA), 1, pFile)
    fwrite(DecalPropParam._Pos, len(RwV3d), 1, pFile)

    return True

def SkipToFile(self, pFile) -> "RwInt32":
    uiLength = 0
    fread(uiLength, len(RwUInt32), 1, pFile)
    fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

    fseek(pFile, len(RwReal), SEEK_CUR)
    fseek(pFile, len(RwReal), SEEK_CUR)
    fseek(pFile, len(RwReal), SEEK_CUR)
    fseek(pFile, len(RwReal), SEEK_CUR)
    fseek(pFile, len(RwReal), SEEK_CUR)
    fseek(pFile, len(RwReal), SEEK_CUR)
    fseek(pFile, len(RwReal), SEEK_CUR)

    fseek(pFile, len(RwInt32), SEEK_CUR)
    fseek(pFile, len(RwBool), SEEK_CUR)
    fseek(pFile, len(RwInt32), SEEK_CUR)
    fseek(pFile, len(RwRGBA), SEEK_CUR)
    fseek(pFile, len(RwV3d), SEEK_CUR)

    return .ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    uiLength = 0

    CopyMemory(uiLength, pFileMem, len(RwUInt32))
    fwrite(uiLength, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    fwrite(pFileMem, (len(RwChar) * uiLength), 1, pFile)
    pFileMem += (len(RwChar) * uiLength)  # TexName[128];

    MemSizeExceptPos = (len(RwReal) * 7) +  # TexAngle, TexScale, SizeX, SizeZ, VisibilityDist, UVAniSpeed, UVAniOffset
    (len(RwInt32)) +  # UVAniPatternIdx
    (len(RwBool)) +  # UVAniCheck
    (len(RwInt32)) +  # DecalMode
    (len(RwRGBA))  # RGBA

    fwrite(pFileMem, MemSizeExceptPos, 1, pFile)
    pFileMem += MemSizeExceptPos

    vPos: "RwV3d" = None
    CopyMemory(vPos, pFileMem, len(RwV3d))
    pFileMem += len(RwV3d)
    if pvOffset:
        vPos.x += pvOffset.x
        vPos.y += pvOffset.y
        vPos.z += pvOffset.z
    .fwrite(vPos, len(RwV3d), 1, pFile)

    return pFileMem

def SkipToFileMem(self, pFileMem) -> "BYTE":
    uiLength = 0

    CopyMemory(uiLength, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)

    pFileMem += (len(RwChar) * uiLength)  # TexName[128];

    MemSizeExceptPos = (len(RwReal) * 7) +  # TexAngle, TexScale, SizeX, SizeZ, VisibilityDist, UVAniSpeed, UVAniOffset
    (len(RwInt32)) +  # UVAniPatternIdx
    (len(RwBool)) +  # UVAniCheck
    (len(RwInt32)) +  # DecalMode
    (len(RwRGBA)) +  # RGBA
    (len(RwV3d))  # Pos

    pFileMem += MemSizeExceptPos


    return pFileMem

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
