# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLVisualManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLVisualManager.cpp` (1865 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)

from NtlWorldInterface import *  # noqa: F403 (it is fine)

# sound
from NtlSoundManager import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPlEntityFactory import *  # noqa: F403 (it is fine)
from NtlPLRenderGroup import *  # noqa: F403 (it is fine)
from NtlPLDistanceFilterGroup import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlSysEvent import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLRenderCallback import *  # noqa: F403 (it is fine)
from NtlPLAtomicSorter import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLCollision import *  # noqa: F403 (it is fine)
from ntleffectsystemfreelist import *  # noqa: F403 (it is fine)
from NtlDNController import *  # noqa: F403 (it is fine)
from NtlPicking import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RwWorld import *  # noqa: F403 (it is fine)
from NtlPLBloom import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)

from NtlPLDojoContainer import *  # noqa: F403 (it is fine)
from NtlPLOptionManager import *  # noqa: F403 (it is fine)
from NtlDepthAtmosphere import *  # noqa: F403 (it is fine)
from NtlDynamicShadows import *  # noqa: F403 (it is fine)

import vector  # surely this is on PyPI
using list

def __init__(self):
    m_bThreadLoad = False
    m_pRWWorldEntity = None
    m_pWorldEntity = None
    m_pSkyEntity = None
    m_pFogEntity = None
    m_pWaterEntity = None
    m_pPlantEntity = None
    m_pPickingObj = None
    m_pSortContainer = None

    m_pDojoContainer = None

    m_bDistFiter = True
    m_fDistFilterTime = 0.0
    m_pDistFiterGroup = None
    m_pSoundListener = None

    m_uiAutoDelAlarmFlags = 0

    m_ActiveWorldType = AW_HEGITHFIELD

def __del__(self):
    pass  # TODO(snake): port the rest of this
    #	Destroy();

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLVisualManager::Crate")

    if not CNtlPLGuiManager.GetInstance().Create(1024,768):
        NTL_RETURN(False)

    m_pSortContainer = NTL_NEW CNtlPLAtomicSorterContainter
    if not m_pSortContainer.Crete():
        NTL_RETURN(False)

    GetDnController().CreateInstance()
    #RegisterMsg (g_EventRenderTick, "g_EventRenderTickStr", "RwReal");
    #LinkMsg(g_EventRenderTick, 0);


    m_pDistFiterGroup = NTL_NEW CNtlPLDistanceFilterGroup
    if not m_pDistFiterGroup.Create():
        NTL_RETURN( False )

    m_fDistFilterDetectTime = CNtlPLGlobal.m_fDistFiterFrequency

    m_pPickingObj = NTL_NEW CNtlPicking
    if not m_pPickingObj.Create():
        NTL_RETURN( False )

    m_pDojoContainer = NTL_NEW CNtlPLDojoContainer
    if not m_pDojoContainer.Create():
        NTL_RETURN( False )


    NTL_RETURN(True)


def Destroy(self) -> None:
    if m_pPickingObj:
        m_pPickingObj.Delete()
        NTL_DELETE( m_pPickingObj )

    # destroy distance filter group
    if m_pDistFiterGroup:
        m_pDistFiterGroup.Destroy()
        NTL_DELETE(m_pDistFiterGroup)

    pGroup: "CNtlPLRenderGroup" = None
    it: "MapRenderGroup.iterator" = None

    list.iterator the
    list listEntities

    # update group
    for it in range(m_mapUpdateGroup.begin(), m_mapUpdateGroup.end()):
        pGroup = (*it).second
        pGroup.Gets(listEntities)
        for the in range(listEntities.begin(), listEntities.end()):
            DeleteEntity(*the)
        pGroup.Destroy()
        NTL_DELETE(pGroup)
        listEntities.clear()
    m_mapUpdateGroup.clear()

    # rendering group
    for it in range(m_mapRenderGroup.begin(), m_mapRenderGroup.end()):
        pGroup = (*it).second
        pGroup.Gets(listEntities)
        for the in range(listEntities.begin(), listEntities.end()):
            DeleteEntity(*the)
        pGroup.Destroy()
        NTL_DELETE(pGroup)
        listEntities.clear()
    m_mapRenderGroup.clear()

    # instance group
    for it in range(m_mapInstanceGroup.begin(), m_mapInstanceGroup.end()):
        pGroup = (*it).second
        pGroup.Gets(listEntities)
        for the in range(listEntities.begin(), listEntities.end()):
            DeleteEntity(*the)
        pGroup.Destroy()
        NTL_DELETE(pGroup)
        listEntities.clear()
    m_mapInstanceGroup.clear()

    # DNController destroy
    GetDnController().DeleteInstance()

    # gui destroy
    CNtlPLGuiManager.GetInstance().Destroy()

    # sort container destroy
    if m_pSortContainer:
        m_pSortContainer.Destroy()
        NTL_DELETE(m_pSortContainer)
        m_pSortContainer = None

    if m_pDojoContainer:
        m_pDojoContainer.Destroy()
        NTL_DELETE(m_pDojoContainer)
        m_pDojoContainer = None

def UpdateDistanceFilter(self, fElapsed) -> None:
    NTL_SPROFILE("CNtlPLVisualManager::UpdateDistanceFilter")

    if not m_bDistFiter:
        def NTL_RPROFILE_VOID():
            pass  # TODO(snake): port the rest of this

        if m_fDistFilterTime > m_fDistFilterDetectTime:
            it: "CNtlPLDistanceFilterGroup.MapSet.const_iterator" = None
            pSet = m_pDistFiterGroup.GetNextUpdateSet()
            if pSet:
                pPLObject: "CNtlPLObject" = None

                for it in range(pSet.begin(), pSet.end()):
                    pPLObject = CNtlPLObject( (*it).second )
                    pPLObject.UpdateFadeSystem()

            m_fDistFilterTime = 0.0

    m_fDistFilterTime += fElapsed

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this

    def UpdateSound(self, fElapsed) -> None:
        def NTL_SPROFILE(UpdateDistanceFilter):

            # If there is a sound listener object, play the sound centered on the camera when not centered around the object
            if m_pSoundListener and m_pSoundListener.IsSchedulingLoadingComplete():
                # by daneos: disabled at and up to fix issue with sound when moving away from spawn

                pvPos = RwMatrixGetPos(m_pSoundListener.GetMatrix())
                pvAt = RwMatrixGetAt(m_pSoundListener.GetMatrix())
                pvUp = RwMatrixGetUp(m_pSoundListener.GetMatrix())

                GetSoundManager().SetListenerPosition(pvPos.x, pvPos.y, pvPos.z, pvAt.x, pvAt.y, pvAt.z, pvUp.x, pvUp.y, pvUp.z)
        else:
            pCameraPos = &(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera).modelling.pos)
            pCameraAt = &(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera).modelling.at)
            pCameraUp = &(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera).modelling.up)

            GetSoundManager().SetListenerPosition( pCameraPos.x, pCameraPos.y, pCameraPos.z, pCameraAt.x, pCameraAt.y, pCameraAt.z, pCameraUp.x, pCameraUp.y, pCameraUp.z)

        GetSoundManager().Update(fElapsed)

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    def ProcReservedAdd(self) -> None:
        def NTL_SPROFILE(ProcReservedAdd):

            it: "MapReservedUpdate.iterator" = None
        for it in range(m_mapAddUpdate.begin(), m_mapAddUpdate.end()):
            AddReservedUpdate((*it).second)

        m_mapAddUpdate.clear()

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    def ProcReservedRemove(self) -> None:
        def NTL_SPROFILE(ProcReservedRemove):

            it: "MapReservedUpdate.iterator" = None
        for it in range(m_mapRemoveUpdate.begin(), m_mapRemoveUpdate.end()):
            RemoveReservedUpdate((*it).second)

        m_mapRemoveUpdate.clear()

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    def AddReservedUpdate(self, pEntity) -> None:
        uiClassType = pEntity.GetClassType()

        uiFlags = pEntity.GetFlags()
        uiFlags = uiFlags & ~NTL_PLEFLAG_NOTUPDATE
        pEntity.SetFlags(uiFlags)

        # update group register
        pRenderGroup = FindUpdateGroup(uiClassType)

        if not pRenderGroup:
            pRenderGroup = NTL_NEW CNtlPLRenderGroup
            RegisterUpdateGroup(uiClassType, pRenderGroup)

        pRenderGroup.AddEntity(pEntity)

