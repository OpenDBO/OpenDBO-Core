# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldplugin_c.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldplugin.c` (534 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldplugin.h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose : creates a bsp in a quad-tree arrangement for the interlocking tiles to reside in.
#


import d3d9  # surely this is on PyPI
from ntlworldplugin import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)
import rwcore  # surely this is on PyPI


def _rpNtlWorldD3D9RenderCallback(repEntry, object, type, flags) -> None:
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    lighting: "RwBool" = None
    vertexAlphaBlend: "RwBool" = None
    lastRenderFlags: "RwUInt32" = None
    pNtlWorldSectorSplat: "sRpNtlWorldSectorSplat" = None

    #
    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    resEntryHeader = (repEntry + 1)

    #
    # Data shared between meshes
    if resEntryHeader.indexBuffer != None:
        RwD3D9SetIndices(resEntryHeader.indexBuffer)

    # Set the stream sources
    _rwD3D9SetStreams(resEntryHeader.vertexStream, resEntryHeader.useOffsets)

    #
    # Vertex Declaration

    RwD3D9SetVertexDeclaration(resEntryHeader.vertexDeclaration)

    # check lighting
    RwD3D9GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting == False:
        if (flags & rxGEOMETRY_PRELIT) == 0:
            #D3D9DefaultRenderBlack(resEntryHeader,
            #	(flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0);

            return  #RWRETURNVOID();

    # Get vertex alpha Blend state
    vertexAlphaBlend = _rwD3D9RenderStateIsVertexAlphaEnable()

    # force refresh
    lastRenderFlags = 0x80000000

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        material: "RpMaterial" = None
        matcolor: "RwRGBA" = None
        currentRenderFlags = 0

        #RWASSERT(instancedData->material != NULL);

        material = instancedData.material

        matcolor = &(material.color)

        if (0xFF != matcolor.alpha) or instancedData.vertexAlpha:
            if vertexAlphaBlend == False:
                vertexAlphaBlend = True

                _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            if vertexAlphaBlend != False:
                vertexAlphaBlend = False

                _rwD3D9RenderStateVertexAlphaEnable(False)
        #
        # if (lighting)
        # {
        # RwD3D9SetSurfaceProperties(&(material->surfaceProps), matcolor, flags);
        # }
        # else
        # {
        # if (flags & rxGEOMETRY_MODULATE)
        # {
        # if (*((const RwUInt32 *)matcolor) != 0xffffffff)
        # {
        # RwUInt32 tFactor;
        #
        # currentRenderFlags |= RENDERFLAGS_HAS_TFACTOR;
        #
        # tFactor =
        # ((((RwUInt32)matcolor->alpha)<<24)|(((RwUInt32)matcolor->red)<<16)|(((RwUInt32)matcolor->green)<<8)|((RwUInt32)matcolor->blue));
        #
        # RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, tFactor);
        # }
        # }
        # }
        #
        # if (material->texture != NULL && (flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0)
        # {
        # currentRenderFlags |= RENDERFLAGS_HAS_TEXTURE;
        #
        # RwD3D9SetTexture(material->texture, 0);
        # }
        # else
        # {
        # RwD3D9SetTexture(NULL, 0);
        # }
        pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(material)
        RwD3D9SetTexture(pNtlWorldSectorSplat.pTextureBase, 0)

        #IDirect3DDevice9_SetTexture()
        #LPDIRECT3DBASETEXTURE9
        #DXCHECK(IDirect3DDevice9_SetTexture(_RwD3DDevice, stage,
        #	(LPDIRECT3DBASETEXTURE9)(rasExt->texture)));

        #RwRenderStateSet(rwRENDERSTATETEXTUREADDRESS, rwTEXTUREADDRESSWRAP);

        RwD3D9SetSamplerState(0, D3DSAMP_ADDRESSU, D3DTADDRESS_WRAP)
        RwD3D9SetSamplerState(0, D3DSAMP_ADDRESSV, D3DTADDRESS_WRAP)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
        #
        # RwD3D9SetTexture(material->texture, 0);
        # if (currentRenderFlags != lastRenderFlags)
        # {
        # if (currentRenderFlags & RENDERFLAGS_HAS_TEXTURE)
        # {
        # if ((lastRenderFlags & RENDERFLAGS_HAS_TEXTURE) == 0)
        # {
        # RwD3D9SetTextureStageState(0, D3DTSS_COLOROP,   D3DTOP_MODULATE);
        # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE);
        # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE);
        #
        # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP,   D3DTOP_MODULATE);
        # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE);
        # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE);
        # }
        #
        # if (currentRenderFlags & RENDERFLAGS_HAS_TFACTOR)
        # {
        # RwD3D9SetTextureStageState(1, D3DTSS_COLOROP,   D3DTOP_MODULATE);
        # RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_CURRENT);
        # RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_TFACTOR);
        #
        # RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP,   D3DTOP_MODULATE);
        # RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT);
        # RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_TFACTOR);
        # }
        # else
        # {
        # if (lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR))
        # {
        # RwD3D9SetTextureStageState(1, D3DTSS_COLOROP,   D3DTOP_DISABLE);
        # RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP,   D3DTOP_DISABLE);
        # }
        # }
        # }
        # else
        # {
        # if (currentRenderFlags & RENDERFLAGS_HAS_TFACTOR)
        # {
        # RwD3D9SetTextureStageState(0, D3DTSS_COLOROP,   D3DTOP_MODULATE);
        # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE);
        # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR);
        #
        # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP,   D3DTOP_MODULATE);
        # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE);
        # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR);
        # }
        # else
        # {
        # RwD3D9SetTextureStageState(0, D3DTSS_COLOROP,   D3DTOP_SELECTARG2);
        # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE);
        #
        # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP,   D3DTOP_SELECTARG2);
        # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE);
        # }
        #
        # if (lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR))
        # {
        # RwD3D9SetTextureStageState(1, D3DTSS_COLOROP,   D3DTOP_DISABLE);
        # RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP,   D3DTOP_DISABLE);
        # }
        # }
        #
        # lastRenderFlags = currentRenderFlags;
        # }

        # Vertex shader

        RwD3D9SetVertexShader(instancedData.vertexShader)


        # Render

        if resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)

            dGET_WORLD_PARAM().WorldPolyCnt += instancedData.numPrimitives
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

            dGET_WORLD_PARAM().WorldPolyCnt += instancedData.numPrimitives

        # Move onto the next instancedData
        instancedData += 1


    #
    # if (lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR))
    # {
    # RwD3D9SetTextureStageState(1, D3DTSS_COLOROP,   D3DTOP_DISABLE);
    # RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP,   D3DTOP_DISABLE);
    # }
    #
    # }
    #RWRETURNVOID();

    return

