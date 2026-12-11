# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldplugin.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldplugin.cpp` (3192 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldplugin.cpp
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose : ntl world plugin
#
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from ntlworldplugin import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)
from ntlworldsectorinfo import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from Ntlcoreutil import *  # noqa: F403 (it is fine)
from NtlWorldSectorLOD import *  # noqa: F403 (it is fine)
from ntlworlddi import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldShadow import *  # noqa: F403 (it is fine)
from NtlWorldSectorPVS import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from TextureStageStateView import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)

from NtlPLOptionManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlTerrainShader import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def _RpNtlWorldSectorIsFullFogged(pNtlWorldSector) -> "RwBool":
    # #ifdef dNTL_WORLD_TOOL_MODE
    if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_FOG_ACTIVATION):
        return pNtlWorldSector.m_bFullFogged = False
    # #endif
    pmatCamera = RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))
    plane: "RwPlane" = None
    uiTemp = 0

    RwD3D9GetRenderState(D3DRS_FOGEND, (void*)&uiTemp)

    plane.normal = pmatCamera.at
    plane.distance = RwV3dDotProduct(&(pmatCamera.at * CNtlMath.DWtoF(uiTemp) + pmatCamera.pos), pmatCamera.at)

    if RpNtlFarPlaneFrustumTestSphere(CNtlPLGlobal.m_RwCamera, pNtlWorldSector.m_pAtomic.worldBoundingSphere, plane):
        return pNtlWorldSector.m_bFullFogged = False
    return pNtlWorldSector.m_bFullFogged = True

    # 	CNtlPLVisualManager* pSceneManager = static_cast<CNtlPLVisualManager*>(GetSceneManager());
    #
    # 	RwV3d SamplePt;
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    #
    # 	RwV3d	CurPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera)));
    # 	RwReal	CurDis = RwV3dLength(&(CurPos - SamplePt));
    #
    # 	RwUInt32 i = 0;
    # 	RwD3D9GetRenderState(D3DRS_FOGEND, (void*)&i);
    # 	RwReal FloatDist = CNtlMath::DWtoF(i);
    #
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x - dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z - dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    # 	CurDis = RwV3dLength(&(CurPos - SamplePt));
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x + dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z - dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    # 	CurDis = RwV3dLength(&(CurPos - SamplePt));
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x + dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z + dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    # 	CurDis = RwV3dLength(&(CurPos - SamplePt));
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x - dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z + dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    # 	CurDis = RwV3dLength(&(CurPos - SamplePt));
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	return pNtlWorldSector->m_bFullFogged = TRUE;

def _RpNtlWorldSectorCullCheck(pNtlWorldSector) -> "RwBool":
    # not render
    if CNtlPLGlobal.m_UseTerrainPVSMode and not pNtlWorldSector.m_pNtlWorldSectorPVS.GetVisibility():
        return pNtlWorldSector.m_bCullCheck = True

    if pNtlWorldSector.m_IsCulled:
        return pNtlWorldSector.m_bCullCheck = True

    # #ifdef dNTL_WORLD_TOOL_MODE
    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_MINI_INDOOR_CULL):
        # #endif
        if CNtlPLWorldState.GetActiveMiniIndoor() and CNtlPLWorldState.GetActiveMiniIndoor().GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE:
            return pNtlWorldSector.m_bCullCheck = True
        # #ifdef dNTL_WORLD_TOOL_MODE
    # #endif

    if RwCameraFrustumTestSphere(RWSRCGLOBAL(curCamera), RpAtomicGetWorldBoundingSphere(pNtlWorldSector.m_pAtomic)) == rwSPHEREOUTSIDE:
        return pNtlWorldSector.m_bCullCheck = True

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD and pNtlWorldSector.OccluderQuery(COccluderProxy.EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_TERRAIN, pNtlWorldSector.m_pAtomic.worldBoundingSphere, 0):
        return pNtlWorldSector.m_bCullCheck = True

    return pNtlWorldSector.m_bCullCheck = False

def _RpNtlWorldSectorBLayerRender(pInstancedData, pResEntryHeader, bRenderTex) -> None:
    pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
    pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

    RwD3D9SetTexture(None, 0)

    if bRenderTex:
        RwD3D9SetTexture(pNtlWorldSector.m_pTextureBase, 1)
    else:
        RwD3D9SetTexture(None, 1)

    RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMatBase[0])
    RwD3D9SetTransform(D3DTS_TEXTURE1, pNtlWorldSector.m_TextureMatBase[1])

    _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

def _RpNtlWorldSectorDLayerRender(pInstancedData, pResEntryHeader) -> None:
    pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
    pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        if pNtlWorldSector.m_pTextureSplat[i] and pNtlWorldSector.m_pTextureAlpha[i]:
            RwD3D9SetTexture(pNtlWorldSector.m_pTextureAlpha[i], 0)
            RwD3D9SetTexture(pNtlWorldSector.m_pTextureSplat[i], 1)
            RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMat[i][0])
            RwD3D9SetTransform(D3DTS_TEXTURE1, pNtlWorldSector.m_TextureMat[i][1])

            _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

def _rpNtlWorldWaterD3D9RenderCallback(repEntry, object, type, flags) -> None:
    def NTL_SPROFILE(_rpNtlWorldWaterD3D9RenderCallback):

        pResEntryHeader: "RxD3D9ResEntryHeader" = None
    pInstancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    # get d3d devices
    pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    pResEntryHeader = (repEntry + 1)

    # Vertex Declaration
    RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

    #* Get the instanced data */
    pInstancedData = (pResEntryHeader + 1)

    # Get the number of meshes
    numMeshes = pResEntryHeader.numMeshes
    if numMeshes:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pMaterial = pInstancedData.material
            pMatcolor = &(pMaterial.color)

            RwD3D9SetVertexShader(pInstancedData.vertexShader)

            pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
            pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector
            pSceneManager = CNtlPLVisualManager(GetSceneManager())

            # 			if(_RpNtlWorldSectorCullCheck(pNtlWorldSector))
            # 			{
            # 				pInstancedData++;
            # 				continue;
            # 			}
            pSceneManager.GetWorld().RenderWater(pNtlWorldSector, pInstancedData, pResEntryHeader)
        if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def _RpNtlWorldD3D9RenderCallback(repEntry, object, type, flags) -> None:
        def NTL_SPROFILE(_RpNtlWorldD3D9RenderCallback):

            pResEntryHeader: "RxD3D9ResEntryHeader" = None
        pInstancedData: "RxD3D9InstanceData" = None
        numMeshes: "RwInt32" = None

        # get d3d devices
        pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

        # Set the Default Pixel shader
        RwD3D9SetPixelShader(None)

        # Set clipping
        _rwD3D9EnableClippingIfNeeded(object, type)

        # Get header
        pResEntryHeader = (repEntry + 1)

        # Vertex Declaration
        RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

        # Get the instanced data
        pInstancedData = (pResEntryHeader + 1)

        # Get the number of meshes
        numMeshes = pResEntryHeader.numMeshes
        if numMeshes:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                pMaterial: "RpMaterial" = None
                pMatcolor: "RwRGBA" = None

                pMaterial = pInstancedData.material
                pMatcolor = &(pMaterial.color)

                # Vertex shader
                RwD3D9SetVertexShader(pInstancedData.vertexShader)

                pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
                pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

                # 			if(_RpNtlWorldSectorCullCheck(pNtlWorldSector))
                # 			{
                # 				continue;
                # 			}

                bRenderTex = not _RpNtlWorldSectorIsFullFogged(pNtlWorldSector)
                if bRenderTex and pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:

                    ##ifdef dNTL_WORLD_TOOL_MODE
                    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                        pass  # TODO(snake): port the rest of this
                        ##endif
                    if True:  # scoped block (python does not have those, so here is an if)
                        BeginTerrrainShadowState()

                        RwD3D9SetTransform(D3DTS_TEXTURE2, pNtlWorldSector.m_pNtlWorldShadow.m_matTex)
                        RwD3D9SetTexture(pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow, 2)

                BegTerrainLayerCommonState()
                    BegTerrainBaseLayerState(pNtlWorldSector.m_IsTileTransparency)
                        _RpNtlWorldSectorBLayerRender(pInstancedData, pResEntryHeader, bRenderTex)
                    EndTerrainBaseLayerState(pNtlWorldSector.m_IsTileTransparency)

                    if bRenderTex:
                        BegTerrainDetailLayerState(pNtlWorldSector.m_IsTileTransparency)
                            _RpNtlWorldSectorDLayerRender(pInstancedData, pResEntryHeader)
                        EndTerrainDetailLayerState(pNtlWorldSector.m_IsTileTransparency)

                    # #ifdef dNTL_WORLD_TOOL_MODE
                    _RpNtlWorldSectorWireSolid(pInstancedData, pResEntryHeader)
                    # #endif
                EndTerrainLayerCommonState()

                if bRenderTex and pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:
                    ##ifdef dNTL_WORLD_TOOL_MODE
                    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                        pass  # TODO(snake): port the rest of this
                        ##endif
                    if True:  # scoped block (python does not have those, so here is an if)
                        EndTerrrainShadowState()
            if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
            # Move onto the next pInstancedData

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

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
    NtlTerrainShaderRelease()
    RxPipelineDestroy(D3D9NtlWorldSectorAtomicPipeline)
    D3D9NtlWorldSectorAtomicPipeline = None

    RxPipelineDestroy(D3D9NtlWorldWaterSectorAtomicPipeline)
    D3D9NtlWorldWaterSectorAtomicPipeline = None

def RpNtlWorldSectorGeomSetRenderCB() -> "RwBool":
    # set Lighting callback - just turn it off for now to prevent hw lighting being set up
    RxD3D9AllInOneSetLightingCallBack(g_pNodeWorld, None)

    rxD3D9AllInOneRenderCallBack = None
    bCombine = False

    # #ifdef dNTL_WORLD_COMBINE
    if CNtlPLOptionManager.GetInstance().GetTerrainTextrueCombine():
        rxD3D9AllInOneRenderCallBack = _RpNtlWorldD3D9RenderCallback02
    else:
        rxD3D9AllInOneRenderCallBack = None
    # #endif

    if not rxD3D9AllInOneRenderCallBack:
        pD3DCaps = RwD3D9GetCaps()

        if pD3DCaps.MaxSimultaneousTextures >= 8:
            rxD3D9AllInOneRenderCallBack = _RpNtlWorldD3D9RenderCallback01
        else:
            rxD3D9AllInOneRenderCallBack = _RpNtlWorldD3D9RenderCallback

    RxD3D9AllInOneSetRenderCallBack(g_pNodeWorld, rxD3D9AllInOneRenderCallBack)

    return True