def RemoveReservedUpdate(self, pEntity) -> None:
    uiClassType = pEntity.GetClassType()

    # update remove
    pRenderGroup = FindUpdateGroup(uiClassType)
    NTL_ASSERTE(pRenderGroup)

    # AddReservedUpdate占쏙옙占쏙옙占쏙옙 NTL_PLEFLAG_NOTUPDATE Flag占쏙옙 占쏙옙占쏙옙.
    # 占싼뱄옙占싱띰옙 AddReservedUpdate Update 占쏙옙占승곤옙 占쏙옙占쏙옙占싫댐옙.
    # 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占식억옙占쌔둔댐옙. // Cz
    pRenderGroup.RemoveEntity(pEntity)

def MarkAutoDeleteFlag(self, eType) -> None:
    m_uiAutoDelAlarmFlags = m_uiAutoDelAlarmFlags | (1 << eType)

def Update(self, fElapsed) -> None:
    def NTL_SPROFILE(Update):

        # scheduling resource update
        GetNtlResourceManager().Update(fElapsed)
    GetNtlPLOptionManager().Update(CNtlPLGlobal.m_RwCamera, fElapsed)

    if m_bThreadLoad:
        def NTL_RPROFILE_VOID():
            pass  # TODO(snake): port the rest of this

        # distance filter 처占쏙옙.
        UpdateDistanceFilter(fElapsed)

    # update sound
    UpdateSound(fElapsed)

    # DN Control
    GetDnController().Update( fElapsed )

    # update
    CNtlPLRenderGroup *pGroup, *pInstanceGroup, *pRenderingGroup
    pEntity: "CNtlPLEntity" = None
    it: "MapRenderGroup.iterator" = None

    fWeightElapsed: "RwReal" = None

    for it in range(m_mapUpdateGroup.begin(), m_mapUpdateGroup.end()):
        pGroup = (*it).second

        the: "CNtlPLRenderGroup.MapEntity.iterator" = None
        pmapEntity = pGroup.GetEntities()
        while True:  # was: for(the = pmapEntity->begin(); the != pmapEntity->end();)  TODO(snake): figure out what this loop does
            pEntity = (*the).second

            fWeightElapsed = fElapsed
            if pEntity.GetFlags() & NTL_PLEFLAG_WEIGHT_ELAPSED_TIME:
                fWeightElapsed = pEntity.GetWeightElapsedTime()*fElapsed

            if not pEntity.Update(fWeightElapsed):
                eType = pEntity.GetClassType()
                if m_uiAutoDelAlarmFlags & (1 << eType):
                    AlarmAutoDelete(pEntity)

                pInstanceGroup = FindInstanceGroup(pEntity.GetClassType())
                pInstanceGroup.RemoveEntity(pEntity)

                pRenderingGroup = FindRenderingGroup(pEntity.GetLayer())
                if pRenderingGroup:
                    pRenderingGroup.RemoveEntity(pEntity)

                pEntity.Destroy()
                CNtlPLEntityFactory.DeleteEntity(pEntity)
                the = pmapEntity.erase(the)
            else:
                the += 1

    ProcReservedRemove()

    ProcReservedAdd()

    # gui
    CNtlPLGuiManager.GetInstance().Update( fElapsed )

    def NTL_EPROFILE():
        pass  # TODO(snake): port the rest of this


    def UpdateBeforeCamera(self, fElapsed) -> None:
        def NTL_SPROFILE(UpdateBeforeCamera):

            if m_bThreadLoad:
                def NTL_RPROFILE_VOID():
                    pass  # TODO(snake): port the rest of this

            CNtlPLGuiManager.GetInstance().UpdateBeforeCamera(fElapsed)

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    def Render4RWWorld(self) -> None:
        NTL_SPROFILE("CNtlPLVisualManager::Render4RWWorld")

        if RpPVSQuery(CNtlPLGlobal.m_pRpWorld):
            if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PVS_LOCKING):
                CNtlPLGlobal.m_RpWorldSector = RpPVSSetViewPosition(CNtlPLGlobal.m_pRpWorld, RwMatrixGetPos(RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))))

            SectorRenderCallBack = RpWorldGetSectorRenderCallBack(CNtlPLGlobal.m_pRpWorld)

            (GetSceneManager().GetWorld().GetWorldFieldMgr()).BeginRenderSector()

            RpWorldSetSectorRenderCallBack(CNtlPLGlobal.m_pRpWorld, NtlWorldSectorRenderCallBack_PVS)

            RwCameraForAllSectorsInFrustum(CNtlPLGlobal.m_RwCamera, NtlWorldSectorRenderCallback, None)

            RwCameraForAllSectorsInFrustum(CNtlPLGlobal.m_RwCamera, NtlWorldSectorAtomicCallback, None)

            RpWorldSetSectorRenderCallBack(CNtlPLGlobal.m_pRpWorld, SectorRenderCallBack)

            (GetSceneManager().GetWorld().GetWorldFieldMgr()).EndRenderSector()

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    def Render(self) -> None:
        NTL_SPROFILE("CNtlPLVisualManager::Render")

        if m_bThreadLoad:
            def NTL_RPROFILE_VOID():
                pass  # TODO(snake): port the rest of this

            if CNtlPLGlobal.m_uiRenderFlag & dFLAG_EXCEPT_GUI:
                def NTL_RPROFILE_VOID():
                    pass  # TODO(snake): port the rest of this

            # #ifdef _DEBUG  (preprocessor? i barely know her)
            CNtlPLGlobal.m_uiCullTestCnt = 0
        CNtlPLGlobal.m_uiCullTestAtomicCnt = 0
        CNtlPLGlobal.m_uiRenderAtomicCnt = 0
        # #endif

        dGET_WORLD_PARAM().WorldPolyCnt = 0

        # #ifdef dNTL_WORLD_CULLING_NEW

        # renderFrame update
        CNtlPLGlobal.m_uiRenderFrame = RWSRCGLOBAL(renderFrame)

        # #else

        m_CullScheduler.Update(g_GetElapsedTime())

        # Entity 占시몌옙 체크
        # 	static RwReal	g_fCullTimeCur	= 0.0f;
        # 	static RwReal	g_fCullTime		= 0.05f / 3.0f;
        # 	static RwInt32	g_iCullMode		= 0;
        #
        # 	g_fCullTimeCur -= g_GetElapsedTime();
        # 	if (g_fCullTimeCur < 0.0f)
        # 	{
        # 		CNtlPLRenderGroup* pNtlPLRenderGroup = NULL;
        #
        # 		// Object Culling Test를 Frustum Sector 기준으로 Visible에 문제가 생긴다.
        # 		switch (g_iCullMode)
        # 		{
        # 		case 0:
        # 			{
        # 				pNtlPLRenderGroup = FindInstanceGroup(PLENTITY_OBJECT);
        # 				break;
        # 			}
        # 		case 1:
        # 			{
        # 				pNtlPLRenderGroup = FindInstanceGroup(PLENTITY_CHARACTER);
        # 				break;
        # 			}
        # 		case 2:
        # 			{
        # 				pNtlPLRenderGroup = FindInstanceGroup(PLENTITY_LAYER_EFFECT);
        # 				break;
        # 			}
        # 		}
        #
        # 		if (pNtlPLRenderGroup)
        # 		{
        # 			CNtlPLRenderGroup::MapEntity* pmapNtlPLRenderGroupEntity	= pNtlPLRenderGroup->GetEntities();
        # 			CNtlPLRenderGroup::MapEntity::iterator it					= pmapNtlPLRenderGroupEntity->begin();
        # 			CNtlPLRenderGroup::MapEntity::iterator itEnd				= pmapNtlPLRenderGroupEntity->end();
        #
        # 			while (it != itEnd)
        # 			{
        # 				it->second->CullingTest(CNtlPLGlobal::m_RwCamera);
        # 				++it;
        # 			}
        # 		}
        # 		if (++g_iCullMode > 2)
        # 		{
        # 			g_iCullMode = 0;
        # 		}
        #
        # 		g_fCullTimeCur = g_fCullTime;
        # 	}
        # #endif

        # atomic sorter reset
        m_pSortContainer.Reset()
        m_listDeferredText.clear()

        pGroup: "CNtlPLRenderGroup" = None
        pEntity: "CNtlPLEntity" = None
        it: "MapRenderGroup.iterator" = None

        cameraframe = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
        camPos = RwMatrixGetPos(RwFrameGetLTM(cameraframe))

        for it in range(m_mapRenderGroup.begin(), m_mapRenderGroup.end()):
            pGroup = (*it).second
            if pGroup.GetLayer() == PLENTITY_LAYER_RWWORLD:
                NtlDepthAtmosphere.CaptureSky()  # fog and sky layers are done, nothing of the world yet
                match GetSceneManager().GetActiveWorldType():
                    case AW_HEGITHFIELD:
                        RwCameraForAllSectorsInFrustum(CNtlPLGlobal.m_RwCamera, NtlWorldSectorRenderCallback, None)
                    RwCameraForAllSectorsInFrustum(CNtlPLGlobal.m_RwCamera, NtlWorldSectorAtomicCallback, None)
                    break
                    # 占싸듸옙占쏙옙
                    case AW_RWWORLD:
                        Render4RWWorld()
                    break
            else:
                # begin render state setting
                uiRenderLayer = pGroup.GetLayer()
                the: "CNtlPLRenderGroup.MapEntity.iterator" = None
                pmapEntity = pGroup.GetEntities()

                if uiRenderLayer == PLENTITY_LAYER_PLAYERNAME or uiRenderLayer == PLENTITY_LAYER_DAMAGEBOX or uiRenderLayer == PLENTITY_LAYER_EFFECT or uiRenderLayer == PLENTITY_LAYER_SHORELINE or uiRenderLayer == PLENTITY_LAYER_WEATHER:
                    # AA filters: name tags and damage text are collected and
                    # rendered AFTER the composite pass so they are not filtered.
                    bDeferText = (CNtlPostEffectCamera.IsAAFilterEnabled() and (uiRenderLayer == PLENTITY_LAYER_PLAYERNAME or uiRenderLayer == PLENTITY_LAYER_DAMAGEBOX))

                    for the in range(pmapEntity.begin(), pmapEntity.end()):
                        pEntity = (*the).second
                        if pEntity.IsVisible():
                            # #ifdef dNTL_WORLD_TOOL_MODE
                            if CNtlPLGlobal.m_IsMinimapRendering and not (pEntity.GetMinimapLayer() & CNtlPLGlobal.m_uiMinimapLayer):
                                continue
                            # #endif
                            if bDeferText:
                                RwV3d vPos, vTemp
                                vPos = pEntity.GetPosition()
                                RwV3dSubMacro(vTemp, vPos, camPos)
                                fDepth = RwV3dDotProduct(vTemp, vTemp)
                                m_listDeferredText.push_back(std.make_pair(fDepth, pEntity))
                            else:
                                m_pSortContainer.Push(PLSORT_ENTITY, pEntity, camPos)
                else:
                    BeginRenderGroupLayer(uiRenderLayer)
                    for the in range(pmapEntity.begin(), pmapEntity.end()):
                        pEntity = (*the).second

                        if pEntity.IsVisible():
                            # #ifdef dNTL_WORLD_TOOL_MODE
                            if CNtlPLGlobal.m_IsMinimapRendering and not (pEntity.GetMinimapLayer() & CNtlPLGlobal.m_uiMinimapLayer):
                                continue
                            # #endif
                            pEntity.Render()
                    EndRenderGroupLayer(uiRenderLayer)


        # Dynamic sun shadows: every opaque layer is in the frame and the depth buffer now; the sorted
        # entities below (water, effects, names, alpha objects) must not be darkened. No-op unless armed.
        NtlDynamicShadowsApply()

        m_pSortContainer.DepthSort()
        m_pSortContainer.Render()

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    def PostRender(self) -> None:
        def NTL_SPROFILE(PostRender):

            if m_bThreadLoad:
                def NTL_RPROFILE_VOID():
                    pass  # TODO(snake): port the rest of this

            # gui
            BeginGuiRenderState()
        CNtlPLGuiManager.GetInstance().Render()
        CNtlPLGuiManager.GetInstance().PostRender()
        EndGuiRenderState()

        def NTL_EPROFILE():
            pass  # TODO(snake): port the rest of this

    def RenderDeferredText(self) -> None:
        if m_listDeferredText.empty():
            return

        # Sort far -> near so near tags draw last (on top).
        m_listDeferredText.sort()
        m_listDeferredText.reverse()

        # Rendered into the name camera, which shares the world camera's z-buffer
        # (still holding the world depth) - so tags occluded by geometry fail the
        # depth test and stay hidden.
        uiLastLayer = 0xFFFFFFFF
        list>.iterator it
        for it in range(m_listDeferredText.begin(), m_listDeferredText.end()):
            pEntity = (*it).second
            if pEntity == None or not pEntity.IsVisible():
                continue

            uiRenderLayer = pEntity.GetLayer()
            if uiRenderLayer != uiLastLayer:
                if uiLastLayer != 0xFFFFFFFF:
                    EndRenderGroupLayer(uiLastLayer)
                BeginRenderGroupLayer(uiRenderLayer)
                uiLastLayer = uiRenderLayer

            pEntity.Render()

        if uiLastLayer != 0xFFFFFFFF:
            EndRenderGroupLayer(uiLastLayer)

