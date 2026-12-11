# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLRenderCallback.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLRenderCallback.cpp` (624 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLRenderCallback import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPLAtomicSorter import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from ntlworldplugin import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)

from NtlPLWorldState import *  # noqa: F403 (it is fine)

from NtlPLRenderGeometry import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLPlant import *  # noqa: F403 (it is fine)


from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RwWorld import *  # noqa: F403 (it is fine)

#------------------------------------------------------------------------------------------------
# render callback

g_OldWorldSectorRenderCallback: "RpWorldSectorCallBackRender" = None

def NtlWorldSectorWaterRender(pRpWorldSector, pCameraPos) -> "RpWorldSector":
    def NTL_SPROFILE(arg0):

        pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector)

    if pNtlSector and pNtlSector.pNtlWorldSector:
        if pNtlSector.pNtlWorldSector.m_pWater:
            pAtomic = pNtlSector.pNtlWorldSector.m_pWater._pAtom

            if pAtomic:
                if RwCameraFrustumTestSphere(RWSRCGLOBAL(curCamera), RpAtomicGetWorldBoundingSphere(pAtomic)) != rwSPHEREOUTSIDE:
                    atomicBoundingSphere = RpAtomicGetWorldBoundingSphere( pAtomic )
                    GetAtomicSorterContainer().Push(PLSORT_WATER, pNtlSector.pNtlWorldSector, pCameraPos)

    def NTL_RPROFILE(pRpWorldSector):
        pass  # TODO(snake): port the rest of this

    def NtlWorldSectorPlantRender(pRpWorldSector) -> "RpWorldSector":
        def NTL_SPROFILE(arg0):

            pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector)

        if pNtlSector and pNtlSector.pNtlWorldSector and not pNtlSector.pNtlWorldSector.m_bCullCheck:
            if GetSceneManager().GetPlant() and GetSceneManager().GetPlant().IsVisible() and not pNtlSector.pNtlWorldSector.m_vecPlantSet.empty():
                GetSceneManager().GetPlant().RenderSector(pNtlSector.pNtlWorldSector)

        def NTL_RPROFILE(pRpWorldSector):
            pass  # TODO(snake): port the rest of this

    def NtlAtomicRender(pAtomic, pCameraPos) -> None:
        def NTL_SPROFILE(arg0):

            uiRenderFlags = RpNtlAtomicGetFlag(pAtomic)
        if uiRenderFlags & NTL_FINAL_SORT:
            # sorter占쏙옙 atomic占쏙옙 占쌩곤옙占싼댐옙.
            GetAtomicSorterContainer().Push(PLSORT_ATOMIC, pAtomic, pCameraPos)
        else:
            if uiRenderFlags & NTL_ALPHATEST:
                BeginNtlAotmicAlphaTestState()
            if uiRenderFlags & NTL_TWOSIDE:
                BeginNtlAtomicTwoSideState()

            pAtomic.renderCallBack(pAtomic)

            if uiRenderFlags & NTL_TWOSIDE:
                EndNtlAtomicTwoSideState()
            if uiRenderFlags & NTL_ALPHATEST:
                EndNtlAtomicAlphaTestState()

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    ##ifdef dNTL_WORLD_TOOL_MODE
    def NtlWorldSectorAtomicCallback(pWorldSector, data) -> "RpWorldSector":
        eActiveWorldType = GetSceneManager().GetActiveWorldType()
        match eActiveWorldType:
            case AW_HEGITHFIELD:
                pass  # TODO(snake): port the rest of this
                # 			sNtlWorldSector *pNtlSector = dNTL_WORLD_LOCAL(pWorldSector, pNtlSector);
                #
                # 			if(pNtlSector && pNtlSector->pNtlWorldSector)
                # 			{
                # 				if (pNtlSector->pNtlWorldSector->m_bCullCheck)
                # 				{
                # 					return pWorldSector;
                # 				}
                # 			}
            break
            case AW_RWWORLD:
                if not RpPVSWorldSectorVisible(pWorldSector) and CNtlPLGlobal.m_UseTerrainPVSMode:
                    return pWorldSector
            break

        RwLLLink *cur, *end
        tie: "RpTie" = None
        atomic: "RpAtomic" = None
        pPLEntity = None


        cameraframe = RwCameraGetFrame(RwCameraGetCurrentCamera())
        camPos = RwMatrixGetPos(RwFrameGetLTM(cameraframe))

        pSorterContainer = GetAtomicSorterContainer()

        # Coll objects first
        cur = rwLinkListGetFirstLLLink(pWorldSector.collAtomicsInWorldSector)
        end = rwLinkListGetTerminator(pWorldSector.collAtomicsInWorldSector)

        while cur != end:
            # Render the sucker
            tie = rwLLLinkGetData(cur, RpTie, lAtomicInWorldSector)
            atomic = tie.apAtom
            pPLEntity = CNtlPLEntity(RpNtlAtomicGetData(atomic))

            if rwObjectTestFlags(atomic, rpATOMICRENDER):
                # Don't render objects multiple times within one frame - there's no point
                if atomic.renderFrame != RWSRCGLOBAL(renderFrame):
                    if pPLEntity:
                        eNtlPLEntityType = pPLEntity.GetClassType()

                        # #ifdef dNTL_WORLD_CULLING_NEW // CullingTest占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 IsVisible占쏙옙 체크 占싹댐옙 占싶곤옙 占쏙옙占쏙옙.  (preprocessor? i barely know her)
                        if eNtlPLEntityType == PLENTITY_OBJECT or eNtlPLEntityType == PLENTITY_CHARACTER or eNtlPLEntityType == PLENTITY_ITEM:
                            if pPLEntity.CullingTest(RWSRCGLOBAL(curCamera), CNtlPLGlobal.m_uiRenderFrame):
                                cur = rwLLLinkGetNext(cur)
                                continue
                        else:
                            if not pPLEntity.IsVisible():
                                cur = rwLLLinkGetNext(cur)
                                continue

                            if RwCameraFrustumTestSphere(RWSRCGLOBAL(curCamera), RpAtomicGetWorldBoundingSphere(atomic)) == rwSPHEREOUTSIDE:
                                cur = rwLLLinkGetNext(cur)
                                continue
                        # #else
                        if not pPLEntity.IsVisible():
                            cur = rwLLLinkGetNext(cur)
                            continue
                        # #endif

                        # #ifdef dNTL_WORLD_TOOL_MODE
                        if CNtlPLGlobal.m_IsMinimapRendering and not (pPLEntity.GetMinimapLayer() & CNtlPLGlobal.m_uiMinimapLayer):
                            cur = rwLLLinkGetNext(cur)
                            continue
                        # #endif

                        if not CNtlPLGlobal.m_bCollObjVisible and (RpNtlAtomicGetFlag(atomic) & NTL_NOT_VISIBLE):
                            cur = rwLLLinkGetNext(cur)
                            continue

                        if eNtlPLEntityType == PLENTITY_OBJECT:
                            if eActiveWorldType == AW_RWWORLD and CNtlPLGlobal.m_UseTerrainPVSMode:

                                if not CNtlPLObject(pPLEntity).IsRpWorldSectorList(pWorldSector):
                                    cur = rwLLLinkGetNext(cur)
                                    continue

                            # #ifdef dNTL_WORLD_TOOL_MODE
                            if not CNtlPLGlobal.m_bObjectRender:
                                cur = rwLLLinkGetNext(cur)
                                continue

                            if CNtlPLGlobal.m_IsMinimapRendering:
                                bMiniMapPassObject = False
                                for i in range(0, CNtlPLGlobal.m_vecPathMinimapObject.size()):
                                    if not strcmp(CNtlPLGlobal.m_vecPathMinimapObject.at(i).c_str() , CNtlPLObject(pPLEntity).GetName()):
                                        bMiniMapPassObject = True
                                        break
                                if bMiniMapPassObject:
                                    cur = rwLLLinkGetNext(cur)
                                    continue
                            # #endif
                            # #ifdef dNTL_WORLD_TOOL_MODE
                            if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_MINI_INDOOR_CULL):
                                # #endif
                                if dGET_BRUSH_ENTITY() != CNtlPLObject(pPLEntity):

                                    if CNtlPLWorldState.GetActiveMiniIndoor():
                                        if CNtlPLWorldState.GetActiveMiniIndoor().GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE:
                                            if CNtlPLObject(pPLEntity).GetObjectType() == EPL_OBJECT_TYPE_OUTDOOR_OBJECT:
                                                cur = rwLLLinkGetNext(cur)
                                                continue
                                    else:
                                        if CNtlPLObject(pPLEntity).GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE:
                                            cur = rwLLLinkGetNext(cur)
                                            continue
                                # #ifdef dNTL_WORLD_TOOL_MODE
                            # #endif

                        NtlAtomicRender(atomic, camPos)
                        # #ifdef _DEBUG
                        CNtlPLGlobal += 1.m_uiRenderAtomicCnt
                        # #endif

                        # Soft spots won't be deleted without this
                        _rwD3D9LightsEnable(True, rpATOMIC)
                    else:
                        # atomic render
                        if RwCameraFrustumTestSphere(RWSRCGLOBAL(curCamera), RpAtomicGetWorldBoundingSphere(atomic)) != rwSPHEREOUTSIDE:
                            NtlAtomicRender(atomic, camPos)

                            # Soft spots won't be deleted without this
                            _rwD3D9LightsEnable(True, rpATOMIC)

                    # We don't really want to do the frustrum test for
                    # the next sector too - it'll give the same answer
                    atomic.renderFrame = RWSRCGLOBAL(renderFrame)

            # Next
            cur = rwLLLinkGetNext(cur)

        return pWorldSector