def RpNtlWorldSectorWaterGeomSetRenderCB() -> "RwBool":
    # set Lighting callback - just turn it off for now to prevent hw lighting being set up
    RxD3D9AllInOneSetLightingCallBack(g_pNodeWorldWater, None)

    # node rendercallback
    RxD3D9AllInOneSetRenderCallBack(g_pNodeWorldWater, _rpNtlWorldWaterD3D9RenderCallback)

    return True

def rpNtlWorldSectorPipeLineCreate() -> "RwBool":
    NTL_FUNCTION("rpNtlWorldSectorPipeLineCreate")

    pInstanceNode: "RxNodeDefinition" = None


    # create a new atomic pipeline
    D3D9NtlWorldSectorAtomicPipeline = _rpNtlWorldSectorAtomicPipeline()
    D3D9NtlWorldWaterSectorAtomicPipeline = _rpNtlWorldSectorAtomicPipeline()

    if not D3D9NtlWorldSectorAtomicPipeline or not D3D9NtlWorldWaterSectorAtomicPipeline:
        NTL_RETURN(False)

    pInstanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()

    g_pNodeWorld = RxPipelineFindNodeByName(D3D9NtlWorldSectorAtomicPipeline, pInstanceNode.name, None, None)
    g_pNodeWorldWater = RxPipelineFindNodeByName(D3D9NtlWorldWaterSectorAtomicPipeline, pInstanceNode.name, None, None)

    NTL_RETURN(True)

#
# NtlWorldGlobalDataConstructor :
def NtlWorldGlobalDataConstructor(unused, __RWUNUSED__, __RWUNUSED__) -> None:
    NTL_FUNCTION("NtlWorldGlobalDataConstructor")

    dNTL_WORLD_GLOBAL(WorldSectorCBRender) = RpNtlWorldSectorRender
    dNTL_WORLD_GLOBAL(pSectorFreelist) = RwFreeListCreate(len(sNtlWorldSector), 4, 16, rwMEMHINTDUR_GLOBAL)
    #RwFreeListCreateAndPreallocateSpace(sizeof(sNtlWorldSector), dGET_WORLD_PARAM()->WorldSectorNum * dGET_WORLD_PARAM()->WorldSectorNum, 4, 1, NULL, rwMEMHINTDUR_GLOBAL);

    rpNtlWorldSectorPipeLineCreate()

    NTL_RETURN(unused)

#
# NtlWorldGlobalDataDestructor :
def NtlWorldGlobalDataDestructor(unused, __RWUNUSED__, __RWUNUSED__) -> None:
    NTL_FUNCTION("NtlWorldGlobalDataDestructor")

    RwFreeListDestroy(dNTL_WORLD_GLOBAL(pSectorFreelist))

    rpNtlWorldSectorPipeLineDelete()

    NTL_RETURN(unused)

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
        dNTL_WORLD_LOCAL(pWorldSector, pNtlSector) = None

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
        dNTL_WORLD_SECTOR_LOCAL(pWorldSector, pParentFrame) = None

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


# #ifdef dNTL_WORLD_TOOL_MODE

def RpNtlWorldSectorGeometryCreate(pNtlWorldSector) -> "RwBool":
    NTL_FUNCTION("RpNtlWorldSectorGeometryCreate")

    # 인도어
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            NTL_ASSERTE(dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) == None)

            dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) = sNtlWorldSector(RwFreeListAlloc(dNTL_WORLD_GLOBAL(pSectorFreelist), rwMEMHINTDUR_GLOBAL))
            pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)

            pNtlSector.pNtlWorldSector = pNtlWorldSector
            pNtlSector.pNtlWorldSector.MaterialContructor()

            GetNtlWorldSectorInfo().NtlWorldSectorGeometryCreate(pNtlWorldSector)
        break
        case AW_RWWORLD:
            pNtlWorldSector.MaterialContructor()
        break

    pNtlWorldSector.m_bLoaded = True

    NTL_RETURN(True)

# #endif

def RpNtlWorldSectorGeometryDelete(pNtlWorldSector) -> "RwBool":
    NTL_FUNCTION("RpNtlWorldSectorGeometryDelete")

    GetNtlWorldSectorInfo().NtlWorldSectorGeometryDelete(pNtlWorldSector)

    NTL_RETURN(True)

def RpNtlWorldSectorGeometryDeleteWithoutSwapFileSaving(pNtlWorldSector) -> "RwBool":
    NTL_FUNCTION("RpNtlWorldSectorGeometryDelete")

    GetNtlWorldSectorInfo().NtlWorldSectorGeometryDeleteWithoutSwapFileSaving(pNtlWorldSector)

    NTL_RETURN(True)

def RpNtlWorldSectorGeometryCreateFromFile(CurFieldTexInfo, pNtlWorldSector, pFile) -> "RwBool":
    NTL_FUNCTION("RpNtlWorldSectorGeometryCreateFromFile")

    # 인도어
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            NTL_ASSERTE(dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) == None)

            dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) = sNtlWorldSector(RwFreeListAlloc(dNTL_WORLD_GLOBAL(pSectorFreelist), rwMEMHINTDUR_GLOBAL))
            pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)

            pNtlSector.pNtlWorldSector = pNtlWorldSector
            pNtlSector.pNtlWorldSector.MaterialContructor()

            GetNtlWorldSectorInfo().NtlWorldSectorGeometryLoadFromFile(pNtlWorldSector, pFile, CurFieldTexInfo)
        break
        case AW_RWWORLD:
            pNtlWorldSector.MaterialContructor()

            GetNtlWorldSectorInfo().NtlWorldSectorGeometryLoadFromFileIndoor(pNtlWorldSector, pFile)
        break

    pNtlWorldSector.m_bLoaded = True

    NTL_RETURN(True)

#
# RwBool RpNtlWorldSectorGeometryCreateFromFile(sCUR_FIELD_TEX_INFO& CurFieldTexInfo, CNtlWorldSector *pNtlWorldSector, BYTE* pPosCurFileMem)
# {
# NTL_FUNCTION("RpNtlWorldSectorGeometryCreateFromFile");
#
# dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector) = static_cast<sNtlWorldSector*>(RwFreeListAlloc(dNTL_WORLD_GLOBAL(pSectorFreelist), rwMEMHINTDUR_GLOBAL));
# sNtlWorldSector *pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector);
#
# pNtlSector->pNtlWorldSector = pNtlWorldSector;
# pNtlSector->pNtlWorldSector->MaterialContructor();
#
# _RpNtlWorldSectorGeometryLoadFromFile(CurFieldTexInfo, pNtlWorldSector, pPosCurFileMem);
#
# NTL_RETURN(TRUE);
# }

#인도어
# RwBool RpNtlWorldSectorGeometryDeleteIntoFile(RpWorldSector *pRpWorldSector, FILE* pFile)
# {
# 	NTL_FUNCTION("RpNtlWorldSectorGeometryDeleteIntoFile");
#
# 	_RpNtlWorldSectorGeometrySaveIntoFile(pRpWorldSector, pFile);
#
# 	NTL_RETURN(TRUE);
# }

def RpNtlWorldSectorGeometryDeleteIntoFile(pNtlWorldSector, pFile) -> "RwBool":
    NTL_FUNCTION("RpNtlWorldSectorGeometryDeleteIntoFile")

    #인도어
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            GetNtlWorldSectorInfo().NtlWorldSectorGeometrySaveIntoFile(pNtlWorldSector, pFile)
        break
        case AW_RWWORLD:
            GetNtlWorldSectorInfo().NtlWorldSectorGeometrySaveIntoFileIndoor(pNtlWorldSector, pFile)
        break

    NTL_RETURN(True)

def RpNtlWorldSectorUpdateTexLyr(CurFieldTexInfo, pNtlWorldSector, IdxLyr, IdxMenu) -> "RwBool":
    return GetNtlWorldSectorInfo().NtlWorldSectorUpdateTexLyr(CurFieldTexInfo, pNtlWorldSector, IdxLyr, IdxMenu)

def RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, IdxLyr) -> "RwBool":
    return GetNtlWorldSectorInfo().NtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, IdxLyr)