def SetThreadLoad(self, bThreadLoad) -> None:
    m_bThreadLoad = bThreadLoad

def ResetGuiManager(self, iScreenWidth, iScreenHeight) -> None:
    # gui destroy
    CNtlPLGuiManager.GetInstance().Destroy()

    CNtlPLGuiManager.GetInstance().Create(iScreenWidth,iScreenHeight)

def CreateEntity(self, eType, pKey, pParam=None*/) -> "CNtlPLEntity":
    NTL_FUNCTION("CNtlPLVisualManager::CreateEntity")

    if eType != PLENTITY_SKY and eType != PLENTITY_FOG and eType != PLENTITY_WORLD and eType != PLENTITY_WATER and eType != PLENTITY_PLANT and eType != PLENTITY_WEATHER and eType != PLENTITY_DUMMY_WORLD:
        NTL_PRE(CNtlPLGlobal.m_pRpWorld)

    pEntity = CNtlPLEntityFactory.CreateEntity(eType, pParam)

    if pEntity:
        uiFlags = pEntity.GetFlags()
        #		if( !(uiFlags & NTL_PLEFLAG_NOT_ADD_WORLD) )
        #			NTL_PRE(CNtlPLGlobal::m_pRpWorld);

        if not (uiFlags & NTL_PLEFLAG_NOT_PROPERTY_USED):
            pProperty = CNtlPLPropertyContainer.GetInstance().GetProperty(eType, pKey)
            if pProperty:
                pEntity.SetProperty(pProperty)
            else:
                DBO_WARNING_MESSAGE("CNtlPLVisualManager::CreateEntity the property(.xml) find not(" << pKey << ") type " << eType << "")
                # An effect must have an unconditional property.
                if eType == PLENTITY_EFFECT:
                    NTL_DELETE(pEntity)
                    return None


        pEntity.Create(pParam)

        pEntity.PostCreate()

        pEntity.SetName(pKey)

        AddPLEntity(pEntity)

        pEntity.AddWorld()

    NTL_RETURN(pEntity)

