# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/NormEnvMap.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/NormEnvMap.cpp` (276 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)
from NormEnvMap import *  # noqa: F403 (it is fine)

#
#
static RpAtomic *
def AtomicNormalMapTextureSpaceEnable(atomic, data):
    pipe: "RpNormMapAtomicPipeline" = None
    bAnim = data
    if bAnim:
        pipe = rpNORMMAPATOMICSKINNEDPIPELINE
    else:
        pipe = rpNORMMAPATOMICSTATICPIPELINE

    RpNormMapAtomicInitialize(atomic, pipe)

    return (atomic)

#
#

#
#
static RpAtomic *
def AtomicSetPipeline(atomic, data):
    RpAtomicSetPipeline(atomic, data)

    return (atomic)

#
#

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def NormalMapTextureSpaceCreateFromTexture(self, texture, bumpness) -> "RwTexture":

    raster: "RwRaster" = None
    normalmap = None

    raster = RwTextureGetRaster(texture)
    if raster != None:
        RwUInt32 width, height
        image: "RwImage" = None
        clamp: "RwBool" = None
        rasterFlags: "RwUInt32" = None
        rasternormalmap: "RwRaster" = None

        width = RwRasterGetWidth(raster)
        height = RwRasterGetHeight(raster)

        image = RwImageCreate(width, height, 32)
        RwImageAllocatePixels(image)
        RwImageSetFromRaster(image, raster)

        clamp = (RwTextureGetAddressingU(texture) == rwTEXTUREADDRESSCLAMP or RwTextureGetAddressingV(texture) == rwTEXTUREADDRESSCLAMP)

        rasterFlags = (RwRasterGetType(raster) | #ifdef FAST_MODE (RwRasterGetFormat(raster) & (rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP)) | #else (RwRasterGetFormat(raster) & rwRASTERFORMATMIPMAP) | #endif rwRASTERFORMAT888)

        rasternormalmap = NormalMapTextureSpaceCreateFromImage(image, rasterFlags, clamp, bumpness)

        # Create texture
        normalmap = RwTextureCreate(rasternormalmap)

        RwTextureSetFilterMode(normalmap, RwTextureGetFilterMode(texture))
        RwTextureSetAddressingU(normalmap, RwTextureGetAddressingU(texture))
        RwTextureSetAddressingV(normalmap, RwTextureGetAddressingV(texture))

        RwImageDestroy(image)

    return normalmap


def NormalMapTextureSpaceCreateFromImage(self, image, rasterFlags, clamp, bumpness) -> "RwRaster":

    RwInt32 width, height
    rasternormalmap: "RwRaster" = None

    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)

    rasternormalmap = RwRasterCreate(width, height, 32, rasterFlags)

    if rasternormalmap != None:
        imagenormalmap = None

        # #ifdef FAST_MODE  (preprocessor? i barely know her)
        imagenormalmap = RtNormMapCreateFromImage(image, clamp, bumpness)

        if imagenormalmap != None:
            RwRasterSetFromImage(rasternormalmap, imagenormalmap)

            RwImageDestroy(imagenormalmap)
        # #else
        RwUInt32 n, nummipmaps

        width = RwRasterGetWidth(rasternormalmap)
        height = RwRasterGetHeight(rasternormalmap)
        nummipmaps = RwRasterGetNumLevels(rasternormalmap)

        for n in range(0, nummipmaps):
            RwRasterLock(rasternormalmap, n, rwRASTERLOCKWRITE | rwRASTERLOCKNOFETCH)

            if RwImageGetWidth(image) != width or RwImageGetHeight(image) != height:
                imagemipmap: "RwImage" = None

                imagemipmap = RwImageCreateResample(image, width, height)
                if imagemipmap != None:
                    imagenormalmap = RtNormMapCreateFromImage(imagemipmap, clamp, bumpness)

                    RwImageDestroy(imagemipmap)
            else:
                imagenormalmap = RtNormMapCreateFromImage(image, clamp, bumpness)

            if imagenormalmap != None:
                RwRasterSetFromImage(rasternormalmap, imagenormalmap)

                RwImageDestroy(imagenormalmap)

                imagenormalmap = None

            RwRasterUnlock(rasternormalmap)

            width /= 2
            if width == 0:
                width = 1

            height /= 2
            if height == 0:
                height = 1

            bumpness *= 0.5
        # #endif

    return rasternormalmap


def SetNormMap(self, pMaterial, bEnable) -> None:
    if not pMaterial:
        return

    if not bEnable:
        RpNormMapMaterialSetNormMapTexture(pMaterial, None)
        return

    pTextureNorm = NormalMapTextureSpaceCreateFromTexture(pMaterial.texture, False)
    if pTextureNorm:
        RwTextureSetFilterMode(pTextureNorm, rwFILTERLINEARMIPLINEAR)

        RpNormMapMaterialSetNormMapTexture(pMaterial, pTextureNorm)

        RwTextureDestroy(pTextureNorm)

def SetEnvMap(self, pMaterial, pTexture) -> None:
    if not pMaterial:
        return

    if pTexture == None:
        RpNormMapMaterialSetEnvMapTexture(pMaterial, None)
        return

    RwTextureSetFilterMode(pTexture, rwFILTERLINEARMIPLINEAR)
    RwTextureSetAddressing(pTexture, rwTEXTUREADDRESSCLAMP)
    RpNormMapMaterialSetEnvMapTexture(pMaterial, pTexture)
    RpNormMapMaterialSetEnvMapCoefficient(pMaterial, 1.0)
    RpNormMapMaterialModulateEnvMap(pMaterial, False)
    RpNormMapMaterialSetEnvMapFrame(pMaterial, None)

    #RpMatFXMaterialSetEffects(pMaterial, rpMATFXEFFECTENVMAP);
    #RpMatFXMaterialSetupEnvMap(pMaterial, pTexture, NULL, FALSE, 1.0f);



def SetEnableNormMap(self, pClump, bEnable) -> None:
    if not pClump:
        return

    bAnim = IsAnim(pClump)

    if bEnable:
        RpClumpForAllAtomics(pClump, AtomicNormalMapTextureSpaceEnable, bAnim)
    else:
        if bAnim:
            RpClumpForAllAtomics(pClump, AtomicSetPipeline, RpSkinGetD3D9Pipeline(rpSKIND3D9PIPELINEGENERIC))
        else:
            RpClumpForAllAtomics(pClump, AtomicSetPipeline, RpAtomicGetDefaultPipeline())

def IsAnim(self, pClump) -> "RwBool":
    if not pClump:
        return False

    pBaseHierarchy = Helper_GetHierarchyClump(pClump)
    if not pBaseHierarchy:
        return False

    if RpHAnimHierarchyGetFlags(pBaseHierarchy) & rpHANIMHIERARCHYUPDATELTMS:
        return True

    return False

def SetEnvMapShininess(self, pMaterial, fShininess) -> None:
    RpNormMapMaterialSetEnvMapCoefficient(pMaterial, fShininess)