# #else
# RpWorldSector* NtlWorldSectorAtomicCallback(RpWorldSector *pWorldSector, void *data)
# {
# 	if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
# 	{
# 		if (!RpPVSWorldSectorVisible(pWorldSector) && CNtlPLGlobal::m_UseTerrainPVSMode)
# 		{
# 			return pWorldSector;
# 		}
# 	}
#
# 	RwLLLink           *cur, *end;
# 	RpTie              *tie;
# 	RpAtomic           *atomic;
#
# 	RwFrame *cameraframe = RwCameraGetFrame(RwCameraGetCurrentCamera());
# 	RwV3d *camPos = RwMatrixGetPos(RwFrameGetLTM(cameraframe));
#
# 	CNtlPLEntity *pPLEntity;
# 	CNtlPLAtomicSorterContainter *pSorterContainer = GetAtomicSorterContainer();
#
# 	/* Coll objects first */
# 	cur = rwLinkListGetFirstLLLink(&pWorldSector->collAtomicsInWorldSector);
# 	end = rwLinkListGetTerminator(&pWorldSector->collAtomicsInWorldSector);
#
# 	while (cur != end)
# 	{
# 		/* Render the sucker */
# 		tie = rwLLLinkGetData(cur, RpTie, lAtomicInWorldSector);
# 		atomic = tie->apAtom;
#
# 		if (rwObjectTestFlags(atomic, rpATOMICRENDER))
# 		{
# 			/* Don't render objects multiple times within one frame - there's no point */
# 			if (atomic->renderFrame != RWSRCGLOBAL(renderFrame))
# 			{
# 				//const RwSphere     *atomicBoundingSphere;
#
# 				/* Frustum test it */
# 				//atomicBoundingSphere = RpAtomicGetWorldBoundingSphere(atomic);
#
# 				//RWS_PRE(atomicBoundingSphere);
#
# 				//if (RwCameraFrustumTestSphere((RwCamera *) RWSRCGLOBAL(curCamera),	atomicBoundingSphere) != rwSPHEREOUTSIDE)
# 				{
# 					pPLEntity = reinterpret_cast<CNtlPLEntity*>(RpNtlAtomicGetData(atomic));
# 					if(pPLEntity)
# 					{
# 						if (pPLEntity->IsVisible() && (RwCameraFrustumTestSphere((RwCamera*)RWSRCGLOBAL(curCamera), RpAtomicGetWorldBoundingSphere(atomic)) != rwSPHEREOUTSIDE))
# 						{
# 							if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD && pPLEntity->GetClassType() == PLENTITY_OBJECT && CNtlPLGlobal::m_UseTerrainPVSMode)
# 							{
# 								RwBBox bbox = pPLEntity->GetTriggerAABBInfo();
# 								if (bbox.inf != bbox.sup && !CNtlMath::BBoxBBoxCollision(&bbox, RpWorldSectorGetBBox(pWorldSector)))
# 								{
# 									//atomic->renderFrame	= RWSRCGLOBAL(renderFrame);
# 									cur					= rwLLLinkGetNext(cur);
# 									continue;
# 								}
# 							}
# 							if(CNtlPLGlobal::m_bCollObjVisible)
# 							{
# 								NtlAtomicRender(atomic, camPos);
# 							}
# 							else
# 							{
# #ifdef dNTL_WORLD_TOOL_MODE
# 								// World Tool에서 Object Visible을 Off 시킨 경우 Object는 렌더링 하지 않는다. (07.10.24 by agebreak)
# 								if(CNtlPLGlobal::m_bObjectRender || pPLEntity->GetClassType() != PLENTITY_OBJECT )
# 								{
# 									if( !(RpNtlAtomicGetFlag(atomic) & NTL_NOT_VISIBLE) )
# 									{
# 										NtlAtomicRender(atomic, camPos);
#
# 										// Soft spots won't be deleted without this
# 										_rwD3D9LightsEnable(TRUE, rpATOMIC);
# 									}
# 								}
# #else
# 								if( !(RpNtlAtomicGetFlag(atomic) & NTL_NOT_VISIBLE) )
# 								{
# 									NtlAtomicRender(atomic, camPos);
#
# 									// Soft spots won't be deleted without this
# 									_rwD3D9LightsEnable(TRUE, rpATOMIC);
# 								}
# #endif
#
# 							}
# 						}
# 					}
# 					else
# 					{
# 						// atomic render
# 						if (RwCameraFrustumTestSphere((RwCamera *) RWSRCGLOBAL(curCamera),	RpAtomicGetWorldBoundingSphere(atomic)) != rwSPHEREOUTSIDE)
# 						{
# 							NtlAtomicRender(atomic, camPos);
# 						}
# 					}
# 				}
#
# 				/* We don't really want to do the frustrum test for
# 				* the next sector too - it'll give the same answer
# 				*/
# 				atomic->renderFrame = RWSRCGLOBAL(renderFrame);
# 			}
# 		}
#
# 		/* Next */
# 		cur = rwLLLinkGetNext(cur);
# 	}
#
#
# 	if(GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
# 	{
# 		// height terrain sector water
# 		NtlWorldSectorPlantRender( pWorldSector );
# 		NtlWorldSectorWaterRender( pWorldSector, camPos);
# 	}
#
# 	return pWorldSector;
# }
# #endif

