# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/NtlMaterialExt.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/NtlMaterialExt.c` (693 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: toonmultitex.c
# Author		: HongHoDong
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 8. 12
# Abstract		: NTl Application
#
# Desc         :
#
import d3d9  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from NtlMaterialExt import *  # noqa: F403 (it is fine)


RwChar g_ToonErrStr[2][64]


#
# Version 0: RwTexture  *texture
NTL_MATERIAL_EXT_VER = 0


GetNtlMaterialExt = lambda material, offset: None
((material + offset))

GetConstNtlMaterialExt = lambda material, offset: None
((material + offset))

RpNtlMaterialExt = struct rpNtlMaterialExt
@dataclass  # was a struct
class rpNtlMaterialExt:
    self.uiVersion: "RwUInt16" = None  # Save Version
    self.pTexture: "RwTexture" = None  # multiTexture
    self.pUVTexture: "RwTexture" = None  # u,v Texture
    self.pUVMatrix: "RwMatrix" = None  # TextureMatrix
    self.pEnvMapTexture: "RwTexture" = None  # Sphere Map
    self.pEmblemTex: "RwTexture" = None
    self.addColor: "RwRGBA" = None  # AddColor
    self.uiFlag: "RwUInt32" = None  # Material Flag
    self.SkinColor: "RwRGBA" = None
    self.fpCB: "RpMeshRenderCB" = None
    self.DogiColor: "RwRGBA" = None  # dogi edited color

LocalOffset = -1


def NtlMaterialExtConstructor(object, offset, __RWUNUSED__) -> None:
    material = GetNtlMaterialExt(object, offset)

    RWFUNCTION(RWSTRING("NtlMaterialExtConstructor"))
    RWASSERT(object)

    material.pTexture = None
    material.pUVTexture = None
    material.pUVMatrix = None
    material.pEnvMapTexture = None
    material.pEmblemTex = None
    material.uiFlag = rpNTL_MATERIAL_INVALID
    material.uiVersion = NTL_MATERIAL_EXT_VER
    material.addColor.red = 0
    material.addColor.green = 0
    material.addColor.blue = 0
    material.addColor.alpha = 0
    material.fpCB = 0
    material.SkinColor.red = 0
    material.SkinColor.green = 0
    material.SkinColor.blue = 0
    material.SkinColor.alpha = 0
    material.DogiColor.red = 0
    material.DogiColor.green = 0
    material.DogiColor.blue = 255
    material.DogiColor.alpha = 255

    RWRETURN(object)

def NtlMaterialExtDestructor(object, offset, __RWUNUSED__) -> None:
    i = 0
    materialExt = GetNtlMaterialExt(object, offset)

    RWFUNCTION(RWSTRING("NtlMaterialExtDestructor"))
    RWASSERT(object)

    if materialExt.pTexture:
        RwTextureDestroy(materialExt.pTexture)

    if materialExt.pUVTexture:
        RwTextureDestroy(materialExt.pUVTexture)

    if materialExt.pEnvMapTexture:
        RwTextureDestroy(materialExt.pEnvMapTexture)

    RWRETURN(object)

def NtlMaterialExtCopy(destObject, srcObject, offset, __RWUNUSED__) -> None:
    #
    # RwUInt32 i = 0;
    # RpNtlMaterialExt *destMaterialExt;
    # const RpNtlMaterialExt *srcMaterialExt;

    RWFUNCTION(RWSTRING("NtlMaterialExtCopy"))
    RWASSERT(destObject)
    RWASSERT(srcObject)

    #
    # destMaterialExt = GetNtlMaterialExt(destObject, LocalOffset);
    # srcMaterialExt  = GetConstNtlMaterialExt(srcObject, LocalOffset);
    #
    # if(srcMaterialExt->pTexture && destMaterialExt->pTexture)
    # {
    # RwTextureDestroy(destMaterialExt->pTexture);
    # destMaterialExt->pTexture = srcMaterialExt->pTexture;
    #
    # RwTextureAddRef( destMaterialExt->pTexture );
    # }
    #
    # if(srcMaterialExt->pUVTexture && destMaterialExt->pUVTexture)
    # {
    # RwTextureDestroy(destMaterialExt->pUVTexture);
    # destMaterialExt->pUVTexture = srcMaterialExt->pUVTexture;
    #
    # RwTextureAddRef( destMaterialExt->pUVTexture );
    # }
    #
    # if(srcMaterialExt->pEnvMapTexture && destMaterialExt->pEnvMapTexture)
    # {
    # RwTextureDestroy(destMaterialExt->pEnvMapTexture);
    # destMaterialExt->pEnvMapTexture = srcMaterialExt->pEnvMapTexture;
    #
    # RwTextureAddRef( destMaterialExt->pEnvMapTexture );
    # }
    #
    # destMaterialExt->uiFlag = srcMaterialExt->uiFlag;
    # destMaterialExt->addColor = srcMaterialExt->addColor;

    RWRETURN(destObject)