def DeleteEntity(self, pEntity) -> None:
    NTL_FUNCTION("CNtlPLVisualManager::DeleteEntity")

    NTL_PRE(pEntity)

    pEntity.Destroy()

    RemovePLEntity(pEntity)

    CNtlPLEntityFactory.DeleteEntity(pEntity)

    NTL_RETURNVOID()

def AddPLEntity(self, pEntity) -> "RwBool":
    NTL_FUNCTION("CNtlPLVisualManager::AddPLEntity")
    NTL_PRE(pEntity.IsValid())

    uiClassType = pEntity.GetClassType()

    # instance group register
    pRenderGroup = FindInstanceGroup(uiClassType)

    if not pRenderGroup:
        pRenderGroup = NTL_NEW CNtlPLRenderGroup
        RegisterInstanceGroup(uiClassType, pRenderGroup)

    if uiClassType == PLENTITY_DUMMY_WORLD:
        m_pRWWorldEntity = CNtlPLDummyWorld( pEntity )
    elif uiClassType == PLENTITY_WORLD:
        m_pWorldEntity = CNtlPLWorldEntity( pEntity )
    elif uiClassType == PLENTITY_SKY:
        m_pSkyEntity = CNtlPLSky( pEntity )
    elif uiClassType == PLENTITY_FOG:
        m_pFogEntity = CNtlPLFog( pEntity )
    elif uiClassType == PLENTITY_WATER:
        m_pWaterEntity = CNtlPLWater( pEntity )
    elif uiClassType == PLENTITY_PLANT:
        m_pPlantEntity = CNtlPLPlant( pEntity )
    elif uiClassType == PLENTITY_OBJECT:
        AddDistanceFilter(pEntity)

        # Event Object라면 SL에 Event를 날린다.
        pObject = CNtlPLObject(pEntity)
        if pObject and pObject.GetProperty().GetObjectType() == E_OBJECT_MILEPOST:
            CNtlPLEventGenerator.CreateEventObject(True, pObject)

    pRenderGroup.AddEntity(pEntity)

    # update group register
    pRenderGroup = FindUpdateGroup(uiClassType)

    if not pRenderGroup:
        pRenderGroup = NTL_NEW CNtlPLRenderGroup
        RegisterUpdateGroup(uiClassType, pRenderGroup)

    uiFlags = pEntity.GetFlags()
    if not (uiFlags & NTL_PLEFLAG_NOTUPDATE):
        pRenderGroup.AddEntity(pEntity)

    # rendering group register
    uiRenderingLayer = pEntity.GetLayer()
    if uiRenderingLayer != PLENTITY_LAYER_INVALID:
        pRenderGroup = FindRenderingGroup(uiRenderingLayer)

        if not pRenderGroup:
            pRenderGroup = NTL_NEW CNtlPLRenderGroup
            RegisterRenderingGroup(uiRenderingLayer, pRenderGroup)

        pRenderGroup.AddEntity(pEntity)

    NTL_RETURN(True)

def RemovePLEntity(self, pEntity) -> None:
    NTL_FUNCTION("CNtlPLVisualManager::RemovePLEntity")
    NTL_PRE(pEntity.IsValid())

    uiClassType = pEntity.GetClassType()

    # data clear
    if uiClassType == PLENTITY_DUMMY_WORLD:
        m_pRWWorldEntity = None
    elif uiClassType == PLENTITY_WORLD:
        m_pWorldEntity = None
    elif uiClassType == PLENTITY_SKY:
        m_pSkyEntity = None
    elif uiClassType == PLENTITY_FOG:
        m_pFogEntity = None
    elif uiClassType == PLENTITY_WATER:
        m_pWaterEntity = None
    elif uiClassType == PLENTITY_PLANT:
        m_pPlantEntity = None
    elif uiClassType == PLENTITY_OBJECT:
        # If it is an event object, it drops the delete event on the simulation layer before deleting it (by agebreak)
        pObject = CNtlPLObject(pEntity)
        if pObject.GetProperty().GetObjectType() != E_OBJECT_NORMAL:
            CNtlPLEventGenerator.CreateEventObject(False, pEntity)

    # instance remove
    pRenderGroup = FindInstanceGroup(uiClassType)
    if pRenderGroup:
        pRenderGroup.RemoveEntity(pEntity)

    # update remove
    pRenderGroup = FindUpdateGroup(uiClassType)
    if pRenderGroup:
        pRenderGroup.RemoveEntity(pEntity)

    # rendering remove
    uiRenderingLayer = pEntity.GetLayer()
    pRenderGroup = FindRenderingGroup(uiRenderingLayer)
    if pRenderGroup:
        pRenderGroup.RemoveEntity(pEntity)

    # reserved 占쏙옙占쏙옙 remove
    it: "MapReservedUpdate.iterator" = None
    it = m_mapAddUpdate.find(pEntity)
    if it != m_mapAddUpdate.end():
        m_mapAddUpdate.erase(it)

    it = m_mapRemoveUpdate.find(pEntity)
    if it != m_mapRemoveUpdate.end():
        m_mapRemoveUpdate.erase(it)

    # distane filter group占쏙옙占쏙옙 remove 占싼댐옙.
    if m_pDistFiterGroup:
        RemoveDistanceFilter(pEntity)
        #		m_pDistFiterGroup->RemoveEntity(pEntity);


    NTL_RETURNVOID()

def AddUpdate(self, pEntity) -> None:
    m_mapAddUpdate[pEntity] = pEntity

def RemoveUpdate(self, pEntity) -> None:
    m_mapRemoveUpdate[pEntity] = pEntity

def AddDistanceFilter(self, pEntity) -> None:
    m_pDistFiterGroup.AddEntity(pEntity)

    iSetCount = m_pDistFiterGroup.GetFilterSetCount()
    if iSetCount > 0:
        m_fDistFilterDetectTime = CNtlPLGlobal.m_fDistFiterFrequency/iSetCount