def NtlWorldSectorRenderCallback(pWorldSector, data) -> "RpWorldSector":
    def NTL_SPROFILE(arg0):

        # #ifdef dNTL_WORLD_TOOL_MODE
        if CNtlPLGlobal.m_IsMinimapRendering and not (CNtlPLGlobal.m_uiMinimapLayer & NTL_PLEFLAG_MINIMAP_LAYER_ONE):
            def NTL_RPROFILE(pWorldSector):
                pass  # TODO(snake): port the rest of this
        # #endif

        # world terrain rendering
        if CNtlPLGlobal.m_bWorldTerrainVisible:
            match GetSceneManager().GetActiveWorldType():
                case AW_RWWORLD:
                    def NTL_SPROFILE(arg0):

                        RpWorldSectorRender(pWorldSector)

                    # height terrain sector water / plant
                    (GetSceneManager().GetWorld().GetWorldFieldMgr()).AddRenderSector(pWorldSector)

                    def NTL_EPROFILE():
                        pass  # TODO(snake): port the rest of this
                    break
                case AW_HEGITHFIELD:
                    def NTL_SPROFILE(arg0):

                        # height field terrain sector
                        RpNtlWorldSectorRender(pWorldSector)

                    # height terrain sector water / plant
                    NtlWorldSectorPlantRender( pWorldSector )
                    NtlWorldSectorWaterRender( pWorldSector, RwMatrixGetPos(RwFrameGetLTM(RwCameraGetFrame(RwCameraGetCurrentCamera()))))

                    def NTL_EPROFILE():
                        pass  # TODO(snake): port the rest of this
                    break

    def NTL_RPROFILE(pWorldSector):
        pass  # TODO(snake): port the rest of this

    # #ifndef dNTL_WORLD_CULLING_NEW
    # RpWorldSector* NtlWorldSectorCullingCallback(RpWorldSector *pWorldSector, void *data)
    # {
    # 	NTL_SPROFILE("NtlWorldSectorCullingCallback")
    #
    # 	if(GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
    # 	{
    # 		CNtlWorldFieldManager4RWWorld* pMgr = (CNtlWorldFieldManager4RWWorld*)GetSceneManager()->GetWorld()->GetWorldFieldMgr();
    #
    # 		CNtlWorldFieldManager4RWWorld::WORLD_SECTOR_VEC::const_iterator it		= pMgr->GetRenderSector()->begin();
    # 		CNtlWorldFieldManager4RWWorld::WORLD_SECTOR_VEC::const_iterator itEnd	= pMgr->GetRenderSector()->end();
    #
    # 		while (it != itEnd)
    # 		{
    # 			CNtlWorldSector* pNtlWorldSector = *it;
    # 			std::vector<CNtlPLEntity*>::iterator itEntity		= pNtlWorldSector->m_vecNtlPLEntityOrnament.begin();
    # 			std::vector<CNtlPLEntity*>::iterator itEntityEnd	= pNtlWorldSector->m_vecNtlPLEntityOrnament.end();
    #
    # 			while (itEntity != itEntityEnd)
    # 			{
    # 				(*itEntity)->CullingTest((RwCamera*)data);
    # 				++itEntity;
    # 			}
    # 			++it;
    # 		}
    #
    # 		NTL_RPROFILE(NULL);
    # 	}
    # 	else if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
    # 	{
    # 		sNtlWorldSector* pNtlSector = dNTL_WORLD_LOCAL(pWorldSector, pNtlSector);
    # 		if(pNtlSector && pNtlSector->pNtlWorldSector)
    # 		{
    # 			std::vector<CNtlPLEntity*>::iterator itEntity		= pNtlSector->pNtlWorldSector->m_vecNtlPLEntityOrnament.begin();
    # 			std::vector<CNtlPLEntity*>::iterator itEntityEnd	= pNtlSector->pNtlWorldSector->m_vecNtlPLEntityOrnament.end();
    #
    # 			while (itEntity != itEntityEnd)
    # 			{
    # 				(*itEntity)->CullingTest((RwCamera*)data);
    # 				++itEntity;
    # 			}
    # 		}
    # 	}
    #
    # 	NTL_RPROFILE(pWorldSector)
    # }
    # #endif

    # 占싸듸옙占쏙옙
    def NtlWorldSectorRenderCallBack_PVSBBox(worldSector) -> "RpWorldSector":
        rgbaColor = [ 0, 0, 0, 25]
        bbox = RpWorldSectorGetBBox(worldSector)
        pViewPos = RwMatrixGetPos(RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

        if (CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PVS_LOCKING) and worldSector == CNtlPLGlobal.m_RpWorldSector) or (pViewPos.x <= bbox.sup.x and pViewPos.x >= bbox.inf.x and pViewPos.y <= bbox.sup.y and pViewPos.y >= bbox.inf.y and pViewPos.z <= bbox.sup.z and pViewPos.z >= bbox.inf.z):
            rgbaColor.red = 255
            rgbaColor.green = 255
            rgbaColor.blue = 255

        RenderGeometryBox(None, bbox, rgbaColor, rgbaColor, 0.0, False)

        return worldSector