def NtlMaterialExtStreamRead(stream, __RWUNUSED__, object, offset, __RWUNUSED__) -> "RwStream":
    materialExt = GetNtlMaterialExt(object, LocalOffset)

    if RwStreamRead(stream, (&(materialExt.uiVersion)), len(materialExt.uiVersion)) != len(materialExt.uiVersion):
        return None

    if materialExt.uiVersion == NTL_MATERIAL_EXT_VER:
        if RwStreamFindChunk(stream, rwID_TEXTURE, None, None):
            materialExt.pTexture = RwTextureStreamRead(stream)
    return stream

def NtlMaterialExtStreamWrite(stream, __RWUNUSED__, object, offset, __RWUNUSED__) -> "RwStream":
    materialExt = GetNtlMaterialExt(object, LocalOffset)

    if materialExt.pTexture:
        if not RwStreamWrite(stream, (&(materialExt.uiVersion)), len(materialExt.uiVersion)):
            return None

        if not RwTextureStreamWrite(materialExt.pTexture, stream):
            return None

    return stream

def NtlMaterialExtStreamGetSize(object, offset, __RWUNUSED__) -> "RwInt32":
    nSize = 0
    materialExt: "RpNtlMaterialExt" = None
    materialExt = GetNtlMaterialExt(object, LocalOffset)

    if materialExt.uiVersion == NTL_MATERIAL_EXT_VER:
        if materialExt.pTexture:
            nSize += len(materialExt.uiVersion)
            nSize += len(RwTexture)

    return nSize

def RpNtlMatFxPluginAttach() -> "RwInt32":
    offset: "RwInt32" = None
    LocalOffset = RpMaterialRegisterPlugin( len(RpNtlMaterialExt), MAKECHUNKID(rwVENDORID_CRITERIONTK, rwID_NTL_MATERIAL_EXT), NtlMaterialExtConstructor, NtlMaterialExtDestructor, NtlMaterialExtCopy)

    if LocalOffset < 0:
        return False

    offset = -1
    offset = RpMaterialRegisterPluginStream( MAKECHUNKID(rwVENDORID_CRITERIONTK, rwID_NTL_MATERIAL_EXT), NtlMaterialExtStreamRead, NtlMaterialExtStreamWrite, NtlMaterialExtStreamGetSize)

    if offset != LocalOffset:
        return False
    return True

def RpNtlMaterialExtSetEmblemTex(pMaterial, pTexture) -> "RwBool":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetEmblemTex"))
    RWASSERT(pMaterial != None)

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    RWASSERT(materialExt)

    if pTexture:
        if materialExt.pEmblemTex != None:
            RwTextureDestroy(materialExt.pEmblemTex)
            materialExt.pEmblemTex = RwTextureAddRef(pTexture)
        else:
            materialExt.pEmblemTex = RwTextureAddRef(pTexture)
        RWRETURN(True)
    else:
        if materialExt.pEmblemTex:
            RwTextureDestroy(materialExt.pEmblemTex)
            materialExt.pEmblemTex = None
            RWRETURN(True)
        else:
            RWRETURN(False)

    RWRETURN(False)

def RpNtlMaterialExtGetEmblemTex(pMaterial) -> "RwTexture":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetEmblemTex"))
    RWASSERT(pMaterial != None)

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    RWRETURN(materialExt.pEmblemTex)

def RpNtlMaterialExtSetTexture(pMaterial, pTexture) -> "RwBool":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetTexture"))
    #RWASSERT( pTexture != NULL);
    RWASSERT( pMaterial != None)

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    RWASSERT( materialExt )


    if pTexture:
        if materialExt.pTexture != None:
            RwTextureDestroy(materialExt.pTexture)
            materialExt.pTexture = RwTextureAddRef(pTexture)
        else:
            materialExt.pTexture = RwTextureAddRef(pTexture)
        RWRETURN(True)
    else:
        if materialExt.pTexture:
            RwTextureDestroy(materialExt.pTexture)
            materialExt.pTexture = None
            RWRETURN(True)
        else:
            RWRETURN(False)

    RWRETURN(False)