def RemoveDistanceFilter(self, pEntity) -> None:
    m_pDistFiterGroup.RemoveEntity(pEntity)

    iSetCount = m_pDistFiterGroup.GetFilterSetCount()
    if iSetCount > 0:
        m_fDistFilterDetectTime = CNtlPLGlobal.m_fDistFiterFrequency/iSetCount

def GetActiveWorldType(self) -> "EActiveWorldType":
    #
    # 占쏙옙占쏙옙
    # if(m_pRWWorldEntity)
    # return AW_RWWORLD;
    # else if(m_pWorldEntity)
    # return AW_HEGITHFIELD;
    # else
    # return AW_NONE;
    if m_pWorldEntity:
        return m_pWorldEntity.GetActiveWorldType()
    else:
        return AW_NONE

def RegisterInstanceGroup(self, uiClassType, pRenderGroup) -> None:
    m_mapInstanceGroup[uiClassType] = pRenderGroup

def RegisterUpdateGroup(self, uiClassType, pRenderGroup) -> None:
    m_mapUpdateGroup[uiClassType] = pRenderGroup

def RegisterRenderingGroup(self, uiRenderLayer, pRenderGroup) -> None:
    pRenderGroup.SetLayer(uiRenderLayer)
    m_mapRenderGroup[uiRenderLayer] = pRenderGroup

def FindInstanceGroup(self, uiClassType) -> "CNtlPLRenderGroup":
    it: "MapRenderGroup.iterator" = None
    it = m_mapInstanceGroup.find(uiClassType)
    if it != m_mapInstanceGroup.end():
        return (*it).second

    return None

def FindUpdateGroup(self, uiClassType) -> "CNtlPLRenderGroup":
    it: "MapRenderGroup.iterator" = None
    it = m_mapUpdateGroup.find(uiClassType)
    if it != m_mapUpdateGroup.end():
        return (*it).second

    return None

def FindRenderingGroup(self, uiRenderLayer) -> "CNtlPLRenderGroup":
    it: "MapRenderGroup.iterator" = None
    it = m_mapRenderGroup.find(uiRenderLayer)
    if it != m_mapRenderGroup.end():
        return (*it).second

    return None


def GetRWWorldHeight(self, pWorldPos, fHeight, pNormal, fLineLen) -> "RwBool":
    CNtlPLGlobal.m_pWHEntity = None

    if not GetWorld().GetWorldReady():
        fHeight = 0.0
        return False

    # object line collision 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙.
    Line: "RwLine" = None
    RwV3dAssign(Line.start, pWorldPos)
    RwV3dAssign(Line.end, pWorldPos)
    Line.start.y += 2.0
    Line.end.y -= fLineLen

    bObjColl = False
    sObjInter: "SWorldIntersect" = None
    bObjColl = Collision_WorldIntersectionLineTopDown(Line, sObjInter)
    if bObjColl and (GetWorldAttribute(*pWorldPos) & dNMAP_MINI_INDOOR_TILE_FLAG):
        pEntity = RpNtlAtomicGetData(sObjInter.pAtomic)
        if pEntity and pEntity.GetClassType() == PLENTITY_OBJECT:
            pObject = pEntity
            if pObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or pObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                fHeight = sObjInter.vCollPos.y
                if pNormal:
                    RwV3dAssign(pNormal, sObjInter.vNormal)
                CNtlPLGlobal.m_pWHEntity = pEntity

                return True

    # height field 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
    sHFInter: "SWorldIntersect" = None
    bHFColl = False
    bHFColl = Collision_IndoorIntersectionLineTopDown(Line, sHFInter)

    if bObjColl:
        if bHFColl:
            if sHFInter.vCollPos.y >= sObjInter.vCollPos.y:
                fHeight = sHFInter.vCollPos.y
                if pNormal:
                    RwV3dAssign(pNormal, sHFInter.vNormal)

            else:
                fHeight = sObjInter.vCollPos.y
                if pNormal:
                    RwV3dAssign(pNormal, sObjInter.vNormal)
                CNtlPLGlobal.m_pWHEntity = RpNtlAtomicGetData(sObjInter.pAtomic)
        else:
            fHeight = sObjInter.vCollPos.y
            if pNormal:
                RwV3dAssign(pNormal, sObjInter.vNormal)
            CNtlPLGlobal.m_pWHEntity = RpNtlAtomicGetData(sObjInter.pAtomic)
    else:
        if bHFColl:
            fHeight = sHFInter.vCollPos.y
            if pNormal:
                RwV3dAssign(pNormal, sHFInter.vNormal)
        else:
            # If nothing conflicts, start it up again.
            Line.start.y += fLineLen  # existing 200.0f;
            bHFColl = Collision_IndoorIntersectionLineTopDown(Line, sHFInter)
            if bHFColl:
                fHeight = sHFInter.vCollPos.y
                if pNormal:
                    RwV3dAssign(pNormal, sHFInter.vNormal)
            else:
                GetRWTerrainHeight(pWorldPos, fHeight)
                #fHeight = pWorldPos->y;
                if pNormal:
                    RwV3dAssign(pNormal, CNtlPLGlobal.m_vYAxisV3)

    if not bObjColl and not bHFColl:
        DBO_TRACE(bObjColl or bHFColl, "GetWorldHeight : Failed : IN(" << pWorldPos.x << "," << pWorldPos.y << "," << pWorldPos.z << "), OUT_HEIGHT(" << fHeight << ")")

    return True

def GetHeightFieldWorldHeight(self, pWorldPos, fHeight, pNormal, fLineLen) -> "RwBool":
    CNtlPLGlobal.m_pWHEntity = None

    if not GetWorld().GetWorldReady():
        fHeight = 0.0
        return False

    # object line collision 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙.
    Line: "RwLine" = None
    RwV3dAssign(Line.start, pWorldPos)
    RwV3dAssign(Line.end, pWorldPos)
    Line.start.y += 2.0
    Line.end.y -= fLineLen

    bObjColl = False
    sObjInter: "SWorldIntersect" = None
    bObjColl = Collision_WorldIntersectionLineTopDown(Line, sObjInter)
    if bObjColl and (GetWorldAttribute(*pWorldPos) & dNMAP_MINI_INDOOR_TILE_FLAG):
        pEntity = RpNtlAtomicGetData(sObjInter.pAtomic)
        if pEntity and pEntity.GetClassType() == PLENTITY_OBJECT:
            pObject = pEntity
            if pObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or pObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                fHeight = sObjInter.vCollPos.y
                if pNormal:
                    RwV3dAssign(pNormal, sObjInter.vNormal)
                CNtlPLGlobal.m_pWHEntity = pEntity

                return True

    # height field 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
    sHFInter: "SWorldIntersect" = None
    bHFColl = False
    bHFColl = Collision_HeightFieldIntersectionLineTopDown(Line, sHFInter)

    if bObjColl:
        if bHFColl:
            if sHFInter.vCollPos.y >= sObjInter.vCollPos.y:
                fHeight = sHFInter.vCollPos.y
                if pNormal:
                    RwV3dAssign(pNormal, sHFInter.vNormal)

            else:
                fHeight = sObjInter.vCollPos.y
                if pNormal:
                    RwV3dAssign(pNormal, sObjInter.vNormal)
                CNtlPLGlobal.m_pWHEntity = RpNtlAtomicGetData(sObjInter.pAtomic)
        else:
            fHeight = sObjInter.vCollPos.y
            if pNormal:
                RwV3dAssign(pNormal, sObjInter.vNormal)
            CNtlPLGlobal.m_pWHEntity = RpNtlAtomicGetData(sObjInter.pAtomic)
    else:
        if bHFColl:
            fHeight = sHFInter.vCollPos.y
            if pNormal:
                RwV3dAssign(pNormal, sHFInter.vNormal)
        else:
            # �ƹ��͵� �浹�� �ȵǾ��� ���.. start ��ġ�� �÷��� �ѹ��� �Ѵ�.
            Line.start.y += fLineLen  # 占쏙옙占쏙옙 200.0f;
            bHFColl = Collision_HeightFieldIntersectionLineTopDown(Line, sHFInter)
            if bHFColl:
                fHeight = sHFInter.vCollPos.y
                if pNormal:
                    RwV3dAssign(pNormal, sHFInter.vNormal)
            else:
                GetHeightFieldTerrainHeight(pWorldPos, fHeight)
                #fHeight = pWorldPos->y;
                if pNormal:
                    RwV3dAssign(pNormal, CNtlPLGlobal.m_vYAxisV3)

    if not bObjColl and not bHFColl:
        DBO_TRACE(bObjColl or bHFColl, "GetWorldHeight : Failed : IN(" << pWorldPos.x << "," << pWorldPos.y << "," << pWorldPos.z << "), OUT_HEIGHT(" << fHeight << ")")

    return True

