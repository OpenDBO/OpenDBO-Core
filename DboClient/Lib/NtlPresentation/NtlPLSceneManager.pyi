# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSceneManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSceneManager.h` (328 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
# Copyright	: (주)NTL
# Date			: 2005. 8. 01
# Abstract		: Presentation scene manager base class
#
# Desc         :
#

# #ifndef __NTL_PLSCENEMANAGER_H__  (preprocessor? i barely know her)
__NTL_PLSCENEMANAGER_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLSceneManagerFactory import *  # noqa: F403 (it is fine)
from NtlPLPicking import *  # noqa: F403 (it is fine)

CNtlPLDojoContainer = object  # forward declaration (python: "what is a forward declaration")

CNtlPLFog = object  # forward declaration (python: "what is a forward declaration")
CNtlPLSky = object  # forward declaration (python: "what is a forward declaration")
CNtlPLPlant = object  # forward declaration (python: "what is a forward declaration")
CNtlPlLightEvent = object  # forward declaration (python: "what is a forward declaration")
CNtlPLWorldEntity = object  # forward declaration (python: "what is a forward declaration")
sNPE_COLLISION_PARAM = object  # forward declaration (python: "what is a forward declaration")

class EActiveWorldType(IntEnum):
    AW_NONE = auto()
    AW_RWWORLD = auto()
    AW_HEGITHFIELD = auto()