def RpNtlMaterialExtGetTexture(pMaterial) -> "RwTexture":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtGetTexture"))
    RWASSERT( pMaterial != None)
    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    RWRETURN(materialExt.pTexture)

def RpNtlMaterialSetRenderCB(pMaterial, _fpCB) -> None:
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExecuteRenderCB"))
    RWASSERT( pMaterial != None)
    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    materialExt.fpCB = _fpCB

    RWRETURNVOID()

def RpNtlMaterialExecuteRenderCB(_pParam) -> None:
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExecuteRenderCB"))
    RWASSERT(_pParam != None)
    materialExt = GetNtlMaterialExt((_pParam).pMaterial, LocalOffset)

    if materialExt.fpCB:
        (materialExt.fpCB)(_pParam)

    RWRETURNVOID()

def RpNtlMaterialHasRenderCB(pMaterial) -> "RwBool":
    materialExt = None
    if pMaterial == None:
        return False
    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    if materialExt == None:
        return False
    return (materialExt.fpCB != None)

def RpNtlMaterialExtSetUVTexture(pMaterial, pTexture) -> "RwBool":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetUVTexture"))
    #RWASSERT( pTexture != NULL);
    RWASSERT( pMaterial != None)

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    RWASSERT( materialExt )

    if pTexture:
        if materialExt.pUVTexture != None:
            RwTextureDestroy(materialExt.pUVTexture)
            materialExt.pUVTexture = RwTextureAddRef(pTexture)
        else:
            materialExt.pUVTexture = RwTextureAddRef(pTexture)

        if materialExt.pUVMatrix != None:
            materialExt.uiFlag = materialExt.uiFlag | rpNTL_MATERIAL_UV_MATRIX

        RWRETURN(True)
    else:
        if materialExt.pUVTexture:
            RwTextureDestroy(materialExt.pUVTexture)
            materialExt.pUVTexture = None
            materialExt.uiFlag = materialExt.uiFlag & not rpNTL_MATERIAL_UV_MATRIX

            RWRETURN(True)
        else:
            RWRETURN(False)

    RWRETURN(False)

def RpNtlMaterialExtGetUVTexture(pMaterial) -> "RwTexture":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtGetUVTexture"))
    RWASSERT( pMaterial != None)
    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    RWRETURN(materialExt.pUVTexture)

def RpNtlMaterialExtSetUVTransform(pMaterial, pMatrix) -> None:
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtUVTransform"))
    RWASSERT( pMaterial != None)
    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    materialExt.pUVMatrix = pMatrix

    if materialExt.pUVTexture:
        materialExt.uiFlag = materialExt.uiFlag | rpNTL_MATERIAL_UV_MATRIX

    RWRETURNVOID()

def RpNtlMaterialExtGetUVTransform(pMaterial) -> "RwMatrix":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtGetUVTransform"))
    RWASSERT( pMaterial != None)
    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    RWRETURN(materialExt.pUVMatrix)