def GetRWTerrainHeight(self, pWorldPos, fHeight) -> "RwBool":
    if not GetWorld().GetWorldReady():
        fHeight = -999.0
        return False

    # height field 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
    vTmp: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vTmp, pWorldPos.x, pWorldPos.y, pWorldPos.z)
    fHeight = GetWorld().GetWorldSectorHeight(vTmp)

    return True

def GetHeightFieldTerrainHeight(self, pWorldPos, fHeight) -> "RwBool":
    if not GetWorld().GetWorldReady():
        fHeight = -999.0
        return False

    # height field 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
    vTmp: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vTmp, pWorldPos.x, pWorldPos.y, pWorldPos.z)
    fHeight = GetWorld().GetWorldSectorHeight(vTmp)

    return True

def IsWorldReady(self) -> "RwBool":
    # 占싸듸옙占쏙옙
    eWorldType = GetActiveWorldType()

    if eWorldType == AW_NONE:
        return False

    if GetWorld() and GetWorld().GetWorldReady():
        return True

    return False

def GetWorldHeight(self, pWorldPos, fHeight, pNormal, fLineLen=1000.0*/) -> "RwBool":
    eWorldType = GetActiveWorldType()

    if eWorldType == AW_NONE:
        return False

    if eWorldType == AW_RWWORLD:
        return GetRWWorldHeight(pWorldPos, fHeight, pNormal, fLineLen)
    else:
        return GetHeightFieldWorldHeight(pWorldPos, fHeight, pNormal, fLineLen)

#
# world position占쏙옙 占쌔댐옙占싹댐옙 terrain 占쏙옙占쏙옙占쏙옙 占쌔댐옙占싹댐옙 height占쏙옙 占쏙옙占싹댐옙 interface 占쌉쇽옙.
# \return terrain height value占쏙옙 占쏙옙占쏙옙占싼댐옙.
# \param pWorldPos world position占쏙옙 占쌔댐옙占싹댐옙 RwV3d pointer
#
def GetTerrainHeight(self, pWorldPos, fHeight) -> "RwBool":
    eWorldType = GetActiveWorldType()

    if eWorldType == AW_NONE:
        return False

    if eWorldType == AW_RWWORLD:
        return GetRWTerrainHeight(pWorldPos, fHeight)
    else:
        return GetHeightFieldTerrainHeight(pWorldPos, fHeight)


def GetWorldPtr(self) -> "RpWorld":
    return CNtlPLGlobal.m_pRpWorld


#
# world占쏙옙 pick占쏙옙 polygon占쏙옙 찾占승댐옙.
# 캐릭터를 피킹하고... 피킹된 캐릭터끼리 거리 구해서 가까운 놈 선택하고,
# 占쏙옙占쏙옙占쏙옙 占쌕쏙옙 占신몌옙 占쏟교몌옙 占쌔쇽옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 sPickInfo.pPLEntity = GetTerrain() 占쏙옙 占쌍억옙占쌍곤옙,
# 캐占쏙옙占싶곤옙 占쏙옙占쏙옙占쏙옙 sPickInfo.pPLEntity = CNtlPLCharacter占쏙옙 占쌍억옙占쌍몌옙 占싫댐옙.
# \return �浿�� polygon�� ��ǥ.
#

def PickWorld(self, iPosX, iPosY, sPickInfo, fPickTerrainLimit, fPickObjLimit) -> "RwBool":
    #	return PickWorld_Old( iPosX, iPosY, sPickInfo, fPickTerrainLimit, fPickObjLimit );
    return PickWorld_New( iPosX, iPosY, sPickInfo, fPickTerrainLimit, fPickObjLimit )

def PickTerrian(self, vStartPos, vEndPos, sPickInfo) -> "RwBool":
    eWorldType = GetActiveWorldType()

    if eWorldType == AW_NONE:
        return False

    sPickInfo.pPLEntity = None
    if GetWorld().PickTerrain(vStartPos, vEndPos, sPickInfo.vPickPos):
        sPickInfo.pPLEntity = GetWorld()
        return True

    return False

def PickTerrianAndWater(self, vStartPos, vEndPos, sPickInfo) -> "RwBool":
    eWorldType = GetActiveWorldType()

    if eWorldType == AW_NONE:
        return False

    sPickInfo.pPLEntity = None
    if GetWorld().PickTerrainAndWater(vStartPos, vEndPos, sPickInfo.vPickPos):
        sPickInfo.pPLEntity = GetWorld()
        return True

    return False