#
# RpNtlWorldSectorRender :
def RpNtlWorldSectorRender(pRpWorldSector) -> "RpWorldSector":
    def NTL_SPROFILE(arg0):

        pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector)

    if pNtlSector and pNtlSector.pNtlWorldSector:
        pAtomic = pNtlSector.pNtlWorldSector.m_pAtomic

        if pAtomic:
            if pAtomic.renderFrame != RWSRCGLOBAL(renderFrame):
                if not _RpNtlWorldSectorCullCheck(pNtlSector.pNtlWorldSector):
                    RpNtlWorldSectorGeomSetRenderCB()
                    RpAtomicRender(pAtomic)
                pAtomic.renderFrame = RWSRCGLOBAL(renderFrame)

    def NTL_RPROFILE(pRpWorldSector):
        pass  # TODO(snake): port the rest of this

    # RpWorldSector *RpNtlWorldSectorWaterRender(RpWorldSector *pRpWorldSector)
    # {
    # 	NTL_SPROFILE("RpNtlWorldSectorWaterRender")
    #
    # 	sNtlWorldSector *pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector);
    #
    # 	if(pNtlSector && pNtlSector->pNtlWorldSector)
    # 	{
    # 		if(pNtlSector->pNtlWorldSector->m_pWater)
    # 		{
    # 			RpAtomic *pAtomic = pNtlSector->pNtlWorldSector->m_pWater->_pAtom;
    #
    # 			if(pAtomic)
    # 			{
    # 				RpNtlWorldSectorWaterGeomSetRenderCB();
    # 				RpAtomicRender(pAtomic);
    # 			}
    # 		}
    # 	}
    #
    # 	NTL_RPROFILE(pRpWorldSector)
    # }

    def RpNtlWorldSectorWaterRender(pNtlWorldSector) -> "CNtlWorldSector":
        def NTL_SPROFILE(arg0):
            if pNtlWorldSector and pNtlWorldSector.m_pWater:
                pAtomic = pNtlWorldSector.m_pWater._pAtom
                if pAtomic:
                    if pAtomic.renderFrame != RWSRCGLOBAL(renderFrame):
                        RpNtlWorldSectorWaterGeomSetRenderCB()
                        RpAtomicRender(pAtomic)

                        pAtomic.renderFrame = RWSRCGLOBAL(renderFrame)
        def NTL_RPROFILE(pNtlWorldSector):
            pass  # TODO(snake): port the rest of this

    def _RpNtlWorldD3D9RenderCallback01(repEntry, object, type, flags) -> None:
        pResEntryHeader: "RxD3D9ResEntryHeader" = None
        pInstancedData: "RxD3D9InstanceData" = None
        numMeshes: "RwInt32" = None

        # get d3d devices
        pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

        # Set the Default Pixel shader
        RwD3D9SetPixelShader(None)

        # Set clipping
        _rwD3D9EnableClippingIfNeeded(object, type)

        # Get header
        pResEntryHeader = (repEntry + 1)

        # Vertex Declaration
        RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

        # Get the instanced data
        pInstancedData = (pResEntryHeader + 1)

        # Get the number of meshes
        numMeshes = pResEntryHeader.numMeshes
        if numMeshes:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                pMaterial: "RpMaterial" = None
                pMatcolor: "RwRGBA" = None

                pMaterial = pInstancedData.material
                pMatcolor = &(pMaterial.color)

                # Vertex shader
                RwD3D9SetVertexShader(pInstancedData.vertexShader)

                pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
                pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

                # 			if(_RpNtlWorldSectorCullCheck(pNtlWorldSector))
                # 			{
                # 				continue;
                # 			}

                # CodeInDeviceState : Setting
                BeginLightState(False)
                RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, dGET_WORLD_PARAM().ClrDayAndNight)

                if _RpNtlWorldSectorIsFullFogged(pNtlWorldSector):
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SUBTRACT)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                    RwD3D9SetTexture(None, 0)

                    if pNtlWorldSector.m_IsTileTransparency:
                        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
                    else:
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

                    _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

                    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
                    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
                elif NtlTerrainShaderEnabled() and NtlTerrainShaderDraw(pNtlWorldSector, pInstancedData, pResEntryHeader, pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow and CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW)):
                    pass  # TODO(snake): port the rest of this
                    # SM3 terrain (graphic option TERRAIN_SHADER): every layer, shadow and fog in one pass.
                else:
                    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
                    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
                    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

                    vecDetailLayer: "vector<RwInt32>" = None
                    for i in range(0, dNTL_SPLAT_LAYER_NUM):
                        if pNtlWorldSector.m_pTextureAlpha[i] and pNtlWorldSector.m_pTextureSplat[i]:
                            vecDetailLayer.push_back(i)

                    iRenderStage: "RwInt32" = None
                    bBaseLayer = True
                    iDetailLayer = 0
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        iRenderStage = 0

                        if bBaseLayer:
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                            #						RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_DISABLE);

                            RwD3D9SetTexture(pNtlWorldSector.m_pTextureBase, iRenderStage)
                            RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMatBase[0])

                            iRenderStage += 1

                            for i in range(0, 2):
                                if iDetailLayer < vecDetailLayer.size():
                                    iDetailLayerIdx = vecDetailLayer.at(iDetailLayer)

                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_TEMP)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                                    #								RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_DISABLE);

                                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureSplat[iDetailLayerIdx], iRenderStage)
                                    RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMat[iDetailLayerIdx][1])

                                    iRenderStage += 1

                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_BLENDTEXTUREALPHA)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEMP)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG2, D3DTA_CURRENT)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_BLENDTEXTUREALPHA)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEMP)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                                    #								RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_DISABLE);

                                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureAlpha[iDetailLayerIdx], iRenderStage)
                                    RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMat[iDetailLayerIdx][0])

                                    iRenderStage += 1
                                    iDetailLayer += 1

                            bBaseLayer = False
                        else:
                            if iDetailLayer < vecDetailLayer.size():
                                iDetailLayerIdx = vecDetailLayer.at(iDetailLayer)

                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

                                RwD3D9SetTexture(pNtlWorldSector.m_pTextureSplat[iDetailLayerIdx], iRenderStage)
                                RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMat[iDetailLayerIdx][1])

                                iRenderStage += 1

                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_CURRENT)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

                                RwD3D9SetTexture(pNtlWorldSector.m_pTextureAlpha[iDetailLayerIdx], iRenderStage)
                                RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMat[iDetailLayerIdx][0])

                                iRenderStage += 1
                                iDetailLayer += 1

                        if pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:
                            ##ifdef dNTL_WORLD_TOOL_MODE
                            if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                                pass  # TODO(snake): port the rest of this
                                ##endif
                            if True:  # scoped block (python does not have those, so here is an if)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACEPOSITION)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_MODULATE)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG2, D3DTA_CURRENT)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_CURRENT)

                                RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_pNtlWorldShadow.m_matTex)
                                RwD3D9SetTexture(pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow, iRenderStage)

                                iRenderStage += 1

                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG2, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                        RwD3D9SetTexture(None, iRenderStage)

                        iRenderStage += 1

                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SUBTRACT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG2, D3DTA_TFACTOR)
                        if pNtlWorldSector.m_IsTileTransparency:
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                        else:
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_CURRENT)

                        RwD3D9SetTexture(None, iRenderStage)

                        iRenderStage += 1

                        _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

                        # CodeInTextrueStageState : Restore
                        mIdentity: "D3DXMATRIXA16" = None
                        D3DXMatrixIdentity(mIdentity)

                        RwD3D9SetTexture(None, 0)
                        RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
                        RwD3D9SetTextureStageState(0, D3DTSS_RESULTARG, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
                        RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

                        for i in range(1, iRenderStage):
                            RwD3D9SetTexture(None, i)
                            RwD3D9SetTransform(D3DTS_TEXTURE0 + i, mIdentity)
                            RwD3D9SetTextureStageState(i, D3DTSS_RESULTARG, D3DTA_CURRENT)
                            RwD3D9SetTextureStageState(i, D3DTSS_TEXCOORDINDEX, i)
                            RwD3D9SetTextureStageState(i, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                            RwD3D9SetTextureStageState(i, D3DTSS_COLOROP, D3DTOP_DISABLE)
                            RwD3D9SetTextureStageState(i, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                            RwD3D9SetTextureStageState(i, D3DTSS_COLORARG2, D3DTA_CURRENT)
                            RwD3D9SetTextureStageState(i, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
                            RwD3D9SetTextureStageState(i, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                            RwD3D9SetTextureStageState(i, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                    if not (iDetailLayer < vecDetailLayer.size()): break  # end of do-while

                    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
                    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
                    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

                # #ifdef dNTL_WORLD_TOOL_MODE
                _RpNtlWorldSectorWireSolid(pInstancedData, pResEntryHeader)
                # #endif

                RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF)
                EndLightState()

                #
                # toon test
                # {
                # RwD3D9SetRenderState(D3DRS_LIGHTING, FALSE);
                # RwRenderStateSet(rwRENDERSTATECULLMODE,	(void *)rwCULLMODECULLFRONT);
                #
                # RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_CURRENT);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT);
                #
                # RwMatrix matWireWorld;
                # RwV3d Pos;
                # Pos.x = 1.0001f;
                # Pos.y = 1.0001f;
                # Pos.z = 1.0001f;
                #
                # RwMatrixScale(&matWireWorld, &Pos, rwCOMBINEREPLACE);
                # RwD3D9SetTransformWorld(&matWireWorld);
                #
                # sRpNtlWorldSectorSplat*	pNtlWorldSectorSplat	= RpNtlWorldGetSectorSplat(pInstancedData->material);
                # CNtlWorldSector*		pNtlWorldSector			= pNtlWorldSectorSplat->pNtlWorldSector;
                # RwD3D9SetStreamSource(0, (IDirect3DVertexBuffer9*)pResEntryHeader->vertexStream->vertexBuffer, 0, pResEntryHeader->vertexStream->stride);
                # RwD3D9SetIndices((IDirect3DIndexBuffer9*)pResEntryHeader->indexBuffer);
                # RwD3D9DrawIndexedPrimitive((D3DPRIMITIVETYPE)pResEntryHeader->primType, pInstancedData->baseIndex, 0, pInstancedData->numVertices, pInstancedData->startIndex, pInstancedData->numPrimitives);
                #
                # RwD3D9SetTransformWorld(NULL);
                #
                # RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT);
                #
                # RwRenderStateSet(rwRENDERSTATECULLMODE,	(void *)rwCULLMODECULLBACK);
                # RwD3D9SetRenderState(D3DRS_LIGHTING, TRUE);
                # }

            if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
            # Move onto the next pInstancedData

def _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader) -> None:
    iPrimitiveNum = 0
    pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
    pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector
    if dGET_WORLD_PARAM().LODEnable:
        RwD3D9SetStreamSource(0, pResEntryHeader.vertexStream.vertexBuffer, pResEntryHeader.vertexStream.offset, pResEntryHeader.vertexStream.stride)

        if pNtlWorldSector.GetBodyIndexBuff(dGET_SECTOR_LOD()):
            iPrimitiveNum = pNtlWorldSector.GetBodyPrimitiveNum(dGET_SECTOR_LOD())
            RwD3D9SetIndices(pNtlWorldSector.GetBodyIndexBuff(dGET_SECTOR_LOD()))
            RwD3D9DrawIndexedPrimitive(D3DPT_TRIANGLELIST, 0, 0, dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 0, iPrimitiveNum)

            dGET_WORLD_PARAM().WorldPolyCnt += iPrimitiveNum

        for i in range(0, 5):
            if pNtlWorldSector.GetLinkIndexBuff(dGET_SECTOR_LOD(), i):
                iPrimitiveNum = pNtlWorldSector.GetLinkPrimitiveNum(dGET_SECTOR_LOD(), i)
                RwD3D9SetIndices(pNtlWorldSector.GetLinkIndexBuff(dGET_SECTOR_LOD(), i))
                RwD3D9DrawIndexedPrimitive(D3DPT_TRIANGLELIST, 0, 0, dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 0, iPrimitiveNum)

                dGET_WORLD_PARAM().WorldPolyCnt += iPrimitiveNum
    else:
        RwD3D9SetStreamSource(0, pResEntryHeader.vertexStream.vertexBuffer, 0, pResEntryHeader.vertexStream.stride)
        RwD3D9SetIndices(pResEntryHeader.indexBuffer)
        RwD3D9DrawIndexedPrimitive(pResEntryHeader.primType, pInstancedData.baseIndex, 0, pInstancedData.numVertices, pInstancedData.startIndex, pInstancedData.numPrimitives)

        dGET_WORLD_PARAM().WorldPolyCnt += pInstancedData.numPrimitives

def _RpNtlWorldSectorWireSolid(pInstancedData, pResEntryHeader) -> None:
    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_WIRE_SOLID):
        BeginTerrainWireFrameState()
            matWireWorld: "RwMatrix" = None
            Pos: "RwV3d" = None
            Pos.x = 0.0
            Pos.y = 0.3
            Pos.z = 0.0

            RwMatrixTranslate(matWireWorld, Pos, rwCOMBINEREPLACE)

            RwD3D9SetTransformWorld(matWireWorld)

            RwD3D9SetStreamSource(0, pResEntryHeader.vertexStream.vertexBuffer, 0, pResEntryHeader.vertexStream.stride)
            RwD3D9SetIndices(pResEntryHeader.indexBuffer)
            RwD3D9DrawIndexedPrimitive( pResEntryHeader.primType, pInstancedData.baseIndex, 0, pInstancedData.numVertices, pInstancedData.startIndex, pInstancedData.numPrimitives)

            RwD3D9SetTransformWorld(None)
        EndTerrainWireFrameState()

# #ifdef dNTL_WORLD_COMBINE
def _RpNtlWorldD3D9RenderCallback02(repEntry, object, type, flags) -> None:
    def NTL_SPROFILE(_RpNtlWorldD3D9RenderCallback):

        pResEntryHeader: "RxD3D9ResEntryHeader" = None
    pInstancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    # get d3d devices
    pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    pResEntryHeader = (repEntry + 1)

    # Vertex Declaration
    RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

    # Get the instanced data
    pInstancedData = (pResEntryHeader + 1)

    # Get the number of meshes
    numMeshes = pResEntryHeader.numMeshes
    if numMeshes:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pMaterial: "RpMaterial" = None
            pMatcolor: "RwRGBA" = None

            pMaterial = pInstancedData.material
            pMatcolor = &(pMaterial.color)

            # Vertex shader
            RwD3D9SetVertexShader(pInstancedData.vertexShader)

            pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
            pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

            if _RpNtlWorldSectorCullCheck(pNtlWorldSector):
                continue

            bRenderTex = not _RpNtlWorldSectorIsFullFogged(pNtlWorldSector)
            if bRenderTex and pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:

                ##ifdef dNTL_WORLD_TOOL_MODE
                if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                    pass  # TODO(snake): port the rest of this
                    ##endif
                if True:  # scoped block (python does not have those, so here is an if)
                    BeginTerrrainShadowState()

                    RwD3D9SetTransform(D3DTS_TEXTURE2, pNtlWorldSector.m_pNtlWorldShadow.m_matTex)
                    RwD3D9SetTexture(pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow, 2)

            BegTerrainLayerCommonState()
                BegTerrainBaseLayerState(pNtlWorldSector.m_IsTileTransparency)
                    pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
                    pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

                    RwD3D9SetTexture(None, 0)

                    if bRenderTex:
                        RwD3D9SetTexture(pNtlWorldSector.m_pTextureCombine, 1)
                    else:
                        RwD3D9SetTexture(None, 1)

                    RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMatBase[0])
                    RwD3D9SetTransform(D3DTS_TEXTURE1, pNtlWorldSector.m_TextureMatCombine)

                    _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)
                EndTerrainBaseLayerState(pNtlWorldSector.m_IsTileTransparency)
                # #ifdef dNTL_WORLD_TOOL_MODE
                _RpNtlWorldSectorWireSolid(pInstancedData, pResEntryHeader)
                # #endif
            EndTerrainLayerCommonState()

            if bRenderTex and pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:
                ##ifdef dNTL_WORLD_TOOL_MODE
                if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                    pass  # TODO(snake): port the rest of this
                    ##endif
                if True:  # scoped block (python does not have those, so here is an if)
                    EndTerrrainShadowState()
        if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
        # Move onto the next pInstancedData

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    void: "static" = None
def CombineRenderCallback(repEntry, object, type, flags):
    pResEntryHeader: "RxD3D9ResEntryHeader" = None
    pInstancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    # get d3d devices
    pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    pResEntryHeader = (repEntry + 1)

    # Vertex Declaration
    RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

    # Get the instanced data
    pInstancedData = (pResEntryHeader + 1)

    # Get the number of meshes
    numMeshes = pResEntryHeader.numMeshes
    if numMeshes:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pMaterial: "RpMaterial" = None
            pMatcolor: "RwRGBA" = None

            pMaterial = pInstancedData.material
            pMatcolor = &(pMaterial.color)

            # Vertex shader
            RwD3D9SetVertexShader(pInstancedData.vertexShader)

            pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
            pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

            RwD3D9SetRenderState(D3DRS_LIGHTING, False)

            if pNtlWorldSector.m_IsTileTransparency:
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)

            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

            if pNtlWorldSector.m_IsTileTransparency:
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            else:
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)


            RwD3D9SetTexture(pNtlWorldSector.m_pTextureBase, 0)

            RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMatBase[1])

            _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_SELECTARG1)

            if pNtlWorldSector.m_IsTileTransparency:
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            else:
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

            for i in range(0, dNTL_SPLAT_LAYER_NUM):
                if pNtlWorldSector.m_pTextureSplat[i] and pNtlWorldSector.m_pTextureAlpha[i]:
                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureAlpha[i], 0)
                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureSplat[i], 1)
                    RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMat[i][0])
                    RwD3D9SetTransform(D3DTS_TEXTURE1, pNtlWorldSector.m_TextureMat[i][1])

                    _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)



            RwD3D9SetRenderState(D3DRS_LIGHTING, True)
            RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF)

            RwD3D9SetTexture(None, 0)
            RwD3D9SetTexture(None, 1)

            mIdentity: "D3DXMATRIXA16" = None
            D3DXMatrixIdentity(mIdentity)
            RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
            RwD3D9SetTransform(D3DTS_TEXTURE1, mIdentity)

            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
        if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
        # Move onto the next pInstancedData


