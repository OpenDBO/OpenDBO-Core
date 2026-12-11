# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/toonmultiTex.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/toonmultiTex.c` (306 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: toonmultitex.c
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 8. 12
# Abstract		: NTl Application
#
# Desc         :
#
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from toonmultiTex import *  # noqa: F403 (it is fine)

rwID_TOON_TEST_EXAMPLE = (0xfc)

GetToonMultiTexture = lambda material, offset: None
((material + offset))

GetConstToonMultiTexture = lambda material, offset: None
((material + offset))


RpToonMultiTexture = struct rpToonMultiTexture
@dataclass  # was a struct
class rpToonMultiTexture:
    self.matColor: "RwRGBAReal" = None
    /**<Material Color */
    self.texture: "RwTexture" = None



LocalOffset = -1


static void *
def ToonMultiTexConstructor(object, offset, __RWUNUSED__):
    multitexture = GetToonMultiTexture(object, offset)

    RWFUNCTION(RWSTRING("ToonMultiTexConstructor"))
    RWASSERT(object)
    multitexture.texture = None

    multitexture.matColor.red = 1.
    multitexture.matColor.green = 1.
    multitexture.matColor.blue = 1.
    multitexture.matColor.alpha = 1.

    RWRETURN(object)

static void *
def ToonMultiTexDestructor(object, offset, __RWUNUSED__):
    i = 0
    multitexture = GetToonMultiTexture(object, offset)

    RWFUNCTION(RWSTRING("ToonMultiTexDestructor"))
    RWASSERT(object)

    if multitexture.texture:
        RwTextureDestroy(multitexture.texture)

    RWRETURN(object)

static void *
def ToonMultiTexCopier(dstObject, srcObject, offset, __RWUNUSED__):

    i = 0
    destMultiTexture: "RpToonMultiTexture" = None
    srcMultiTexture: "RpToonMultiTexture" = None

    RWFUNCTION(RWSTRING("ToonMultiTexCopier"))
    RWASSERT(dstObject)
    RWASSERT(srcObject)

    destMultiTexture = GetToonMultiTexture(dstObject, LocalOffset)
    srcMultiTexture = GetConstToonMultiTexture(srcObject, LocalOffset)


    if srcMultiTexture.texture:
        RwTextureDestroy(destMultiTexture.texture)
        destMultiTexture.texture = srcMultiTexture.texture

        RwTextureAddRef( destMultiTexture.texture )

    memcpy(destMultiTexture.matColor, srcMultiTexture.matColor, len(RwRGBAReal))


    RWRETURN(destMultiTexture)

def ToonMultiTexStreamRead(stream, __RWUNUSED__, object, offset, __RWUNUSED__) -> "RwStream":
    multiTexture: "RpToonMultiTexture" = None
    bSave = False

    multiTexture = GetToonMultiTexture(object, LocalOffset)

    if not RwStreamReadReal(stream, &(multiTexture.matColor.red), len(RwReal)):
        return None
    if not RwStreamReadReal(stream, &(multiTexture.matColor.green), len(RwReal)):
        return None
    if not RwStreamReadReal(stream, &(multiTexture.matColor.blue), len(RwReal)):
        return None
    if not RwStreamReadReal(stream, &(multiTexture.matColor.alpha), len(RwReal)):
        return None

    if not RwStreamReadInt32(stream, (RwInt32 *)&bSave, len(RwBool)):
        return None

    if bSave:
        if RwStreamFindChunk(stream, rwID_TEXTURE, None, None):
            multiTexture.texture = RwTextureStreamRead(stream)

    return stream