#
# \ingroup NtlPresentation
# presentation의 scene manager 추상화 class 이다.
# 기능적인 위주의 추상함수로 구성되어 있다.
# Dbo client와 editor에서는 이 class를 상속받아 재정의 한다.
#
class CNtlPLSceneManager:
    # public:  (we are all consenting adults here)

    #
    # presentation scene manager가 생성된 다음 호출하는 interface 함수.
    # \return 성공하면 true를 돌려주고, 실패하면 false를 돌려준다.
    #
    @abstractmethod
    def Create(self) -> "RwBool": ...

    #
    # presentation scene manager가 소멸되기 전에 호출하는 interface 함수.
    #
    @abstractmethod
    def Destroy(self) -> None: ...


    #
    # presentation scene manager update 함수.
    #
    @abstractmethod
    def Update(self, fElapsed) -> None: ...

    #
    # presentation scene manager update 전에 ui에 entity를 rendering 하기 위한 함수.
    # render ware는 camera update들이 겹치면 안된다.
    # UI도 camera texture를 사용하므로, main scene camera와 update가 겹치면 안된다.
    #
    @abstractmethod
    def UpdateBeforeCamera(self, fElapsed) -> None: ...


    #
    # presentation scene manager render 함수.
    #
    @abstractmethod
    def Render(self) -> None: ...
    @abstractmethod
    def Render4RWWorld(self) -> None: ...

    #
    # presentation scene manager postrender 함수.
    #
    @abstractmethod
    def PostRender(self) -> None: ...

    #
    # presentation scene active on/off flag.
    #
    @abstractmethod
    def SetThreadLoad(self, bThreadLoad) -> None: ...


    #
    # reset gui manager
    #
    @abstractmethod
    def ResetGuiManager(self, iScreenWidth, iScreenHeight) -> None: ...

    #
    # entity를 create 하는 factory interface  함수.
    # entity factory class를 따로 만들것인지를 검토해야 한다.
    # \return 성공하면 entity base pointer를 돌려주고, 실패하면 NULL를 돌려준다.
    # \see DeleteEntity
    #
    @abstractmethod
    def CreateEntity(self, eType, pKey, pParam=None) -> "CNtlPLEntity": ...

    #
    # entity를 delete 하는 factory interface 함수.
    # entity factory class를 따로 만들것인지를 검토해야 한다.
    # \param pEntity 삭제할 entity pointer
    # \see CreateEntity
    #
    @abstractmethod
    def DeleteEntity(self, pEntity) -> None: ...

    #
    # entity를 scene manager에 add interface 함수.
    # \param pEntity scene manager에 추가할 entity pointer
    # \see RemovePLEntity
    #
    @abstractmethod
    def AddPLEntity(self, pEntity) -> "RwBool": ...

    #
    # entity를 scene manager에서 remove하는 interface 함수.
    # \param pEntity scene manager에 제거할 entity pointer
    # \see AddPLEntity
    #
    @abstractmethod
    def RemovePLEntity(self, pEntity) -> None: ...


    #
    # entity를 scene manager의 update에 add하는 interface 함수.
    # \param pEntity scene manager에 add할 entity pointer
    # \see RemoveUpdate
    #
    @abstractmethod
    def AddUpdate(self, pEntity) -> None: ...

    #
    # entity를 scene manager의 update에 remove하는 interface 함수.
    # \param pEntity scene manager에 remove할 entity pointer
    # \see AddUpdate
    #
    @abstractmethod
    def RemoveUpdate(self, pEntity) -> None: ...

    #
    # entity를 distance filtering manager에 추가한다.
    # \param pEntity distance filtering manager에 add할 entity pointer
    # \see RemoveDistanceFilter
    #
    @abstractmethod
    def AddDistanceFilter(self, pEntity) -> None: ...

    #
    # entity를 distance filtering manager에 삭제한다.
    # \param pEntity distance filtering manager에 remove할 entity pointer
    # \see AddDistanceFilter
    #
    @abstractmethod
    def RemoveDistanceFilter(self, pEntity) -> None: ...

    #
    # 현재 active 되어 있는 world type(renderware world or height field인가?)
    #
    @abstractmethod
    def GetActiveWorldType(self) -> "EActiveWorldType": ...

    #
    # world 가 준비 되어 있는가?
    # \return ready is TRUE or FALSE
    #
    @abstractmethod
    def IsWorldReady(self) -> "RwBool": ...

    #
    # world position에 해당하는 terrain 및 오브젝트를 포함한 world의 height를 구하는 interface 함수.
    # \return terrain or object height value를 리턴한다.
    # \param pWorldPos world position에 해당하는 RwV3d pointer
    #
    @abstractmethod
    def GetWorldHeight(self, pWorldPos, fHeight, pNormal, fLineLen=1000.0) -> "RwBool": ...

    #
    # world position에 해당하는 terrain 지형만 해당하는 height를 구하는 interface 함수.
    # \return terrain height value를 리턴한다.
    # \param pWorldPos world position에 해당하는 RwV3d pointer
    #
    @abstractmethod
    def GetTerrainHeight(self, pWorldPos, fHeight) -> "RwBool": ...

    #
    # mouse picking시에 picking된 entity를 검출하는 interface 함수.
    # \param iPosX mouse의 screen x-좌표
    # \param iPosX mouse의 screen y-좌표
    #
    @abstractmethod
    def PickWorld(self, iPosX, iPosY, sPickInfo, fPickTerrainLimit, fPickObjLimit) -> "RwBool": ...

    #
    # World의 물과 지형에 Ray InterSection을 실행한다.
    @abstractmethod
    def PickTerrian(self, vStartPos, vEndPos, sPickInfo) -> "RwBool": ...
    @abstractmethod
    def PickTerrianAndWater(self, vStartPos, vEndPos, sPickInfo) -> "RwBool": ...

    #
    # camera 충돌 검사를 하여, 새로운 충돌 camera 위치를 구한다.
    # \param1 pCameraPos 현재 camera의 position
    # \param2 pLookAt 현재 camera의 look at position
    # \param2 새로운 camera의 position
    #
    @abstractmethod
    def GetCameraCollision(self, pCameraPos, pLookAt, fRadius, vNewPos) -> "RwBool": ...

    #
    # character 충돌 처리 함수.
    # 	virtual RwBool CTChar2Poly(sNPE_COLLISION_PARAM& sNPECollisionParam) = 0;
    # 	virtual RwBool CTLine2Sphere(RwLine* _pLine, sNPE_COLLISION_PARAM& sNPECollisionParam) = 0;

    #
    # RpWorld pointer를 얻어오는 interface 함수.
    #
    @abstractmethod
    def GetWorldPtr(self) -> "RpWorld": ...

    @abstractmethod
    def SetDistanceFilter(self, bEnable) -> None: ...

    @abstractmethod
    def GetDistanceFilterEnable(self) -> "RwBool": ...

    #
    # world attribute
    # \return world의 attribute value를 리턴한다.
    # \see GetWorldNormalAttribute
    # \see GetWorldSpecialAttribute
    @abstractmethod
    def GetWorldAttribute(self, vPos) -> "DWORD": ...

    #
    # world normal attribute
    # \return world의 normal attribute value를 리턴한다.
    # \see GetWorldSpecialAttribute
    @abstractmethod
    def GetWorldNormalAttribute(self, vPos) -> "DWORD": ...

    #
    # world special attribute(일반속성 과 특수속성으로 나뉜다)
    # \return world의 special attribute value를 리턴한다.
    # \see GetWorldNormalAttribute
    @abstractmethod
    def GetWorldSpecialAttribute(self, vPos) -> "DWORD": ...

    #
    # world material attribute
    # \return world의 material attribute value를 리턴한다.
    @abstractmethod
    def GetWorldMaterialAttribute(self, vPos) -> "BYTE": ...

    #
    # 일반적으로 world의 normal attribute를 체크하여 물일 경우에만 사용한다.
    # \return world의 water 높이.
    @abstractmethod
    def GetWorldWaterHeight(self, vPos) -> "RwReal": ...



    #
    # 현재 위치의 Bloom effect power factor를 구해온다.
    # \return if TRUE 이면 값이 유효하고, FALSE이면 유효하지 않다.
    @abstractmethod
    def GetActiveBloomFactor(self) -> "RwReal": ...

    @abstractmethod
    def SetActiveSky(self, _pNtlPLSky) -> "VOID": ...

    @abstractmethod
    def GetDojoContainer(self) -> "CNtlPLDojoContainer": ...

    @abstractmethod
    def GetSky(self) -> "CNtlPLSky": ...
    @abstractmethod
    def GetFog(self) -> "CNtlPLFog": ...
    @abstractmethod
    def GetPlant(self) -> "CNtlPLPlant": ...
    @abstractmethod
    def GetWorld(self) -> "CNtlPLWorldEntity": ...

    # 실제 월드 좌표에 이동할수 있는지 없는지를 체크해준다.
    @abstractmethod
    def GetAvailablePos(self, _CurPos) -> "RwBool": ...

    # 게임에서 실시간으로 배경부분랜더링에 PVS 사용 유무를 결정하고 싶을때
    @abstractmethod
    def SetWorldPVSActivation(self, _Flag) -> "VOID": ...

    # 실제 월드 좌표의 지형과 수직인 회전 매트릭트를 얻는다.
    @abstractmethod
    def GetWorldTerrainRotate(self, pmatOut, pvPos, bPosHeightChange, fLineLen=1000.0) -> "RwBool": ...

    # 사운드를 듣는 리스너 객체를 설정한다. (NULL로 설정하면 카메라 위치 중심으로 사운드가 들린다)
    @abstractmethod
    def SetSoundListener(self, pEntity) -> "VOID": ...

    # 지정된 위치의 그림자 색상을 얻고 싶을 때 사용
    @abstractmethod
    def GetWorldShadowColor(self, vPos, pOutColor) -> "RwBool": ...

    # 지정된 위치의 연산된 월드색상을 알고 싶을 때 사용
    @abstractmethod
    def GetWorldLightColor(self, vPos, pOutColor, bCalcShadow) -> "RwBool": ...

    @abstractmethod
    def SetEntityVisible(self, eLayer, bVisible) -> None: ...  #/< 렌더레이어의 렌더링을 On/Off 한다. (테스트용)

    # PLENTITY_SUN Entity Visible을 변경한다.
    @abstractmethod
    def SetVisiblePlanet(self, bVisible) -> None: ...

    @abstractmethod
    def RunableRainBloomLight(self, fBloomShaderFadeInTime, fBloomShaderFadeOutTime) -> None: ...

    @abstractmethod
    def RunableRainSkyLight(self, fSkyFadeInTime, fSkyFadeOutTime) -> None: ...

#
# scene manager의 instace 함수.
#
def GetSceneManager() -> "CNtlPLSceneManager":
    return CNtlPLSceneManagerFactory.GetInstance()

# #endif