def NtlTerrainCombineTextureGenerator(iSectorIdx) -> "RwTexture":
    pOldCamera = RwCameraGetCurrentCamera()
    if pOldCamera:
        RwCameraEndUpdate(pOldCamera)

    pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]
    vSectorMid: "RwV3d" = None
    vSectorMid.x = pSector.DatumPoint.x
    vSectorMid.y = pSector.DatumPoint.y
    vSectorMid.z = pSector.DatumPoint.z

    pCamera = RwCameraCreate()
    pFrame = RwFrameCreate()

    pRaster = RwRasterCreate(512, 512, 0, rwRASTERFORMAT8888 | rwRASTERTYPECAMERATEXTURE)
    pRasterZ = RwRasterCreate(512, 512, 0, rwRASTERTYPEZBUFFER)
    pTexture = RwTextureCreate(None)

    RwCameraSetFrame(pCamera, pFrame)
    RwCameraSetRaster(pCamera, pRaster)
    RwCameraSetZRaster(pCamera, pRasterZ)
    RwTextureSetRaster(pTexture, pRaster)

    RwCameraSetProjection(pCamera, rwPARALLEL)
    RwCameraSetNearClipPlane(pCamera, 0.001)
    RwCameraSetFarClipPlane(pCamera, 2048.0)

    RwV2d vw; vw.x = vw.y = RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2)
    RwCameraSetViewWindow(pCamera, vw)

    pMatrix = RwFrameGetMatrix(pFrame)

    CNtlMath.MathRwV3dAssign(RwMatrixGetAt(pMatrix), 0.0, -1.0, 0.0)
    CNtlMath.MathRwV3dAssign(RwMatrixGetRight(pMatrix), 1.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(RwMatrixGetUp(pMatrix), 0.0, 0.0, 1.0)

    *RwMatrixGetPos(pMatrix) = vSectorMid
    RwV3dIncrementScaled(RwMatrixGetPos(pMatrix), RwMatrixGetAt(pMatrix), -0.5 * RwCameraGetFarClipPlane(pCamera))

    RwMatrixUpdate(pMatrix)
    RwFrameUpdateObjects(pFrame)

    rgba = [ 0, 0, 0, 0 ]
    if RwCameraClear(pCamera, rgba, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(pCamera):
            RxD3D9AllInOneSetLightingCallBack(g_pNodeWorld, None)
            RxD3D9AllInOneSetRenderCallBack(g_pNodeWorld, CombineRenderCallback)
            RpAtomicRender(pSector.m_pAtomic)

            RwCameraEndUpdate(RwCameraGetCurrentCamera())

    pNewRaster = RwRasterCreate( RwRasterGetWidth(pRaster), RwRasterGetHeight(pRaster), RwRasterGetDepth(pRaster), rwRASTERTYPETEXTURE | rwRASTERFORMAT8888 )
    pNewTexture = RwTextureCreate(pNewRaster)
    RwTextureSetFilterMode(pNewTexture, RwTextureGetFilterMode(pTexture))
    RwTextureSetAddressingU(pNewTexture, RwTextureGetAddressingU(pTexture))
    RwTextureSetAddressingV(pNewTexture, RwTextureGetAddressingV(pTexture))

    CNtlPLResourceManager.GetInstance().CopyRaster(pTexture, pNewTexture)

    RwCameraSetFrame(pCamera, None)
    RwCameraSetRaster(pCamera, None)
    RwCameraSetZRaster(pCamera, None)
    RwTextureSetRaster(pTexture, None)

    RwRasterDestroy(pRasterZ)
    RwRasterDestroy(pRaster)
    RwFrameDestroy(pFrame)
    RwCameraDestroy(pCamera)
    RwTextureDestroy(pTexture)

    if pOldCamera:
        RwCameraBeginUpdate(pOldCamera)

    return pNewTexture

# #endif

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

def _RpNtlWorldSectorIsFullFogged(pNtlWorldSector) -> "RwBool":
    # #ifdef dNTL_WORLD_TOOL_MODE
    if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_FOG_ACTIVATION):
        return pNtlWorldSector.m_bFullFogged = False
    # #endif
    pmatCamera = RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))
    plane: "RwPlane" = None
    uiTemp = 0

    RwD3D9GetRenderState(D3DRS_FOGEND, (void*)&uiTemp)

    plane.normal = pmatCamera.at
    plane.distance = RwV3dDotProduct(&(pmatCamera.at * CNtlMath.DWtoF(uiTemp) + pmatCamera.pos), pmatCamera.at)

    if RpNtlFarPlaneFrustumTestSphere(CNtlPLGlobal.m_RwCamera, pNtlWorldSector.m_pAtomic.worldBoundingSphere, plane):
        return pNtlWorldSector.m_bFullFogged = False
    return pNtlWorldSector.m_bFullFogged = True

    # 	CNtlPLVisualManager* pSceneManager = static_cast<CNtlPLVisualManager*>(GetSceneManager());
    #
    # 	RwV3d SamplePt;
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    #
    # 	RwV3d	CurPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera)));
    # 	RwReal	CurDis = RwV3dLength(&(CurPos - SamplePt));
    #
    # 	RwUInt32 i = 0;
    # 	RwD3D9GetRenderState(D3DRS_FOGEND, (void*)&i);
    # 	RwReal FloatDist = CNtlMath::DWtoF(i);
    #
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x - dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z - dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    # 	CurDis = RwV3dLength(&(CurPos - SamplePt));
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x + dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z - dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    # 	CurDis = RwV3dLength(&(CurPos - SamplePt));
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x + dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z + dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    # 	CurDis = RwV3dLength(&(CurPos - SamplePt));
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	SamplePt.x = pNtlWorldSector->DatumPoint.x - dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.z = pNtlWorldSector->DatumPoint.z + dGET_WORLD_PARAM()->WorldSectorSize / 2.0f;
    # 	SamplePt.y = pSceneManager->GetWorld()->GetWorldSectorHeight(SamplePt);
    # 	CurDis = RwV3dLength(&(CurPos - SamplePt));
    # 	if(CurDis < FloatDist)
    # 	{
    # 		return pNtlWorldSector->m_bFullFogged = FALSE;
    # 	}
    #
    # 	return pNtlWorldSector->m_bFullFogged = TRUE;