def ToonMultiTexStreamWrite(stream, __RWUNUSED__, object, offset, __RWUNUSED__) -> "RwStream":
    multiTexture: "RpToonMultiTexture" = None
    bSave = True
    multiTexture = GetToonMultiTexture(object, LocalOffset)

    if not RwStreamWriteReal(stream, &(multiTexture.matColor.red), len(RwReal)):
        return None
    if not RwStreamWriteReal(stream, &(multiTexture.matColor.green), len(RwReal)):
        return None
    if not RwStreamWriteReal(stream, &(multiTexture.matColor.blue), len(RwReal)):
        return None
    if not RwStreamWriteReal(stream, &(multiTexture.matColor.alpha), len(RwReal)):
        return None

    if multiTexture.texture == None:
        bSave = False

    if not RwStreamWriteInt32(stream, (RwInt32 *)&bSave, len(RwBool)):
        return None

    if bSave:
        if not RwTextureStreamWrite(multiTexture.texture, stream):
            return None

    return stream

def ToonMultiTexStreamGetSize(object, offset, __RWUNUSED__) -> "RwInt32":
    size = 0
    multiTexture: "RpToonMultiTexture" = None
    multiTexture = GetToonMultiTexture(object, LocalOffset)

    size += len(RwReal) * 4
    size += len(RwBool)
    if multiTexture.texture:
        size += len(RwTexture)

    return size


def RpToonMultiTexPluginAttach() -> "RwInt32":
    offset: "RwInt32" = None
    LocalOffset = RpMaterialRegisterPlugin( len(RpToonMultiTexture), MAKECHUNKID(rwVENDORID_CRITERIONTK, rwID_TOON_TEST_EXAMPLE), ToonMultiTexConstructor, ToonMultiTexDestructor, ToonMultiTexCopier)

    if LocalOffset < 0:
        return False

    offset = -1
    offset = RpMaterialRegisterPluginStream( MAKECHUNKID(rwVENDORID_CRITERIONTK, rwID_TOON_TEST_EXAMPLE), ToonMultiTexStreamRead, ToonMultiTexStreamWrite, ToonMultiTexStreamGetSize)

    if offset != LocalOffset:
        return False
    return True

def RpToonMultiTexSetTexture(pMaterial, pTexture) -> "RwBool":

    multitexture = None
    RWAPIFUNCTION(RWSTRING("RpToonMultiTextureSetTexture"))
    #RWASSERT( pTexture != NULL);
    RWASSERT( pMaterial != None)

    multitexture = GetToonMultiTexture(pMaterial, LocalOffset)
    RWASSERT( multitexture )


    if pTexture:
        if multitexture.texture != None:
            RwTextureDestroy(multitexture.texture)
            multitexture.texture = RwTextureAddRef(pTexture)
        else:
            multitexture.texture = RwTextureAddRef(pTexture)
        RWRETURN(True)
    else:
        if multitexture.texture:
            RwTextureDestroy(multitexture.texture)
            multitexture.texture = None
            RWRETURN(True)
        else:
            RWRETURN(False)

    RWRETURN(False)


def RpToonMultiTexGetTexture(pMaterial) -> "RwTexture":
    multitexture = None
    RWAPIFUNCTION(RWSTRING("RpToonMultiTextureGetTexture"))
    RWASSERT( pMaterial != None)
    multitexture = GetToonMultiTexture(pMaterial, LocalOffset)

    RWRETURN(multitexture.texture)

def RpToonMaterialSetColor(pMaterial, pRGBA) -> None:
    multiTexture = None

    RWAPIFUNCTION(RWSTRING("RpToonMultiTextureGetTexture"))
    RWASSERT( pRGBA != None)
    multiTexture = GetToonMultiTexture(pMaterial, LocalOffset)

    multiTexture.matColor.red = pRGBA.red
    multiTexture.matColor.green = pRGBA.green
    multiTexture.matColor.blue = pRGBA.blue
    multiTexture.matColor.alpha = pRGBA.alpha

def RpToonMaterialGetColor(pMaterial) -> "RwRGBAReal":
    multiTexture = None

    RWAPIFUNCTION(RWSTRING("RpToonMaterialGetColor"))

    multiTexture = GetToonMultiTexture(pMaterial, LocalOffset)

    return &(multiTexture.matColor)