#
# RwBool CNtlPLVisualManager::PickWorld_Old(RwInt32 iPosX, RwInt32 iPosY, SWorldPickInfo& sPickInfo, RwReal fPickTerrainLimit, RwReal fPickObjLimit)
# {
# EActiveWorldType eWorldType = GetActiveWorldType();
# if(eWorldType == AW_NONE)
# return FALSE;
#
# aaaa
# sPickInfo.pPLEntity = NULL;
#
# // 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙.
# RwBool bPickTerrain = FALSE;
# RwV3d vTerrain;
# if(!sPickInfo.bTerrainExclusion)
# {
# if(eWorldType == AW_RWWORLD)
# {
# }
# else
# {
# GetWorld()->Pick(iPosX, iPosY, sPickInfo);
# if(sPickInfo.pPLEntity)
# {
# RwV3dAssign(&vTerrain, &sPickInfo.vPickPos);
# bPickTerrain = TRUE;
# }
# }
# }
#
# // object占쏙옙 picking 占싼댐옙.
#
# sPickInfo.pPLEntity = NULL;
#
# RwV2d vScreenPos;
# vScreenPos.x = (RwReal)iPosX;
# vScreenPos.y = (RwReal)iPosY;
#
# RwLine CameraRay;
# RwCameraCalcPixelRay( CNtlPLGlobal::m_RwCamera, &CameraRay, &vScreenPos );
# Pick_WorldIntersectionLine(CameraRay, sPickInfo, fPickObjLimit);
#
# // object占쏙옙占쏙옙 picking 占싫곤옙占쏙옙 占쏙옙占쏙옙占싹몌옙.
# if(sPickInfo.pPLEntity)
# {
# if(bPickTerrain)
# {
# RwV3d vSub;
# RwV3dSubMacro(&vSub, &vTerrain, &CameraRay.start);
# RwReal fTerrainLen = CNtlMath::MathRwV3dSquaredLength(&vSub);
# RwV3dSubMacro(&vSub, &sPickInfo.vPickPos, &CameraRay.start);
# RwReal fObjLen = CNtlMath::MathRwV3dSquaredLength(&vSub);
# if(fTerrainLen < fObjLen)
# {
# sPickInfo.pPLEntity = GetWorld();
# RwV3dAssign(&sPickInfo.vPickPos, &vTerrain);
# }
# }
# }
# else
# {
# if(bPickTerrain)
# {
# RwV3d vSub;
# RwV3dSubMacro(&vSub, &vTerrain, &CameraRay.start);
# RwReal fTerrainLen = RwV3dLength(&vSub);
# if(fTerrainLen < fPickTerrainLimit)
# {
# sPickInfo.pPLEntity = GetWorld();
# RwV3dAssign(&sPickInfo.vPickPos, &vTerrain);
# }
# }
# }
#
# if(sPickInfo.pPLEntity)
# return TRUE;
#
# return FALSE;
# }
def PickWorld_New(self, iPosX, iPosY, sPickInfo, fPickTerrainLimit, fPickObjLimit) -> "RwBool":
    eWorldType = GetActiveWorldType()
    if eWorldType == AW_NONE:
        return False

    # SSAA/FSR: the world camera raster is scaled relative to the window, but
    # mouse coordinates are window-space. Scale them so RwCameraCalcPixelRay
    # (which divides by the raster size) produces the correct ray.
    if True:  # scoped block (python does not have those, so here is an if)
        fRenderScale = CNtlPostEffectCamera.GetRenderScale()
        if fRenderScale != 1.0:
            iPosX = (iPosX * fRenderScale)
            iPosY = (iPosY * fRenderScale)

    #////////////////////////////////////////////////////////////////////////
    #
    #	占쏙옙占쏙옙 Picking
    #
    #////////////////////////////////////////////////////////////////////////
    bPickTerrain = False
    vTerrain: "RwV3d" = None
    if not sPickInfo.bTerrainExclusion:
        sPickInfo.pPLEntity = None

        if GetWorld().Pick(iPosX, iPosY, sPickInfo.vPickPos):
            sPickInfo.pPLEntity = GetWorld()
            RwV3dAssign(vTerrain, sPickInfo.vPickPos)
            bPickTerrain = True

    #////////////////////////////////////////////////////////////////////////
    #
    #	Atomic Picking
    #
    #////////////////////////////////////////////////////////////////////////

    vScreenPos: "RwV2d" = None
    vScreenPos.x = iPosX
    vScreenPos.y = iPosY

    sPickInfo.pPLEntity = None
    m_pPickingObj.Pick(CNtlPLGlobal.m_RwCamera, CNtlPLGlobal.m_pRpWorld, vScreenPos, fPickObjLimit, sPickInfo)

    #////////////////////////////////////////////////////////////////////////
    #
    #	�浹 �Ǵ�
    #
    #////////////////////////////////////////////////////////////////////////
    CameraRay: "RwLine" = None
    RwCameraCalcPixelRay( CNtlPLGlobal.m_RwCamera, CameraRay, vScreenPos )

    if sPickInfo.pPLEntity:
        if bPickTerrain:
            vSub: "RwV3d" = None
            RwV3dSubMacro(vSub, vTerrain, CameraRay.start)
            fTerrainLen = CNtlMath.MathRwV3dSquaredLength(vSub)
            RwV3dSubMacro(vSub, sPickInfo.vPickPos, CameraRay.start)
            fObjLen = CNtlMath.MathRwV3dSquaredLength(vSub)
            if fTerrainLen < fObjLen:
                sPickInfo.pPLEntity = GetWorld()
                RwV3dAssign(sPickInfo.vPickPos, vTerrain)
    else:
        if bPickTerrain:
            vSub: "RwV3d" = None
            RwV3dSubMacro(vSub, vTerrain, CameraRay.start)
            fTerrainLen = RwV3dLength(vSub)
            if fTerrainLen < fPickTerrainLimit:
                sPickInfo.pPLEntity = GetWorld()
                RwV3dAssign(sPickInfo.vPickPos, vTerrain)

    if sPickInfo.pPLEntity:
        return True

    return False

def GetCameraCollision(self, pCameraPos, pLookAt, fRadius, vNewPos) -> "RwBool":
    return Collision_WorldIntersectionCameraData(pCameraPos, pLookAt, fRadius, vNewPos)

#
# RwBool CNtlPLVisualManager::CTLine2Sphere(RwLine* _pLine, sNPE_COLLISION_PARAM& sNPECollisionParam)
# {
# NTL_FUNCTION( "CNtlPLVisualManager::CTLine2Sphere" );
#
# RpIntersection Intersection;
# Intersection.type = rpINTERSECTLINE;
# ::CopyMemory(&Intersection.t.line, _pLine, sizeof(RwLine));
#
# RpWorldForAllAtomicIntersections(CNtlPLGlobal::m_pRpWorld, &Intersection, CNtlPLCollision::WorldIntersection4AtomicCB_CTLine2Sphere, &sNPECollisionParam);
#
# if(sNPECollisionParam._vecNPECollisionParam.size())
# {
# NTL_RETURN(TRUE);
# }
#
# NTL_RETURN(FALSE);
# }
#
# RwBool CNtlPLVisualManager::CTChar2Poly(sNPE_COLLISION_PARAM& sNPECollisionParam)
# {
# NTL_FUNCTION("CNtlPLVisualManager::ChrCollisionTest");
#
# CNtlPLObject* pNtlPLObj	= static_cast<CNtlPLObject*>(sNPECollisionParam._pNtlPLEntity);
# NTL_PRE(pNtlPLObj);
#
# RpClump* pClump = pNtlPLObj->GetClump();
# NTL_PRE(pClump);
#
# if(pNtlPLObj->GetBoundingSphere())
# {
# NTL_RETURN(FALSE);
# }
#
# RpIntersection	Intersection;
# Intersection.type	= rpINTERSECTSPHERE;
# ::CopyMemory(&Intersection.t.sphere, pNtlPLObj->GetBoundingSphere(), sizeof(RwSphere));
#
# RpWorldForAllAtomicIntersections(CNtlPLGlobal::m_pRpWorld, &Intersection, CNtlPLCollision::WorldIntersection4AtomicCB_CTChar2Poly, &sNPECollisionParam);
#
# if(sNPECollisionParam._vecNPECollisionParam.size())
# {
# NTL_RETURN(TRUE);
# }
#
# NTL_RETURN(FALSE);
# }
#
# Map Tool에서 Object Fade 효과 유무를 설정할때 사용한다.
# \param bEnable Fade 효占쏙옙 占쏙옙占쏙옙
def SetDistanceFilter(self, bEnable) -> None:
    m_bDistFiter = bEnable

    pInstanceGroup = FindInstanceGroup(PLENTITY_OBJECT)
    if pInstanceGroup:
        the: "CNtlPLRenderGroup.MapEntity.iterator" = None
        pmapEntity = pInstanceGroup.GetEntities()

        pPLObject: "CNtlPLObject" = None

        for the in range(pmapEntity.begin(), pmapEntity.end()):
            pPLObject = CNtlPLObject( (*the).second )
            pPLObject.SetFadeEnable(bEnable)