def _RpNtlWorldSectorCullCheck(pNtlWorldSector) -> "RwBool":
    # not render
    if CNtlPLGlobal.m_UseTerrainPVSMode and not pNtlWorldSector.m_pNtlWorldSectorPVS.GetVisibility():
        return pNtlWorldSector.m_bCullCheck = True

    if pNtlWorldSector.m_IsCulled:
        return pNtlWorldSector.m_bCullCheck = True

    # #ifdef dNTL_WORLD_TOOL_MODE
    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_MINI_INDOOR_CULL):
        # #endif
        if CNtlPLWorldState.GetActiveMiniIndoor() and CNtlPLWorldState.GetActiveMiniIndoor().GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE:
            return pNtlWorldSector.m_bCullCheck = True
        # #ifdef dNTL_WORLD_TOOL_MODE
    # #endif

    if RwCameraFrustumTestSphere(RWSRCGLOBAL(curCamera), RpAtomicGetWorldBoundingSphere(pNtlWorldSector.m_pAtomic)) == rwSPHEREOUTSIDE:
        return pNtlWorldSector.m_bCullCheck = True

    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD and pNtlWorldSector.OccluderQuery(COccluderProxy.EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_TERRAIN, pNtlWorldSector.m_pAtomic.worldBoundingSphere, 0):
        return pNtlWorldSector.m_bCullCheck = True

    return pNtlWorldSector.m_bCullCheck = False

def _RpNtlWorldSectorBLayerRender(pInstancedData, pResEntryHeader, bRenderTex) -> None:
    pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
    pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

    RwD3D9SetTexture(None, 0)

    if bRenderTex:
        RwD3D9SetTexture(pNtlWorldSector.m_pTextureBase, 1)
    else:
        RwD3D9SetTexture(None, 1)

    RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMatBase[0])
    RwD3D9SetTransform(D3DTS_TEXTURE1, pNtlWorldSector.m_TextureMatBase[1])

    _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

def _RpNtlWorldSectorDLayerRender(pInstancedData, pResEntryHeader) -> None:
    pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
    pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        if pNtlWorldSector.m_pTextureSplat[i] and pNtlWorldSector.m_pTextureAlpha[i]:
            RwD3D9SetTexture(pNtlWorldSector.m_pTextureAlpha[i], 0)
            RwD3D9SetTexture(pNtlWorldSector.m_pTextureSplat[i], 1)
            RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMat[i][0])
            RwD3D9SetTransform(D3DTS_TEXTURE1, pNtlWorldSector.m_TextureMat[i][1])

            _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

def _rpNtlWorldWaterD3D9RenderCallback(repEntry, object, type, flags) -> None:
    def NTL_SPROFILE(_rpNtlWorldWaterD3D9RenderCallback):

        pResEntryHeader: "RxD3D9ResEntryHeader" = None
    pInstancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    # get d3d devices
    pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    pResEntryHeader = (repEntry + 1)

    # Vertex Declaration
    RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

    #* Get the instanced data */
    pInstancedData = (pResEntryHeader + 1)

    # Get the number of meshes
    numMeshes = pResEntryHeader.numMeshes
    if numMeshes:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pMaterial = pInstancedData.material
            pMatcolor = &(pMaterial.color)

            RwD3D9SetVertexShader(pInstancedData.vertexShader)

            pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
            pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector
            pSceneManager = CNtlPLVisualManager(GetSceneManager())

            # 			if(_RpNtlWorldSectorCullCheck(pNtlWorldSector))
            # 			{
            # 				pInstancedData++;
            # 				continue;
            # 			}
            pSceneManager.GetWorld().RenderWater(pNtlWorldSector, pInstancedData, pResEntryHeader)
        if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def _RpNtlWorldD3D9RenderCallback(repEntry, object, type, flags) -> None:
        def NTL_SPROFILE(_RpNtlWorldD3D9RenderCallback):

            pResEntryHeader: "RxD3D9ResEntryHeader" = None
        pInstancedData: "RxD3D9InstanceData" = None
        numMeshes: "RwInt32" = None

        # get d3d devices
        pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

        # Set the Default Pixel shader
        RwD3D9SetPixelShader(None)

        # Set clipping
        _rwD3D9EnableClippingIfNeeded(object, type)

        # Get header
        pResEntryHeader = (repEntry + 1)

        # Vertex Declaration
        RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

        # Get the instanced data
        pInstancedData = (pResEntryHeader + 1)

        # Get the number of meshes
        numMeshes = pResEntryHeader.numMeshes
        if numMeshes:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                pMaterial: "RpMaterial" = None
                pMatcolor: "RwRGBA" = None

                pMaterial = pInstancedData.material
                pMatcolor = &(pMaterial.color)

                # Vertex shader
                RwD3D9SetVertexShader(pInstancedData.vertexShader)

                pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
                pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

                # 			if(_RpNtlWorldSectorCullCheck(pNtlWorldSector))
                # 			{
                # 				continue;
                # 			}

                bRenderTex = not _RpNtlWorldSectorIsFullFogged(pNtlWorldSector)
                if bRenderTex and pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:

                    ##ifdef dNTL_WORLD_TOOL_MODE
                    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                        pass  # TODO(snake): port the rest of this
                        ##endif
                    if True:  # scoped block (python does not have those, so here is an if)
                        BeginTerrrainShadowState()

                        RwD3D9SetTransform(D3DTS_TEXTURE2, pNtlWorldSector.m_pNtlWorldShadow.m_matTex)
                        RwD3D9SetTexture(pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow, 2)

                BegTerrainLayerCommonState()
                    BegTerrainBaseLayerState(pNtlWorldSector.m_IsTileTransparency)
                        _RpNtlWorldSectorBLayerRender(pInstancedData, pResEntryHeader, bRenderTex)
                    EndTerrainBaseLayerState(pNtlWorldSector.m_IsTileTransparency)

                    if bRenderTex:
                        BegTerrainDetailLayerState(pNtlWorldSector.m_IsTileTransparency)
                            _RpNtlWorldSectorDLayerRender(pInstancedData, pResEntryHeader)
                        EndTerrainDetailLayerState(pNtlWorldSector.m_IsTileTransparency)

                    # #ifdef dNTL_WORLD_TOOL_MODE
                    _RpNtlWorldSectorWireSolid(pInstancedData, pResEntryHeader)
                    # #endif
                EndTerrainLayerCommonState()

                if bRenderTex and pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:
                    ##ifdef dNTL_WORLD_TOOL_MODE
                    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                        pass  # TODO(snake): port the rest of this
                        ##endif
                    if True:  # scoped block (python does not have those, so here is an if)
                        EndTerrrainShadowState()
            if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
            # Move onto the next pInstancedData

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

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

    RxPipelineDestroy(D3D9NtlWorldWaterSectorAtomicPipeline)
    D3D9NtlWorldWaterSectorAtomicPipeline = None

def RpNtlWorldSectorGeomSetRenderCB() -> "RwBool":
    # set Lighting callback - just turn it off for now to prevent hw lighting being set up
    RxD3D9AllInOneSetLightingCallBack(g_pNodeWorld, None)

    rxD3D9AllInOneRenderCallBack = None
    bCombine = False

    # #ifdef dNTL_WORLD_COMBINE
    if CNtlPLOptionManager.GetInstance().GetTerrainTextrueCombine():
        rxD3D9AllInOneRenderCallBack = _RpNtlWorldD3D9RenderCallback02
    else:
        rxD3D9AllInOneRenderCallBack = None
    # #endif

    if not rxD3D9AllInOneRenderCallBack:
        pD3DCaps = RwD3D9GetCaps()

        if pD3DCaps.MaxSimultaneousTextures >= 8:
            rxD3D9AllInOneRenderCallBack = _RpNtlWorldD3D9RenderCallback01
        else:
            rxD3D9AllInOneRenderCallBack = _RpNtlWorldD3D9RenderCallback

    RxD3D9AllInOneSetRenderCallBack(g_pNodeWorld, rxD3D9AllInOneRenderCallBack)

    return True