#
# _rpNtlWorldSectorAtomicPipeline :
def _rpNtlWorldSectorAtomicPipeline() -> "RxPipeline":
    pipe = RxPipelineCreate()

    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_NTL_WORLD

        lpipe = RxPipelineLock(pipe)
        if lpipe:
            pInstanceNode: "RxNodeDefinition" = None

            # Get the instance pNode definition
            pInstanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()

            # Add the pNode to the pipeline
            lpipe = RxLockedPipeAddFragment(lpipe, None, pInstanceNode, None)

            # Unlock the pipeline
            lpipe = RxLockedPipeUnlock(lpipe)

            return pipe

        RxPipelineDestroy(pipe)

    return None

def rpNtlWorldSectorPipeLineDelete() -> None:
    RxPipelineDestroy(D3D9NtlWorldSectorAtomicPipeline)
    D3D9NtlWorldSectorAtomicPipeline = None

def rpNtlWorldSectorPipeLineCreate() -> "RwBool":
    pInstanceNode: "RxNodeDefinition" = None
    pNode: "RxPipelineNode" = None

    # create a new atomic pipeline
    D3D9NtlWorldSectorAtomicPipeline = _rpNtlWorldSectorAtomicPipeline()

    if not D3D9NtlWorldSectorAtomicPipeline:
        return False

    pInstanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()

    pNode = RxPipelineFindNodeByName(D3D9NtlWorldSectorAtomicPipeline, pInstanceNode.name, None, None)

    # set Lighting callback - just turn it off for now to prevent hw lighting being set up
    RxD3D9AllInOneSetLightingCallBack(pNode, None)

    # node rendercallback
    RxD3D9AllInOneSetRenderCallBack(pNode, _rpNtlWorldD3D9RenderCallback)

    return True

#
# NtlWorldGlobalDataConstructor :
def NtlWorldGlobalDataConstructor(unused, __RWUNUSED__, __RWUNUSED__) -> None:
    dNTL_WORLD_GLOBAL(WorldSectorCBRender) = RpNtlWorldSectorRender
    dNTL_WORLD_GLOBAL(pSectorFreelist) = RwFreeListCreateAndPreallocateSpace(len(sNtlWorldSector), dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum, 4, 1, None, rwMEMHINTDUR_EVENT)

    # create a world sector pipeline 메모리 조심
    rpNtlWorldSectorPipeLineCreate()

    return unused

#
# NtlWorldGlobalDataDestructor :
def NtlWorldGlobalDataDestructor(unused, __RWUNUSED__, __RWUNUSED__) -> None:
    RwFreeListDestroy(dNTL_WORLD_GLOBAL(pSectorFreelist))

    rpNtlWorldSectorPipeLineDelete()

    return unused

#
# NtlWorldLocalDataConstructor :
def NtlWorldLocalDataConstructor(pWorldSector, __RWUNUSED__, __RWUNUSED__) -> None:
    if NtlWorldLocalOffset > 0:
        dNTL_WORLD_LOCAL(pWorldSector, pNtlSector) = None

    return pWorldSector