def NtlWorldSectorRenderCallBack_PVSWire(worldSector) -> "RpWorldSector":
    if worldSector.numTriangles <= 0:
        return worldSector

    pVertices = NTL_NEW RwIm3DVertex[worldSector.numVertices]
    pIndices = NTL_NEW RwImVertexIndex[worldSector.numTriangles * 3]

    rgbaColor = [ 255, 0, 0, 255 ]

    for i in range(0, worldSector.numVertices):
        RwIm3DVertexSetPos(pVertices[i], worldSector.vertices[i].x, worldSector.vertices[i].y, worldSector.vertices[i].z)
        RwIm3DVertexSetRGBA(pVertices[i], rgbaColor.red, rgbaColor.green, rgbaColor.blue, rgbaColor.alpha)

    for i in range(0, worldSector.numTriangles):
        pIndices[i * 3 + 0] = worldSector.triangles[i].vertIndex[0]
        pIndices[i * 3 + 1] = worldSector.triangles[i].vertIndex[1]
        pIndices[i * 3 + 2] = worldSector.triangles[i].vertIndex[2]

    RwD3D9SetTexture(None, 0)
    RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_WIREFRAME)
    if RwIm3DTransform(pVertices, worldSector.numVertices, None, rwIM3D_ALLOPAQUE):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, pIndices, worldSector.numTriangles * 3)

        RwIm3DEnd()
    RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_SOLID)

    NTL_ARRAY_DELETE(pIndices)
    NTL_ARRAY_DELETE(pVertices)

    return worldSector

def NtlWorldSectorRenderCallBack_PVS(worldSector) -> "RpWorldSector":
    def NTL_SPROFILE(arg0):

        if (CNtlPLGlobal.m_RpWorldSector and RpPVSWorldSectorVisible(worldSector)) or not CNtlPLGlobal.m_UseTerrainPVSMode:
            pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()

            if not pMgr.RpSectorOccluderQuery(worldSector):
                _rpSectorDefaultRenderCallBack(worldSector)
    # #ifdef dNTL_WORLD_TOOL_MODE
    elif CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_BSP_WIREFRAME_NV):
        NtlWorldSectorRenderCallBack_PVSWire(worldSector)

    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_BSP_WIREFRAME):
        NtlWorldSectorRenderCallBack_PVSWire(worldSector)

    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_BSP_SECTOR):
        NtlWorldSectorRenderCallBack_PVSBBox(worldSector)
    # #endif

    NTL_RPROFILE(worldSector)