def RpNtlWorldSectorWaterGeomSetRenderCB() -> "RwBool":
    # set Lighting callback - just turn it off for now to prevent hw lighting being set up
    RxD3D9AllInOneSetLightingCallBack(g_pNodeWorldWater, None)

    # node rendercallback
    RxD3D9AllInOneSetRenderCallBack(g_pNodeWorldWater, _rpNtlWorldWaterD3D9RenderCallback)

    return True

def rpNtlWorldSectorPipeLineCreate() -> "RwBool":
    NTL_FUNCTION("rpNtlWorldSectorPipeLineCreate")

    pInstanceNode: "RxNodeDefinition" = None


    # create a new atomic pipeline
    D3D9NtlWorldSectorAtomicPipeline = _rpNtlWorldSectorAtomicPipeline()
    D3D9NtlWorldWaterSectorAtomicPipeline = _rpNtlWorldSectorAtomicPipeline()

    if not D3D9NtlWorldSectorAtomicPipeline or not D3D9NtlWorldWaterSectorAtomicPipeline:
        NTL_RETURN(False)

    pInstanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()

    g_pNodeWorld = RxPipelineFindNodeByName(D3D9NtlWorldSectorAtomicPipeline, pInstanceNode.name, None, None)
    g_pNodeWorldWater = RxPipelineFindNodeByName(D3D9NtlWorldWaterSectorAtomicPipeline, pInstanceNode.name, None, None)

    NTL_RETURN(True)

#
# NtlWorldGlobalDataConstructor :
def NtlWorldGlobalDataConstructor(unused, __RWUNUSED__, __RWUNUSED__) -> None:
    NTL_FUNCTION("NtlWorldGlobalDataConstructor")

    dNTL_WORLD_GLOBAL(WorldSectorCBRender) = RpNtlWorldSectorRender
    dNTL_WORLD_GLOBAL(pSectorFreelist) = RwFreeListCreate(len(sNtlWorldSector), 4, 16, rwMEMHINTDUR_GLOBAL)
    #RwFreeListCreateAndPreallocateSpace(sizeof(sNtlWorldSector), dGET_WORLD_PARAM()->WorldSectorNum * dGET_WORLD_PARAM()->WorldSectorNum, 4, 1, NULL, rwMEMHINTDUR_GLOBAL);

    rpNtlWorldSectorPipeLineCreate()

    NTL_RETURN(unused)

#
# NtlWorldGlobalDataDestructor :
def NtlWorldGlobalDataDestructor(unused, __RWUNUSED__, __RWUNUSED__) -> None:
    NTL_FUNCTION("NtlWorldGlobalDataDestructor")

    RwFreeListDestroy(dNTL_WORLD_GLOBAL(pSectorFreelist))

    rpNtlWorldSectorPipeLineDelete()

    NTL_RETURN(unused)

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
        dNTL_WORLD_LOCAL(pWorldSector, pNtlSector) = None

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
        dNTL_WORLD_SECTOR_LOCAL(pWorldSector, pParentFrame) = None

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


# #ifdef dNTL_WORLD_TOOL_MODE

def RpNtlWorldSectorGeometryCreate(pNtlWorldSector) -> "RwBool":
    NTL_FUNCTION("RpNtlWorldSectorGeometryCreate")

    # 인도어
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            NTL_ASSERTE(dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) == None)

            dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) = sNtlWorldSector(RwFreeListAlloc(dNTL_WORLD_GLOBAL(pSectorFreelist), rwMEMHINTDUR_GLOBAL))
            pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)

            pNtlSector.pNtlWorldSector = pNtlWorldSector
            pNtlSector.pNtlWorldSector.MaterialContructor()

            _RpNtlWorldSectorGeometryCreate(pNtlWorldSector)
        break
        case AW_RWWORLD:
            pNtlWorldSector.MaterialContructor()
        break

    pNtlWorldSector.m_bLoaded = True

    NTL_RETURN(True)

# #endif

def RpNtlWorldSectorGeometryDelete(pNtlWorldSector) -> "RwBool":
    NTL_FUNCTION("RpNtlWorldSectorGeometryDelete")

    _RpNtlWorldSectorGeometryDelete(pNtlWorldSector)

    NTL_RETURN(True)

def RpNtlWorldSectorGeometryCreateFromFile(CurFieldTexInfo, pNtlWorldSector, pFile) -> "RwBool":
    NTL_FUNCTION("RpNtlWorldSectorGeometryCreateFromFile")

    # 인도어
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            NTL_ASSERTE(dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) == None)

            dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector) = sNtlWorldSector(RwFreeListAlloc(dNTL_WORLD_GLOBAL(pSectorFreelist), rwMEMHINTDUR_GLOBAL))
            pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector.m_pWorldSector, pNtlSector)

            pNtlSector.pNtlWorldSector = pNtlWorldSector
            pNtlSector.pNtlWorldSector.MaterialContructor()

            _RpNtlWorldSectorGeometryLoadFromFile(CurFieldTexInfo, pNtlWorldSector, pFile)
        break
        case AW_RWWORLD:
            pNtlWorldSector.MaterialContructor()

            _RpNtlWorldSectorGeometryLoadFromFileIndoor(pNtlWorldSector, pFile)
        break

    pNtlWorldSector.m_bLoaded = True

    NTL_RETURN(True)

#
# RwBool RpNtlWorldSectorGeometryCreateFromFile(sCUR_FIELD_TEX_INFO& CurFieldTexInfo, CNtlWorldSector *pNtlWorldSector, BYTE* pPosCurFileMem)
# {
# NTL_FUNCTION("RpNtlWorldSectorGeometryCreateFromFile");
#
# dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector) = static_cast<sNtlWorldSector*>(RwFreeListAlloc(dNTL_WORLD_GLOBAL(pSectorFreelist), rwMEMHINTDUR_GLOBAL));
# sNtlWorldSector *pNtlSector = dNTL_WORLD_LOCAL(pNtlWorldSector->m_pWorldSector, pNtlSector);
#
# pNtlSector->pNtlWorldSector = pNtlWorldSector;
# pNtlSector->pNtlWorldSector->MaterialContructor();
#
# _RpNtlWorldSectorGeometryLoadFromFile(CurFieldTexInfo, pNtlWorldSector, pPosCurFileMem);
#
# NTL_RETURN(TRUE);
# }

#인도어
# RwBool RpNtlWorldSectorGeometryDeleteIntoFile(RpWorldSector *pRpWorldSector, FILE* pFile)
# {
# 	NTL_FUNCTION("RpNtlWorldSectorGeometryDeleteIntoFile");
#
# 	_RpNtlWorldSectorGeometrySaveIntoFile(pRpWorldSector, pFile);
#
# 	NTL_RETURN(TRUE);
# }

def RpNtlWorldSectorGeometryDeleteIntoFile(pNtlWorldSector, pFile) -> "RwBool":
    NTL_FUNCTION("RpNtlWorldSectorGeometryDeleteIntoFile")

    #인도어
    match GetSceneManager().GetActiveWorldType():
        case AW_HEGITHFIELD:
            _RpNtlWorldSectorGeometrySaveIntoFile(pNtlWorldSector.m_pWorldSector, pFile)
        break
        case AW_RWWORLD:
            _RpNtlWorldSectorGeometrySaveIntoFileIndoor(pNtlWorldSector, pFile)
        break



    NTL_RETURN(True)

def RpNtlWorldSectorUpdateTexLyr(CurFieldTexInfo, pNtlWorldSector, IdxLyr, IdxMenu) -> "RwBool":
    return _RpNtlWorldSectorUpdateTexLyr(CurFieldTexInfo, pNtlWorldSector, IdxLyr, IdxMenu)

def RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, IdxLyr) -> "RwBool":
    return _RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, pNtlWorldSector, IdxLyr)

