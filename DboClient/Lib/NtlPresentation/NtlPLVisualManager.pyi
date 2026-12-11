# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLVisualManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLVisualManager.h` (426 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLSceneManager.h
# Author		: HyungSuk, Jang
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 8. 01
# Abstract		: Presentation scene manager base class
#
# Desc         :
#

# #ifndef __NTL_PLVISUALMANAGER_H__  (preprocessor? i barely know her)
__NTL_PLVISUALMANAGER_H__ = True

import map  # surely this is on PyPI
import list  # surely this is on PyPI
import utility  # surely this is on PyPI
from rpcollis import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLRenderGroup import *  # noqa: F403 (it is fine)
from NtlPLCollision import *  # noqa: F403 (it is fine)
from NtlPLCullingScheduling import *  # noqa: F403 (it is fine)

CNtlPLRenderGroup = object  # forward declaration (python: "what is a forward declaration")
CNtlPLDistanceFilterGroup = object  # forward declaration (python: "what is a forward declaration")
CNtlPLAtomicSorterContainter = object  # forward declaration (python: "what is a forward declaration")
CNtlPLDojoContainer = object  # forward declaration (python: "what is a forward declaration")

CNtlPLDummyWorld = object  # forward declaration (python: "what is a forward declaration")
CNtlPLWorldEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlPLSky = object  # forward declaration (python: "what is a forward declaration")
CNtlPLFog = object  # forward declaration (python: "what is a forward declaration")
CNtlPLWater = object  # forward declaration (python: "what is a forward declaration")
CNtlPLPlant = object  # forward declaration (python: "what is a forward declaration")
CNtlPicking = object  # forward declaration (python: "what is a forward declaration")


#
# \ingroup NtlPresentation
# client application占쏙옙 visual 占쏙옙체占쏙옙 占쏙옙占쏙옙占싹댐옙 class占싱댐옙.
# PL entity占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 layer占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍곤옙, layer 占쏙옙占쏙옙占실뤄옙 update 占쏙옙 rendering 占싼댐옙.
# renderware占쏙옙占쏙옙占쏙옙 alpha sorting占쏙옙 占싫되곤옙 占쏙옙占쏙옙占실뤄옙 , object 占쏙옙占쏙옙占쏙옙 layer占쏙옙 占싱울옙占싹울옙 alpha sorting占쏙옙 占싼댐옙.
# 또한 PL entity를 생성 및 소멸의 interface를 제공하고 있으며, 생성/소멸 관리를 은폐시킬수 있으며,
# factory 방식으로 생성/소멸을 관리한다.
# PL entity를 추가/삭제 interface 함수를 사용함으로써, PL entity 객체 관리를 은폐시킬 수 있으며,
# stl ���� �迭 map�� ����Ѵ�.
#