def GetWorldAttribute(self, vPos) -> "DWORD":
    # 占싸듸옙占쏙옙
    eWorldType = GetActiveWorldType()

    if eWorldType == AW_NONE:
        return 0

    return GetWorld().GetMapTileProp(vPos)

def GetWorldNormalAttribute(self, vPos) -> "DWORD":
    # 占싸듸옙占쏙옙
    eWorldType = GetActiveWorldType()

    if eWorldType == AW_NONE:
        return 0

    dwAttr = GetWorld().GetMapTileProp(vPos)

    return dwAttr
    #return (dwAttr >> 16);

def GetWorldSpecialAttribute(self, vPos) -> "DWORD":
    # 占싸듸옙占쏙옙
    eWorldType = GetActiveWorldType()

    if eWorldType == AW_NONE:
        return 0

    dwAttr = GetWorld().GetMapTileProp(vPos)
    #return (dwAttr & 0x0000ffff);
    return (dwAttr >> 16)

def GetWorldMaterialAttribute(self, vPos) -> "BYTE":
    # 占싸듸옙占쏙옙
    eWorldType = GetActiveWorldType()
    if eWorldType == AW_NONE:
        return 0

    return GetWorld().GetMaterialTileProp(vPos)

def GetWorldWaterHeight(self, vPos) -> "RwReal":
    # 占싸듸옙占쏙옙
    eWorldType = GetActiveWorldType()
    if eWorldType == AW_NONE:
        return -9999.0

    return GetWorld().GetWaterHeight(vPos)


def GetActiveBloomFactor(self) -> "RwReal":
    # 占싸듸옙占쏙옙
    eWorldType = GetActiveWorldType()
    if eWorldType == AW_NONE:
        return dMONO_POWER_DEFAULT

    pWorldEntity = GetWorld()
    if pWorldEntity == None:
        return dMONO_POWER_DEFAULT

    return GetWorld().GetMonoFactor()

def GetAvailablePos(self, _CurPos) -> "RwBool":
    # 占싸듸옙占쏙옙
    eWorldType = GetActiveWorldType()
    if eWorldType == AW_NONE:
        return True

    # #ifdef dNTL_WORLD_TOOL_MODE
    # 	RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - (dGET_WORLD_PARAM()->WorldFieldSize * 2) - dGET_WORLD_PARAM()->WorldSectorSize);
    # 	RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + (dGET_WORLD_PARAM()->WorldFieldSize * 2) + dGET_WORLD_PARAM()->WorldSectorSize);
    # #else
    # 	RwReal Max = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMax - (dGET_WORLD_PARAM()->WorldFieldSize * 2) - 1);
    # 	RwReal Min = static_cast<RwReal>(dGET_WORLD_PARAM()->WorldValueMin + (dGET_WORLD_PARAM()->WorldFieldSize * 2) + 1);
    # #endif

    # #ifdef dNTL_WORLD_TOOL_MODE
    Max = RwReal(dGET_WORLD_PARAM().WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - dGET_WORLD_PARAM().WorldSectorSize)
    Min = RwReal(dGET_WORLD_PARAM().WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + dGET_WORLD_PARAM().WorldSectorSize)
    # #else
    Max = RwReal(dGET_WORLD_PARAM().WorldValueMax - dNTL_WORLD_EXC_AOI_SIZE - 1)
    Min = RwReal(dGET_WORLD_PARAM().WorldValueMin + dNTL_WORLD_EXC_AOI_SIZE + 1)
    # #endif

    if _CurPos.x > Max or _CurPos.x < Min or _CurPos.z > Max or _CurPos.z < Min:
        return False

    return True

def SetWorldPVSActivation(self, _Flag) -> "VOID":
    # �ε��� ������ �ٸ� �ǹ̷� ���δ� �����䱸 �̴�δ� �ε���� �ǹ̰� ����

    CNtlPLGlobal.m_UseTerrainPVSMode = _Flag

def GetWorldTerrainRotate(self, pmatOut, pvPos, bPosHeightChange, fLineLen) -> "RwBool":
    # 	EActiveWorldType eWorldType = GetActiveWorldType();
    # 	if(eWorldType != AW_HEGITHFIELD)
    # 	{
    # 		return FALSE;
    # 	}

    vNormal: "RwV3d" = None
    fHeight: "RwReal" = None
    Line: "RwLine" = None

    RwV3dAssign(Line.start, pvPos)
    RwV3dAssign(Line.end, pvPos)
    Line.start.y += 2.0
    Line.end.y -= fLineLen

    sHFInter: "SWorldIntersect" = None
    bHFColl = False

    match GetActiveWorldType():
        case AW_HEGITHFIELD:
            bHFColl = Collision_HeightFieldIntersectionLineTopDown(Line, sHFInter)
        break
        case AW_RWWORLD:
            bHFColl = Collision_IndoorIntersectionLineTopDown(Line, sHFInter)
        break
    if bHFColl:
        fHeight = sHFInter.vCollPos.y
        RwV3dAssign(vNormal, sHFInter.vNormal)
    else:
        Line.start.y += 200.0
        match GetActiveWorldType():
            case AW_HEGITHFIELD:
                bHFColl = Collision_HeightFieldIntersectionLineTopDown(Line, sHFInter)
            break
            case AW_RWWORLD:
                bHFColl = Collision_IndoorIntersectionLineTopDown(Line, sHFInter)
            break
        if bHFColl:
            fHeight = sHFInter.vCollPos.y
            RwV3dAssign(vNormal, sHFInter.vNormal)
        else:
            fHeight = pvPos.y
            RwV3dAssign(vNormal, CNtlPLGlobal.m_vYAxisV3)

    CNtlMath.MathGetRotationMatrix(pmatOut, CNtlPLGlobal.m_vYAxisV3, vNormal)

    if bPosHeightChange:
        pvPos.y = fHeight

    return bHFColl

def SetSoundListener(self, pEntity) -> "VOID":
    m_pSoundListener = pEntity

def GetWorldShadowColor(self, vPos, pOutColor) -> "RwBool":
    return GetWorld().GetWorldShadowColor(vPos, pOutColor)

def GetWorldLightColor(self, vPos, pOutColor, bCalcShadow) -> "RwBool":
    return GetWorld().GetWorldLightColor(vPos, pOutColor, bCalcShadow)

def SetEntityVisible(self, eType, bVisible) -> None:
    m_mapRenderVisible[eType] = bVisible

def SetVisiblePlanet(self, bVisible) -> None:
    GetWorld().SetVisiblePlanet(bVisible)

def RunableRainBloomLight(self, fBloomShaderFadeInTime, fBloomShaderFadeOutTime) -> None:
    GetWorld().GetWorldFieldMgr().GetNtlPLBloom().RunableLightning(fBloomShaderFadeInTime, fBloomShaderFadeOutTime)

def RunableRainSkyLight(self, fSkyFadeInTime, fSkyFadeOutTime) -> None:
    GetSky().RunableLightning(fSkyFadeInTime, fSkyFadeOutTime)


#
#
# void CNtlPLVisualManager::HandleEvents(RWS::CMsg &pMsg)
# {
# NTL_FUNCTION("CNtlPLVisualManager::HandleEvents");
#
# if(pMsg.Id == g_EventRenderTick)
# {
# float fElapsed = *reinterpret_cast<float*>(pMsg.pData);
# Update(fElapsed);
# Render();
# }
#
# NTL_RETURNVOID();
# }
#