#
# RpNtlWorldSectorRender :
def RpNtlWorldSectorRender(pRpWorldSector) -> "RpWorldSector":
    def NTL_SPROFILE(arg0):

        pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector)

    if pNtlSector and pNtlSector.pNtlWorldSector:
        pAtomic = pNtlSector.pNtlWorldSector.m_pAtomic

        if pAtomic:
            if pAtomic.renderFrame != RWSRCGLOBAL(renderFrame):
                if not _RpNtlWorldSectorCullCheck(pNtlSector.pNtlWorldSector):
                    RpNtlWorldSectorGeomSetRenderCB()
                    RpAtomicRender(pAtomic)
                pAtomic.renderFrame = RWSRCGLOBAL(renderFrame)

    def NTL_RPROFILE(pRpWorldSector):
        pass  # TODO(snake): port the rest of this

    # RpWorldSector *RpNtlWorldSectorWaterRender(RpWorldSector *pRpWorldSector)
    # {
    # 	NTL_SPROFILE("RpNtlWorldSectorWaterRender")
    #
    # 	sNtlWorldSector *pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector);
    #
    # 	if(pNtlSector && pNtlSector->pNtlWorldSector)
    # 	{
    # 		if(pNtlSector->pNtlWorldSector->m_pWater)
    # 		{
    # 			RpAtomic *pAtomic = pNtlSector->pNtlWorldSector->m_pWater->_pAtom;
    #
    # 			if(pAtomic)
    # 			{
    # 				RpNtlWorldSectorWaterGeomSetRenderCB();
    # 				RpAtomicRender(pAtomic);
    # 			}
    # 		}
    # 	}
    #
    # 	NTL_RPROFILE(pRpWorldSector)
    # }

    def RpNtlWorldSectorWaterRender(pNtlWorldSector) -> "CNtlWorldSector":
        def NTL_SPROFILE(arg0):
            if pNtlWorldSector and pNtlWorldSector.m_pWater:
                pAtomic = pNtlWorldSector.m_pWater._pAtom
                if pAtomic:
                    if pAtomic.renderFrame != RWSRCGLOBAL(renderFrame):
                        RpNtlWorldSectorWaterGeomSetRenderCB()
                        RpAtomicRender(pAtomic)

                        pAtomic.renderFrame = RWSRCGLOBAL(renderFrame)
        def NTL_RPROFILE(pNtlWorldSector):
            pass  # TODO(snake): port the rest of this

    def _RpNtlWorldD3D9RenderCallback01(repEntry, object, type, flags) -> None:
        pResEntryHeader: "RxD3D9ResEntryHeader" = None
        pInstancedData: "RxD3D9InstanceData" = None
        numMeshes: "RwInt32" = None

        # get d3d devices
        pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

        # Set the Default Pixel shader
        RwD3D9SetPixelShader(None)

        # Set clipping
        _rwD3D9EnableClippingIfNeeded(object, type)

        # Get header
        pResEntryHeader = (repEntry + 1)

        # Vertex Declaration
        RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

        # Get the instanced data
        pInstancedData = (pResEntryHeader + 1)

        # Get the number of meshes
        numMeshes = pResEntryHeader.numMeshes
        if numMeshes:
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                pMaterial: "RpMaterial" = None
                pMatcolor: "RwRGBA" = None

                pMaterial = pInstancedData.material
                pMatcolor = &(pMaterial.color)

                # Vertex shader
                RwD3D9SetVertexShader(pInstancedData.vertexShader)

                pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
                pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

                # 			if(_RpNtlWorldSectorCullCheck(pNtlWorldSector))
                # 			{
                # 				continue;
                # 			}

                # CodeInDeviceState : Setting
                BeginLightState(False)
                RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, dGET_WORLD_PARAM().ClrDayAndNight)

                if _RpNtlWorldSectorIsFullFogged(pNtlWorldSector):
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SUBTRACT)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                    RwD3D9SetTexture(None, 0)

                    if pNtlWorldSector.m_IsTileTransparency:
                        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
                    else:
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

                    _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

                    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
                    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
                else:
                    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
                    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
                    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

                    vecDetailLayer: "vector<RwInt32>" = None
                    for i in range(0, dNTL_SPLAT_LAYER_NUM):
                        if pNtlWorldSector.m_pTextureAlpha[i] and pNtlWorldSector.m_pTextureSplat[i]:
                            vecDetailLayer.push_back(i)

                    iRenderStage: "RwInt32" = None
                    bBaseLayer = True
                    iDetailLayer = 0
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        iRenderStage = 0

                        if bBaseLayer:
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                            #						RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_DISABLE);

                            RwD3D9SetTexture(pNtlWorldSector.m_pTextureBase, iRenderStage)
                            RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMatBase[0])

                            iRenderStage += 1

                            for i in range(0, 2):
                                if iDetailLayer < vecDetailLayer.size():
                                    iDetailLayerIdx = vecDetailLayer.at(iDetailLayer)

                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_TEMP)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                                    #								RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_DISABLE);

                                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureSplat[iDetailLayerIdx], iRenderStage)
                                    RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMat[iDetailLayerIdx][1])

                                    iRenderStage += 1

                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_BLENDTEXTUREALPHA)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEMP)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG2, D3DTA_CURRENT)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_BLENDTEXTUREALPHA)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEMP)
                                    RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                                    #								RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_DISABLE);

                                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureAlpha[iDetailLayerIdx], iRenderStage)
                                    RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMat[iDetailLayerIdx][0])

                                    iRenderStage += 1
                                    iDetailLayer += 1

                            bBaseLayer = False
                        else:
                            if iDetailLayer < vecDetailLayer.size():
                                iDetailLayerIdx = vecDetailLayer.at(iDetailLayer)

                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

                                RwD3D9SetTexture(pNtlWorldSector.m_pTextureSplat[iDetailLayerIdx], iRenderStage)
                                RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMat[iDetailLayerIdx][1])

                                iRenderStage += 1

                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, 0)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_CURRENT)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

                                RwD3D9SetTexture(pNtlWorldSector.m_pTextureAlpha[iDetailLayerIdx], iRenderStage)
                                RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_TextureMat[iDetailLayerIdx][0])

                                iRenderStage += 1
                                iDetailLayer += 1

                        if pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:
                            ##ifdef dNTL_WORLD_TOOL_MODE
                            if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                                pass  # TODO(snake): port the rest of this
                                ##endif
                            if True:  # scoped block (python does not have those, so here is an if)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACEPOSITION)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_MODULATE)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG2, D3DTA_CURRENT)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                                RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_CURRENT)

                                RwD3D9SetTransform(D3DTS_TEXTURE0 + iRenderStage, pNtlWorldSector.m_pNtlWorldShadow.m_matTex)
                                RwD3D9SetTexture(pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow, iRenderStage)

                                iRenderStage += 1

                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG2, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                        RwD3D9SetTexture(None, iRenderStage)

                        iRenderStage += 1

                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_RESULTARG, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLOROP, D3DTOP_SUBTRACT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG1, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(iRenderStage, D3DTSS_COLORARG2, D3DTA_TFACTOR)
                        if pNtlWorldSector.m_IsTileTransparency:
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                        else:
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                            RwD3D9SetTextureStageState(iRenderStage, D3DTSS_ALPHAARG1, D3DTA_CURRENT)

                        RwD3D9SetTexture(None, iRenderStage)

                        iRenderStage += 1

                        _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

                        # CodeInTextrueStageState : Restore
                        mIdentity: "D3DXMATRIXA16" = None
                        D3DXMatrixIdentity(mIdentity)

                        RwD3D9SetTexture(None, 0)
                        RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
                        RwD3D9SetTextureStageState(0, D3DTSS_RESULTARG, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
                        RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

                        for i in range(1, iRenderStage):
                            RwD3D9SetTexture(None, i)
                            RwD3D9SetTransform(D3DTS_TEXTURE0 + i, mIdentity)
                            RwD3D9SetTextureStageState(i, D3DTSS_RESULTARG, D3DTA_CURRENT)
                            RwD3D9SetTextureStageState(i, D3DTSS_TEXCOORDINDEX, i)
                            RwD3D9SetTextureStageState(i, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                            RwD3D9SetTextureStageState(i, D3DTSS_COLOROP, D3DTOP_DISABLE)
                            RwD3D9SetTextureStageState(i, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                            RwD3D9SetTextureStageState(i, D3DTSS_COLORARG2, D3DTA_CURRENT)
                            RwD3D9SetTextureStageState(i, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
                            RwD3D9SetTextureStageState(i, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                            RwD3D9SetTextureStageState(i, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                    if not (iDetailLayer < vecDetailLayer.size()): break  # end of do-while

                    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
                    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
                    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

                # #ifdef dNTL_WORLD_TOOL_MODE
                _RpNtlWorldSectorWireSolid(pInstancedData, pResEntryHeader)
                # #endif

                RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF)
                EndLightState()

                #
                # toon test
                # {
                # RwD3D9SetRenderState(D3DRS_LIGHTING, FALSE);
                # RwRenderStateSet(rwRENDERSTATECULLMODE,	(void *)rwCULLMODECULLFRONT);
                #
                # RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_CURRENT);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT);
                #
                # RwMatrix matWireWorld;
                # RwV3d Pos;
                # Pos.x = 1.0001f;
                # Pos.y = 1.0001f;
                # Pos.z = 1.0001f;
                #
                # RwMatrixScale(&matWireWorld, &Pos, rwCOMBINEREPLACE);
                # RwD3D9SetTransformWorld(&matWireWorld);
                #
                # sRpNtlWorldSectorSplat*	pNtlWorldSectorSplat	= RpNtlWorldGetSectorSplat(pInstancedData->material);
                # CNtlWorldSector*		pNtlWorldSector			= pNtlWorldSectorSplat->pNtlWorldSector;
                # RwD3D9SetStreamSource(0, (IDirect3DVertexBuffer9*)pResEntryHeader->vertexStream->vertexBuffer, 0, pResEntryHeader->vertexStream->stride);
                # RwD3D9SetIndices((IDirect3DIndexBuffer9*)pResEntryHeader->indexBuffer);
                # RwD3D9DrawIndexedPrimitive((D3DPRIMITIVETYPE)pResEntryHeader->primType, pInstancedData->baseIndex, 0, pInstancedData->numVertices, pInstancedData->startIndex, pInstancedData->numPrimitives);
                #
                # RwD3D9SetTransformWorld(NULL);
                #
                # RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE);
                # RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE);
                # RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT);
                #
                # RwRenderStateSet(rwRENDERSTATECULLMODE,	(void *)rwCULLMODECULLBACK);
                # RwD3D9SetRenderState(D3DRS_LIGHTING, TRUE);
                # }

            if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
            # Move onto the next pInstancedData

def _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader) -> None:
    iPrimitiveNum = 0
    pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
    pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector
    if dGET_WORLD_PARAM().LODEnable:
        RwD3D9SetStreamSource(0, pResEntryHeader.vertexStream.vertexBuffer, pResEntryHeader.vertexStream.offset, pResEntryHeader.vertexStream.stride)

        if pNtlWorldSector.GetBodyIndexBuff(dGET_SECTOR_LOD()):
            iPrimitiveNum = pNtlWorldSector.GetBodyPrimitiveNum(dGET_SECTOR_LOD())
            RwD3D9SetIndices(pNtlWorldSector.GetBodyIndexBuff(dGET_SECTOR_LOD()))
            RwD3D9DrawIndexedPrimitive(D3DPT_TRIANGLELIST, 0, 0, dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 0, iPrimitiveNum)

            dGET_WORLD_PARAM().WorldPolyCnt += iPrimitiveNum

        for i in range(0, 5):
            if pNtlWorldSector.GetLinkIndexBuff(dGET_SECTOR_LOD(), i):
                iPrimitiveNum = pNtlWorldSector.GetLinkPrimitiveNum(dGET_SECTOR_LOD(), i)
                RwD3D9SetIndices(pNtlWorldSector.GetLinkIndexBuff(dGET_SECTOR_LOD(), i))
                RwD3D9DrawIndexedPrimitive(D3DPT_TRIANGLELIST, 0, 0, dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum, 0, iPrimitiveNum)

                dGET_WORLD_PARAM().WorldPolyCnt += iPrimitiveNum
    else:
        RwD3D9SetStreamSource(0, pResEntryHeader.vertexStream.vertexBuffer, 0, pResEntryHeader.vertexStream.stride)
        RwD3D9SetIndices(pResEntryHeader.indexBuffer)
        RwD3D9DrawIndexedPrimitive(pResEntryHeader.primType, pInstancedData.baseIndex, 0, pInstancedData.numVertices, pInstancedData.startIndex, pInstancedData.numPrimitives)

        dGET_WORLD_PARAM().WorldPolyCnt += pInstancedData.numPrimitives

def _RpNtlWorldSectorWireSolid(pInstancedData, pResEntryHeader) -> None:
    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_WIRE_SOLID):
        BeginTerrainWireFrameState()
            matWireWorld: "RwMatrix" = None
            Pos: "RwV3d" = None
            Pos.x = 0.0
            Pos.y = 0.3
            Pos.z = 0.0

            RwMatrixTranslate(matWireWorld, Pos, rwCOMBINEREPLACE)

            RwD3D9SetTransformWorld(matWireWorld)

            RwD3D9SetStreamSource(0, pResEntryHeader.vertexStream.vertexBuffer, 0, pResEntryHeader.vertexStream.stride)
            RwD3D9SetIndices(pResEntryHeader.indexBuffer)
            RwD3D9DrawIndexedPrimitive( pResEntryHeader.primType, pInstancedData.baseIndex, 0, pInstancedData.numVertices, pInstancedData.startIndex, pInstancedData.numPrimitives)

            RwD3D9SetTransformWorld(None)
        EndTerrainWireFrameState()

# #ifdef dNTL_WORLD_COMBINE
def _RpNtlWorldD3D9RenderCallback02(repEntry, object, type, flags) -> None:
    def NTL_SPROFILE(_RpNtlWorldD3D9RenderCallback):

        pResEntryHeader: "RxD3D9ResEntryHeader" = None
    pInstancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    # get d3d devices
    pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    pResEntryHeader = (repEntry + 1)

    # Vertex Declaration
    RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

    # Get the instanced data
    pInstancedData = (pResEntryHeader + 1)

    # Get the number of meshes
    numMeshes = pResEntryHeader.numMeshes
    if numMeshes:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pMaterial: "RpMaterial" = None
            pMatcolor: "RwRGBA" = None

            pMaterial = pInstancedData.material
            pMatcolor = &(pMaterial.color)

            # Vertex shader
            RwD3D9SetVertexShader(pInstancedData.vertexShader)

            pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
            pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

            if _RpNtlWorldSectorCullCheck(pNtlWorldSector):
                continue

            bRenderTex = not _RpNtlWorldSectorIsFullFogged(pNtlWorldSector)
            if bRenderTex and pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:

                ##ifdef dNTL_WORLD_TOOL_MODE
                if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                    pass  # TODO(snake): port the rest of this
                    ##endif
                if True:  # scoped block (python does not have those, so here is an if)
                    BeginTerrrainShadowState()

                    RwD3D9SetTransform(D3DTS_TEXTURE2, pNtlWorldSector.m_pNtlWorldShadow.m_matTex)
                    RwD3D9SetTexture(pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow, 2)

            BegTerrainLayerCommonState()
                BegTerrainBaseLayerState(pNtlWorldSector.m_IsTileTransparency)
                    pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
                    pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

                    RwD3D9SetTexture(None, 0)

                    if bRenderTex:
                        RwD3D9SetTexture(pNtlWorldSector.m_pTextureCombine, 1)
                    else:
                        RwD3D9SetTexture(None, 1)

                    RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMatBase[0])
                    RwD3D9SetTransform(D3DTS_TEXTURE1, pNtlWorldSector.m_TextureMatCombine)

                    _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)
                EndTerrainBaseLayerState(pNtlWorldSector.m_IsTileTransparency)
                # #ifdef dNTL_WORLD_TOOL_MODE
                _RpNtlWorldSectorWireSolid(pInstancedData, pResEntryHeader)
                # #endif
            EndTerrainLayerCommonState()

            if bRenderTex and pNtlWorldSector.m_pNtlWorldShadow.m_pTexShadow:
                ##ifdef dNTL_WORLD_TOOL_MODE
                if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PROJECTION_SHADOW):
                    pass  # TODO(snake): port the rest of this
                    ##endif
                if True:  # scoped block (python does not have those, so here is an if)
                    EndTerrrainShadowState()
        if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
        # Move onto the next pInstancedData

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    void: "static" = None
def CombineRenderCallback(repEntry, object, type, flags):
    pResEntryHeader: "RxD3D9ResEntryHeader" = None
    pInstancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    # get d3d devices
    pD3DDev = LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice())

    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Get header
    pResEntryHeader = (repEntry + 1)

    # Vertex Declaration
    RwD3D9SetVertexDeclaration(pResEntryHeader.vertexDeclaration)

    # Get the instanced data
    pInstancedData = (pResEntryHeader + 1)

    # Get the number of meshes
    numMeshes = pResEntryHeader.numMeshes
    if numMeshes:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pMaterial: "RpMaterial" = None
            pMatcolor: "RwRGBA" = None

            pMaterial = pInstancedData.material
            pMatcolor = &(pMaterial.color)

            # Vertex shader
            RwD3D9SetVertexShader(pInstancedData.vertexShader)

            pNtlWorldSectorSplat = RpNtlWorldGetSectorSplat(pInstancedData.material)
            pNtlWorldSector = pNtlWorldSectorSplat.pNtlWorldSector

            RwD3D9SetRenderState(D3DRS_LIGHTING, False)

            if pNtlWorldSector.m_IsTileTransparency:
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)

            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

            if pNtlWorldSector.m_IsTileTransparency:
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            else:
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)


            RwD3D9SetTexture(pNtlWorldSector.m_pTextureBase, 0)

            RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMatBase[1])

            _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_SELECTARG1)

            if pNtlWorldSector.m_IsTileTransparency:
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            else:
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)

            for i in range(0, dNTL_SPLAT_LAYER_NUM):
                if pNtlWorldSector.m_pTextureSplat[i] and pNtlWorldSector.m_pTextureAlpha[i]:
                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureAlpha[i], 0)
                    RwD3D9SetTexture(pNtlWorldSector.m_pTextureSplat[i], 1)
                    RwD3D9SetTransform(D3DTS_TEXTURE0, pNtlWorldSector.m_TextureMat[i][0])
                    RwD3D9SetTransform(D3DTS_TEXTURE1, pNtlWorldSector.m_TextureMat[i][1])

                    _RpNtlWorldSectorDrawPrimitive(pInstancedData, pResEntryHeader)



            RwD3D9SetRenderState(D3DRS_LIGHTING, True)
            RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF)

            RwD3D9SetTexture(None, 0)
            RwD3D9SetTexture(None, 1)

            mIdentity: "D3DXMATRIXA16" = None
            D3DXMatrixIdentity(mIdentity)
            RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
            RwD3D9SetTransform(D3DTS_TEXTURE1, mIdentity)

            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
        if not (pInstancedData += 1, numMeshes -= 1): break  # end of do-while
        # Move onto the next pInstancedData