#
# NtlWorldLocalDataDestructor :
def NtlWorldLocalDataDestructor(pWorldSector, __RWUNUSED__, __RWUNUSED__) -> None:
    if dNTL_WORLD_LOCAL(pWorldSector, pNtlSector):
        _RpNtlWorldSectorGeometryDelete(pWorldSector)

    return pWorldSector


#
# NtlWorldLocalDataCopier :
def NtlWorldLocalDataCopier(pDstWorldSector, pSrcWorldSector, __RWUNUSED__, __RWUNUSED__) -> None:
    # Note that copying a world in this way will cause problems on destruction
    dNTL_WORLD_LOCAL(pDstWorldSector, pNtlSector) = dNTL_WORLD_LOCAL(pSrcWorldSector, pNtlSector)

    return pDstWorldSector

#
# NtlWorldSectorDataConstructor :
def NtlWorldSectorLocalDataConstructor(pWorldSector, __RWUNUSED__, __RWUNUSED__) -> None:
    if NtlWorldSectorLocalOffset > 0:
        dNTL_WORLD_SECTOR_LOCAL(pWorldSector, pParentFrame) = None

    return pWorldSector


#
# NtlWorldSectorDataDestructor :
def NtlWorldSectorLocalDataDestructor(pWorldSector, __RWUNUSED__, __RWUNUSED__) -> None:
    if dNTL_WORLD_SECTOR_LOCAL(pWorldSector, pParentFrame):
        # Destroy the frame once all the atomics that use it are gone
        RwFrameDestroy(dNTL_WORLD_SECTOR_LOCAL(pWorldSector, pParentFrame))

    return pWorldSector


#
# NtlWorldSectorDataCopier :
def NtlWorldSectorLocalDataCopier(pDstWorldSector, pSrcWorldSector, __RWUNUSED__, __RWUNUSED__) -> None:
    # Copying the frame from one world to another like this will cause problems on destruction
    dNTL_WORLD_SECTOR_LOCAL(pDstWorldSector, pParentFrame) = dNTL_WORLD_SECTOR_LOCAL(pSrcWorldSector, pParentFrame)

    return pDstWorldSector

#
# RpNtlWorldAttach : attach ntl wolrd plugin
def RpNtlWorldAttach() -> "RwBool":
    # registers a plugin and reserves some space within the global engine space
    NtlWorldGlobalOffset = RwEngineRegisterPlugin(len(sNtlWorldGlobals), MAKECHUNKID(rwVENDORID_CRITERIONTK, dID_NTL_WORLD), NtlWorldGlobalDataConstructor, NtlWorldGlobalDataDestructor)

    if NtlWorldGlobalOffset < 0:
        return False

    # register a plugin and reserve some space within a world sector
    NtlWorldLocalOffset = RpWorldSectorRegisterPlugin(len(sNtlWorldLocals), MAKECHUNKID(rwVENDORID_CRITERIONTK, dID_NTL_WORLD), NtlWorldLocalDataConstructor, NtlWorldLocalDataDestructor, NtlWorldLocalDataCopier)

    if NtlWorldLocalOffset < 0:
        return False

    # register a plugin and reserve some space within a world
    NtlWorldSectorLocalOffset = RpWorldRegisterPlugin(len(sNtlSectorLocals), MAKECHUNKID(rwVENDORID_CRITERIONTK, dID_NTL_WORLD), NtlWorldSectorLocalDataConstructor, NtlWorldSectorLocalDataDestructor, NtlWorldSectorLocalDataCopier)

    if NtlWorldSectorLocalOffset < 0:
        return False

    return True

#
# RpNtlWorldSectorGeometryCreate :
def RpNtlWorldSectorGeometryCreate(pWorldSector) -> "RwBool":
    dNTL_WORLD_LOCAL(pWorldSector, pNtlSector) = _RpNtlWorldSectorGeometryCreate(pWorldSector)

    return True

def RpNtlWorldSectorGeometryDelete(pWorldSector) -> "RwBool":
    _RpNtlWorldSectorGeometryDelete(pWorldSector)

    return True

def RpNtlWorldSectorGeometryCreateFromFile(pWorldSector, pSectorFileName, pFile) -> "RwBool":
    _RpNtlWorldSectorGeometryLoadFromFile(pWorldSector, pSectorFileName, pFile)

    return True

def RpNtlWorldSectorGeometryDeleteIntoFile(pWorldSector, pSectorFileName, pFile) -> "RwBool":
    _RpNtlWorldSectorGeometrySaveIntoFile(pWorldSector, pSectorFileName, pFile)

    return True

#
# RpNtlWorldSectorRender :
def RpNtlWorldSectorRender(pRpWorldSector) -> "RpWorldSector":
    pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector)

    if pNtlSector:
        pAtomic = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector).pAtomic

        if pAtomic:
            RpAtomicRender(pAtomic)

    return pRpWorldSector