class CNtlPLVisualManager(CNtlPLSceneManager):  #, public RWS::CEventHandler
    # protected:  (we are all consenting adults here)

    self.m_ActiveWorldType: "EActiveWorldType" = None

    # active
    self.m_bThreadLoad: "RwBool" = None

    # sorting占쏙옙 占쏙옙占쏙옙 container占쏙옙 占쌔븝옙占싼댐옙.
    self.m_pSortContainer: "CNtlPLAtomicSorterContainter" = None

    # FXAA deferred text: name tags / damage text collected during Render()
    # and drawn after the composite pass (sorted far -> near).
    list> m_listDeferredText
    # Dojo Data
    self.m_pDojoContainer: "CNtlPLDojoContainer" = None

    self.m_pRWWorldEntity: "CNtlPLDummyWorld" = None
    self.m_pWorldEntity: "CNtlPLWorldEntity" = None
    /** 占쌈듸옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싹깍옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙. */
    self.m_pSkyEntity: "CNtlPLSky" = None
    /** 占쌈듸옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싹깍옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙. */
    self.m_pFogEntity: "CNtlPLFog" = None
    /** 占쌈듸옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싹깍옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙. */
    self.m_pPlantEntity: "CNtlPLPlant" = None
    /** 占쌈듸옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싹깍옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙. */
    self.m_pWaterEntity: "CNtlPLWater" = None
    self.m_pPickingObj: "CNtlPicking" = None
    /** 占쏙옙占쏙옙占쏙옙 Picking **/
    self.m_pSoundListener: "CNtlPLEntity" = None
    /** Sound를 듣는 위치가 되는 리스너 객체 */

    MapRenderGroup = dict >
    self.m_mapInstanceGroup: "MapRenderGroup" = None
    /** instance占쏙옙 占쏙옙占쏙옙占싼댐옙. */
    self.m_mapUpdateGroup: "MapRenderGroup" = None
    /** update 占싹댐옙 entity占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙. */
    self.m_mapRenderGroup: "MapRenderGroup" = None
    /** rendering 占싹댐옙 entity占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙. */

    MapReservedUpdate = dict
    self.m_mapAddUpdate: "MapReservedUpdate" = None
    self.m_mapRemoveUpdate: "MapReservedUpdate" = None

    # distance filtering
    self.m_bDistFiter: "RwBool" = None
    /** object distance filtering on/off flag */
    self.m_fDistFilterTime: "RwReal" = None
    /** object distance filter time */
    self.m_fDistFilterDetectTime: "RwReal" = None
    /** object distance filter detecting time */
    self.m_pDistFiterGroup: "CNtlPLDistanceFilterGroup" = None
    /** object distance filter group */

    # auto delete call
    self.m_uiAutoDelAlarmFlags: "RwUInt32" = None

    # 占쏙옙占쏙옙 占쏙옙占싱억옙 Visible 占쌓쏙옙트占쏙옙
    dict m_mapRenderVisible

    # Culling Scheduling
    self.m_CullScheduler: "CNtlPLCullingScheduling" = None

    # protected:  (we are all consenting adults here)

    def RegisterInstanceGroup(self, uiClassType, pRenderGroup) -> None: ...

    def RegisterUpdateGroup(self, uiClassType, pRenderGroup) -> None: ...

    def RegisterRenderingGroup(self, uiRenderLayer, pRenderGroup) -> None: ...


    def GetRWWorldHeight(self, pWorldPos, fHeight, pNormal, fLineLen) -> "RwBool": ...

    def GetHeightFieldWorldHeight(self, pWorldPos, fHeight, pNormal, fLineLen) -> "RwBool": ...

    def GetRWTerrainHeight(self, pWorldPos, fHeight) -> "RwBool": ...

    def GetHeightFieldTerrainHeight(self, pWorldPos, fHeight) -> "RwBool": ...


    def UpdateDistanceFilter(self, fElapsed) -> None: ...

    def UpdateSound(self, fElapsed) -> None: ...

    def ProcReservedAdd(self) -> None: ...

    def ProcReservedRemove(self) -> None: ...

    def AddReservedUpdate(self, pEntity) -> None: ...

    def RemoveReservedUpdate(self, pEntity) -> None: ...

    # auto delete marking flag
    def MarkAutoDeleteFlag(self, eType) -> None: ...

    # protected:  (we are all consenting adults here)

    def AlarmAutoDelete(self, pEntity) -> None:
        pass

    # public:  (we are all consenting adults here)

    def FindInstanceGroup(self, uiClassType) -> "CNtlPLRenderGroup": ...

    def FindUpdateGroup(self, uiClassType) -> "CNtlPLRenderGroup": ...

    def FindRenderingGroup(self, uiRenderLayer) -> "CNtlPLRenderGroup": ...

    # public:  (we are all consenting adults here)

    #
    # Default constructor for Presentation visual manager
    #
    def __init__(self): ...

    #
    # Virtual destructor for Presentation vitual manager
    #
    def __del__(self): ...

    #
    # visual manager 占쏙옙체占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 호占쏙옙占싹댐옙 占쌉쇽옙.
    # \see Destroy
    def Create(self) -> "RwBool": ...

    #
    # visual manager 占쏙옙占쏙옙占실깍옙 占쏙옙占쏙옙 호占쏙옙占싹댐옙 占쌉쇽옙.
    # \see Create
    def Destroy(self) -> None: ...

    #
    # vitual manager update interface 占쌉쇽옙
    # \param fElapsed update delta time
    def Update(self, fElapsed) -> None: ...

    #
    # presentation scene manager update 占쏙옙占쏙옙 ui占쏙옙 entity占쏙옙 rendering 占싹깍옙 占쏙옙占쏙옙 占쌉쇽옙.
    # render ware占쏙옙 camera update占쏙옙占쏙옙 占쏙옙치占쏙옙 占싫된댐옙.
    # UI도 camera texture를 사용하므로, main scene camera와 update가 겹치면 안된다.
    #
    def UpdateBeforeCamera(self, fElapsed) -> None: ...

    #
    # vitual manager render interface 占쌉쇽옙
    def Render(self) -> None: ...
    def Render4RWWorld(self) -> None: ...

    # Renders name tags / damage text deferred after the composite pass so
    # post-process filters (FXAA) do not affect them.
    def RenderDeferredText(self) -> None: ...

    #
    # visual manager postrender 占쌉쇽옙.
    #
    def PostRender(self) -> None: ...

    #
    # presentation scene active on/off flag.
    #
    def SetThreadLoad(self, bThreadLoad) -> None: ...

    #
    # reset gui manager
    #
    def ResetGuiManager(self, iScreenWidth, iScreenHeight) -> None: ...

    #
    # PL entity 占쏙옙占쏙옙 interface 占쌉쇽옙.
    # \param pEntityName占쏙옙 entity name.
    # \param pPropertyName는 entity에 적용될 property name.
    # \return 占쏙옙占쏙옙占쏙옙 entity pointer
    # \see DeleteEntity
    def CreateEntity(self, eType, pKey, pParam=None) -> "CNtlPLEntity": ...

    #
    # PL entity 占쌀몌옙 interface 占쌉쇽옙.
    # \param pEntity占쏙옙 占쏙옙효占쏙옙 entity instance pointer.
    # \see CreateEntity
    def DeleteEntity(self, pEntity) -> None: ...

    #
    # PL entity占쏙옙 entity containter占쏙옙 add占싹댐옙 interface 占쌉쇽옙.
    # \param pEntity占쏙옙 占쏙옙효占쏙옙 entity instance pointer.
    # \return 占쏙옙占쏙옙占싹몌옙 TRUE, 占쏙옙占쏙옙占싹몌옙 FALSE
    # \see RemovePLEntity
    def AddPLEntity(self, pEntity) -> "RwBool": ...

    #
    # PL entity占쏙옙 entity containter占쏙옙占쏙옙 remove占싹댐옙 interface 占쌉쇽옙.
    # \param pEntity占쏙옙 占쏙옙효占쏙옙 entity instance pointer.
    # \see RemovePLEntity
    def RemovePLEntity(self, pEntity) -> None: ...

    #
    # entity占쏙옙 scene manager占쏙옙 update占쏙옙 add占싹댐옙 interface 占쌉쇽옙.
    # \param pEntity scene manager占쏙옙 add占쏙옙 entity pointer
    # \see RemoveUpdate
    #
    def AddUpdate(self, pEntity) -> None: ...

    #
    # entity占쏙옙 scene manager占쏙옙 update占쏙옙 remove占싹댐옙 interface 占쌉쇽옙.
    # \param pEntity scene manager占쏙옙 remove占쏙옙 entity pointer
    # \see AddUpdate
    #
    def RemoveUpdate(self, pEntity) -> None: ...

    #
    # entity占쏙옙 distance filtering manager占쏙옙 占쌩곤옙占싼댐옙.
    # \param pEntity distance filtering manager占쏙옙 add占쏙옙 entity pointer
    # \see RemoveDistanceFilter
    #
    def AddDistanceFilter(self, pEntity) -> None: ...

    #
    # entity占쏙옙 distance filtering manager占쏙옙 占쏙옙占쏙옙占싼댐옙.
    # \param pEntity distance filtering manager占쏙옙 remove占쏙옙 entity pointer
    # \see AddDistanceFilter
    #
    def RemoveDistanceFilter(self, pEntity) -> None: ...

    #
    # 占쏙옙占쏙옙 active 占실억옙 占쌍댐옙 world type(renderware world or height field占싸곤옙?)
    #
    def GetActiveWorldType(self) -> "EActiveWorldType": ...

    #
    # world 占쏙옙 占쌔븝옙 占실억옙 占쌍는곤옙?
    # \return ready is TRUE or FALSE
    #
    def IsWorldReady(self) -> "RwBool": ...

    #
    # world position占쏙옙 占쌔댐옙占싹댐옙 terrain占쏙옙 height占쏙옙 占쏙옙占싹댐옙 interface 占쌉쇽옙.
    # \return terrain height value占쏙옙 占쏙옙占쏙옙占싼댐옙.
    # \param pWorldPos world position占쏙옙 占쌔댐옙占싹댐옙 RwV3d pointer
    #
    def GetWorldHeight(self, pWorldPos, fHeight, pNormal, fLineLen=1000.0) -> "RwBool": ...

    #
    # world position占쏙옙 占쌔댐옙占싹댐옙 terrain 占쏙옙占쏙옙占쏙옙 占쌔댐옙占싹댐옙 height占쏙옙 占쏙옙占싹댐옙 interface 占쌉쇽옙.
    # \return terrain height value占쏙옙 占쏙옙占쏙옙占싼댐옙.
    # \param pWorldPos world position占쏙옙 占쌔댐옙占싹댐옙 RwV3d pointer
    #
    def GetTerrainHeight(self, pWorldPos, fHeight) -> "RwBool": ...


    #
    # world占쏙옙 pick占쏙옙 polygon占쏙옙 찾占승댐옙.
    # \return �浿�� polygon�� ��ǥ.
    #

    def PickWorld(self, iPosX, iPosY, sPickInfo, fPickTerrainLimit, fPickObjLimit) -> "RwBool": ...

    #RwBool PickWorld_Old(RwInt32 iPosX, RwInt32 iPosY, SWorldPickInfo& sPickInfo, RwReal fPickTerrainLimit, RwReal fPickObjLimit);
    def PickWorld_New(self, iPosX, iPosY, sPickInfo, fPickTerrainLimit, fPickObjLimit) -> "RwBool": ...

    def PickTerrian(self, vStartPos, vEndPos, sPickInfo) -> "RwBool": ...
    def PickTerrianAndWater(self, vStartPos, vEndPos, sPickInfo) -> "RwBool": ...

    #
    # camera �浹 �˻縦 �Ͽ�, ���ο� �浹 camera ��ġ�� ���Ѵ�.
    # \param1 pCameraPos 占쏙옙占쏙옙 camera占쏙옙 position
    # \param2 pCameraDir 占쏙옙占쏙옙 camera占쏙옙 direction
    # \param2 占쏙옙占싸울옙 camera占쏙옙 position
    #
    def GetCameraCollision(self, pCameraPos, pLookAt, fRadius, vNewPos) -> "RwBool": ...

    #
    # RpWorld pointer占쏙옙 占쏙옙占쏙옙占쏙옙 interface 占쌉쇽옙.
    #
    def GetWorldPtr(self) -> "RpWorld": ...

    # woody1019
    # 	RwBool CTChar2Poly(sNPE_COLLISION_PARAM& sNPECollisionParam);
    # 	RwBool CTLine2Sphere(RwLine* _pLine, sNPE_COLLISION_PARAM& sNPECollisionParam);

    #
    # visual manager占쏙옙 event handler
    # \param pMsg는 event가 발생할 경우 넘어오는 message.
    #virtual void HandleEvents(RWS::CMsg &pMsg);

    # Object占쏙옙 Fade 占쏙옙占쏙옙 占쌉쇽옙
    def SetDistanceFilter(self, bEnable) -> None: ...  #/< Object의 Fade기능을 끄거나 켠다. (Map Tool에서 사용)
    def GetDistanceFilterEnable(self) -> "RwBool":  #/< 占쏙옙占쏙옙 Fade On/Off 占쏙옙占승몌옙 占쏙옙환占싼댐옙.
        return m_bDistFiter

    #
    # world attribute
    # \return world占쏙옙 attribute value占쏙옙 占쏙옙占쏙옙占싼댐옙.
    # \see GetWorldNormalAttribute
    # \see GetWorldSpecialAttribute
    def GetWorldAttribute(self, vPos) -> "DWORD": ...

    #
    # world normal attribute
    # \return world占쏙옙 normal attribute value占쏙옙 占쏙옙占쏙옙占싼댐옙.
    # \see GetWorldSpecialAttribute
    def GetWorldNormalAttribute(self, vPos) -> "DWORD": ...

    #
    # world special attribute(占싹반속쇽옙 占쏙옙 특占쏙옙占쌈쇽옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙)
    # \return world占쏙옙 special attribute value占쏙옙 占쏙옙占쏙옙占싼댐옙.
    # \see GetWorldNormalAttribute
    def GetWorldSpecialAttribute(self, vPos) -> "DWORD": ...

    #
    # world material attribute
    # \return world占쏙옙 material attribute value占쏙옙 占쏙옙占쏙옙占싼댐옙.
    def GetWorldMaterialAttribute(self, vPos) -> "BYTE": ...

    #
    # �Ϲ������� world�� normal attribute�� üũ�Ͽ� ���� ��쿡�� ����Ѵ�.
    # \return world占쏙옙 water 占쏙옙占쏙옙.
    def GetWorldWaterHeight(self, vPos) -> "RwReal": ...

    #
    # 占쏙옙占쏙옙 占쏙옙치占쏙옙 Bloom effect power factor占쏙옙 占쏙옙占쌔온댐옙.
    # \return if TRUE 占싱몌옙 占쏙옙占쏙옙 占쏙옙효占싹곤옙, FALSE占싱몌옙 占쏙옙효占쏙옙占쏙옙 占십댐옙.
    def GetActiveBloomFactor(self) -> "RwReal": ...

    def SetActiveSky(self, _pNtlPLSky) -> "VOID":
        m_pSkyEntity = _pNtlPLSky

    def GetDojoContainer(self) -> "CNtlPLDojoContainer":
        return m_pDojoContainer

    def GetRwWorld(self) -> "CNtlPLDummyWorld":
        return m_pRWWorldEntity
    def GetWorld(self) -> "CNtlPLWorldEntity":
        return m_pWorldEntity
    def GetSky(self) -> "CNtlPLSky":
        return m_pSkyEntity
    def GetFog(self) -> "CNtlPLFog":
        return m_pFogEntity
    def GetPlant(self) -> "CNtlPLPlant":
        return m_pPlantEntity
    def GetWater(self) -> "CNtlPLWater":
        return m_pWaterEntity
    def GetPickingObject(self) -> "CNtlPicking":
        return m_pPickingObj

    def GetAvailablePos(self, _CurPos) -> "RwBool": ...

    def SetWorldPVSActivation(self, _Flag) -> "VOID": ...

    def GetWorldTerrainRotate(self, pmatOut, pvPos, bPosHeightChange, fLineLen=1000.0) -> "RwBool": ...

    def SetSoundListener(self, pEntity) -> "VOID": ...

    def GetWorldShadowColor(self, vPos, pOutColor) -> "RwBool": ...

    def GetWorldLightColor(self, vPos, pOutColor, bCalcShadow) -> "RwBool": ...

    def SetEntityVisible(self, eType, bVisible) -> None: ...  #/< 占쏙옙占쏙옙占쏙옙占싱억옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 On/Off 占싼댐옙. (占쌓쏙옙트占쏙옙)

    def SetVisiblePlanet(self, bVisible) -> None: ...

    def RunableRainBloomLight(self, fBloomShaderFadeInTime, fBloomShaderFadeOutTime) -> None: ...

    def RunableRainSkyLight(self, fSkyFadeInTime, fSkyFadeOutTime) -> None: ...

# #endif