def NtlTerrainCombineTextureGenerator(iSectorIdx) -> "RwTexture":
    pOldCamera = RwCameraGetCurrentCamera()
    if pOldCamera:
        RwCameraEndUpdate(pOldCamera)

    pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]
    vSectorMid: "RwV3d" = None
    vSectorMid.x = pSector.DatumPoint.x
    vSectorMid.y = pSector.DatumPoint.y
    vSectorMid.z = pSector.DatumPoint.z

    pCamera = RwCameraCreate()
    pFrame = RwFrameCreate()

    pRaster = RwRasterCreate(512, 512, 0, rwRASTERFORMAT8888 | rwRASTERTYPECAMERATEXTURE)
    pRasterZ = RwRasterCreate(512, 512, 0, rwRASTERTYPEZBUFFER)
    pTexture = RwTextureCreate(None)

    RwCameraSetFrame(pCamera, pFrame)
    RwCameraSetRaster(pCamera, pRaster)
    RwCameraSetZRaster(pCamera, pRasterZ)
    RwTextureSetRaster(pTexture, pRaster)

    RwCameraSetProjection(pCamera, rwPARALLEL)
    RwCameraSetNearClipPlane(pCamera, 0.001)
    RwCameraSetFarClipPlane(pCamera, 2048.0)

    RwV2d vw; vw.x = vw.y = RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2)
    RwCameraSetViewWindow(pCamera, vw)

    pMatrix = RwFrameGetMatrix(pFrame)

    CNtlMath.MathRwV3dAssign(RwMatrixGetAt(pMatrix), 0.0, -1.0, 0.0)
    CNtlMath.MathRwV3dAssign(RwMatrixGetRight(pMatrix), 1.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(RwMatrixGetUp(pMatrix), 0.0, 0.0, 1.0)

    *RwMatrixGetPos(pMatrix) = vSectorMid
    RwV3dIncrementScaled(RwMatrixGetPos(pMatrix), RwMatrixGetAt(pMatrix), -0.5 * RwCameraGetFarClipPlane(pCamera))

    RwMatrixUpdate(pMatrix)
    RwFrameUpdateObjects(pFrame)

    rgba = [ 0, 0, 0, 0 ]
    if RwCameraClear(pCamera, rgba, rwCAMERACLEARZ | rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(pCamera):
            RxD3D9AllInOneSetLightingCallBack(g_pNodeWorld, None)
            RxD3D9AllInOneSetRenderCallBack(g_pNodeWorld, CombineRenderCallback)
            RpAtomicRender(pSector.m_pAtomic)

            RwCameraEndUpdate(RwCameraGetCurrentCamera())

    pNewRaster = RwRasterCreate( RwRasterGetWidth(pRaster), RwRasterGetHeight(pRaster), RwRasterGetDepth(pRaster), rwRASTERTYPETEXTURE | rwRASTERFORMAT8888 )
    pNewTexture = RwTextureCreate(pNewRaster)
    RwTextureSetFilterMode(pNewTexture, RwTextureGetFilterMode(pTexture))
    RwTextureSetAddressingU(pNewTexture, RwTextureGetAddressingU(pTexture))
    RwTextureSetAddressingV(pNewTexture, RwTextureGetAddressingV(pTexture))

    CNtlPLResourceManager.GetInstance().CopyRaster(pTexture, pNewTexture)

    RwCameraSetFrame(pCamera, None)
    RwCameraSetRaster(pCamera, None)
    RwCameraSetZRaster(pCamera, None)
    RwTextureSetRaster(pTexture, None)

    RwRasterDestroy(pRasterZ)
    RwRasterDestroy(pRaster)
    RwFrameDestroy(pFrame)
    RwCameraDestroy(pCamera)
    RwTextureDestroy(pTexture)

    if pOldCamera:
        RwCameraBeginUpdate(pOldCamera)

    return pNewTexture

# #endif

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