def RpNtlMaterialExtApplyTextureMatrix(stage, matrix) -> None:
    static RwMatrix texMat =

    RWFUNCTION(RWSTRING("RpNtlMaterialExtApplyTextureMatrix"))

    if matrix != None and False == rwMatrixTestFlags(matrix, rwMATRIXINTERNALIDENTITY):
        RwD3D9SetTextureStageState(stage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

        texMat.right.x = matrix.right.x
        texMat.right.y = matrix.right.y

        texMat.up.x = matrix.up.x
        texMat.up.y = matrix.up.y

        texMat.at.x = matrix.pos.x
        texMat.at.y = matrix.pos.y

        RwD3D9SetTransform(D3DTS_TEXTURE0 + stage, texMat)

    RWRETURNVOID()

def RpNtlMaterialExtSetEnvMapTexture(pMaterial, pTexture) -> "RwBool":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetEnvMapTexture"))
    RWASSERT( pMaterial != None)

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    RWASSERT( materialExt )

    if pTexture:
        if materialExt.pEnvMapTexture != None:
            RwTextureDestroy(materialExt.pEnvMapTexture)
            materialExt.pEnvMapTexture = RwTextureAddRef(pTexture)
        else:
            materialExt.pEnvMapTexture = RwTextureAddRef(pTexture)

        if materialExt.pEnvMapTexture != None:
            materialExt.uiFlag = materialExt.uiFlag | rpNTL_MATERIAL_ENV_MAP

        RWRETURN(True)
    else:
        if materialExt.pEnvMapTexture:
            RwTextureDestroy(materialExt.pEnvMapTexture)
            materialExt.pEnvMapTexture = None
            materialExt.uiFlag = materialExt.uiFlag & (not rpNTL_MATERIAL_ENV_MAP)

            RWRETURN(True)
        else:
            RWRETURN(False)


def RpNtlMaterialExtGetEnvMapTexture(pMaterial) -> "RwTexture":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtGetEnvMapTexture"))
    RWASSERT( pMaterial != None)
    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    RWRETURN(materialExt.pEnvMapTexture)

def RpNtlMaterialExtGetSkinColor(pMaterial) -> "RwRGBA":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtGetSkinColor"))

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    RWRETURN(materialExt.SkinColor)

def RpNtlMaterialExtSetSkinColor(pMaterial, pColor) -> None:
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetSkinColor"))

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    materialExt.SkinColor.red = pColor.red
    materialExt.SkinColor.green = pColor.green
    materialExt.SkinColor.blue = pColor.blue
    materialExt.SkinColor.alpha = pColor.alpha

    RWRETURNVOID()

def RpNtlMaterialExtGetDogiColor(pMaterial) -> "RwRGBA":
    materialExt = None

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    return (materialExt.DogiColor)

def RpNtlMaterialExtSetDogiColor(pMaterial, pColor) -> None:
    materialExt = None

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    materialExt.DogiColor.red = pColor.red
    materialExt.DogiColor.green = pColor.green
    materialExt.DogiColor.blue = pColor.blue
    materialExt.DogiColor.alpha = pColor.alpha

    return

def RpNtlMaterialExtSetAddColor(pMaterial, pColor) -> None:
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetAddColor"))

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    materialExt.addColor.red = pColor.red
    materialExt.addColor.green = pColor.green
    materialExt.addColor.blue = pColor.blue
    materialExt.addColor.alpha = 255

    if materialExt.addColor.red == 0 and materialExt.addColor.green == 0 and materialExt.addColor.blue == 0:
        materialExt.uiFlag = (materialExt.uiFlag) &(~rpNTL_MATERIAL_ADD_COLOR)
    else:
        materialExt.uiFlag = materialExt.uiFlag | rpNTL_MATERIAL_ADD_COLOR
    RWRETURNVOID()

def RpNtlMaterialExtGetAddColor(pMaterial) -> "RwRGBA":
    materialExt = None
    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtGetAddColor"))

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    RWRETURN(materialExt.addColor)

def RpNtlMaterialExtGetFlag(pMaterial) -> "RwUInt32":
    materialExt = None

    RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtGetRenderFlag"))
    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)

    RWRETURN(materialExt.uiFlag)

def RpNtlMaterialExtSetFlag(pMaterial, uiFlag) -> None:
    materialExt = None

    RWAPIFUNCTION(RWSTRING("RpToonMaterialExtSetRenderFlag"))

    materialExt = GetNtlMaterialExt(pMaterial, LocalOffset)
    materialExt.uiFlag = uiFlag

#
# void RpNtlMaterialExtSetCurUpgrade(RpMaterial *pMaterial, BYTE* _CurGrade)
# {
# RpNtlMaterialExt *materialExt = NULL;
#
# RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetUpgradeEffect"));
# materialExt = GetNtlMaterialExt(pMaterial, LocalOffset);
#
# materialExt->_CurItemGrade	= *_CurGrade;
# }
#
# void RpNtlMaterialExtSetCurUVAniTime(RpMaterial *pMaterial, RwReal* _CurUVAniTime)
# {
# RpNtlMaterialExt *materialExt = NULL;
#
# RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetUpgradeEffect"));
# materialExt = GetNtlMaterialExt(pMaterial, LocalOffset);
#
# materialExt->_CurUVAniTime	= *_CurUVAniTime;
# }
#
# BYTE RpNtlMaterialExtGetCurUpgrade(RpMaterial *pMaterial)
# {
# RpNtlMaterialExt *materialExt = NULL;
#
# RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetUpgradeEffect"));
# materialExt = GetNtlMaterialExt(pMaterial, LocalOffset);
#
# RWRETURN(materialExt->_CurItemGrade);
# }
#
# RwReal RpNtlMaterialExtGetCurUVAniTime(RpMaterial *pMaterial)
# {
# RpNtlMaterialExt *materialExt = NULL;
#
# RWAPIFUNCTION(RWSTRING("RpNtlMaterialExtSetUpgradeEffect"));
# materialExt = GetNtlMaterialExt(pMaterial, LocalOffset);
#
# RWRETURN(materialExt->_CurUVAniTime);
# }
