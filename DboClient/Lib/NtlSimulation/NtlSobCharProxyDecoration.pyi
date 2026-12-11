# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharProxyDecoration.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharProxyDecoration.h` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobCharDecorationProxy.h
# Author		: agebreak
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object attribute base class
#
# Desc         : 캐릭터의 이펙트, 그림자등의 데코레이션 관련 클래스
#

# pragma once: Python only imports a module once, so this is now a feature

CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlPLPlayerName = object  # forward declaration (python: "what is a forward declaration")
CNtlPLDecal = object  # forward declaration (python: "what is a forward declaration")
CNtlPLItem = object  # forward declaration (python: "what is a forward declaration")
CNtlPLCameraRenderTexture = object  # forward declaration (python: "what is a forward declaration")
CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")
CDBODirectorIndicate = object  # forward declaration (python: "what is a forward declaration")
CNtlSobCharDecorationProxy = object  # forward declaration (python: "what is a forward declaration")
CNtlInstanceEffect = object  # forward declaration (python: "what is a forward declaration")
CNtlSobCharProxyTransform = object  # forward declaration (python: "what is a forward declaration")
CNtlShareTargetMark = object  # forward declaration (python: "what is a forward declaration")

sEmblemFactor = object  # forward declaration (python: "what is a forward declaration")

#/ 캐릭터의 이펙트, 그림자등의 데코레이션 관련 클래스
class CNtlSobCharDecorationProxy:
    # public:  (we are all consenting adults here)

    self.m_bShadowCreate: "RwBool" = None
    /** shadow을 생성 on/off flag 특정 character shadow 생성을 제어*/
    self.m_bShadowRender: "RwBool" = None
    /** shadow rendering on/off flag */

    # private:  (we are all consenting adults here)

    self.m_pSobObj: "CNtlSob" = None
    self.m_pPLCharacter: "CNtlPLCharacter" = None
    /** character resource */

    # RwBool						m_bNameVisible;
    self.m_fNameHeightOffset: "RwReal" = None
    /** name height offset */
    self.m_vNamePos: "RwV3d" = None
    /** name position */
    self.m_fDefShadowScale: "RwReal" = None
    /** shadow scale */
    self.m_fTransShadowScale: "RwReal" = None
    /** shadow scale */
    self.m_bResLoaded: "RwBool" = None
    self.m_bResLoadComplete: "RwBool" = None
    self.m_nPrevSectorIdx: "RwInt32" = None  # 이전의 월드 섹터 인덱스 (그림자 판별에 사용)

    self.m_pShadowDecal: "CNtlPLDecal" = None
    /** shadow decal */
    self.m_pPlayerName: "CNtlPLPlayerName" = None
    /** presentation player name entity */
    self.m_pTargetMark: "CNtlPLEntity" = None
    /** character target mark */
    self.m_pTargetMark02: "CNtlPLEntity" = None  # 데칼 타겟 마크
    self.m_pAttackMark: "CNtlPLEntity" = None
    /** character attack mark */
    self.m_pAttackMark02: "CNtlPLEntity" = None  # 데칼 어택 마크
    self.m_pQuestMark: "CNtlPLEntity" = None
    /** character quest mark */
    self.m_pTenkaichiMark: "CNtlPLEntity" = None  #/< 천하제일 무도회 칭호 마킹 이펙트
    self.m_pTargetMarkingMark: "CNtlPLEntity" = None  #/ 타겟 마킹 마크 (메가 도동파)
    self.m_pDBODirectorIndicate: "CDBODirectorIndicate" = None
    /** TMQ/Quest Directore Indicate */
    self.m_pEmblemFactor: "sEmblemFactor" = None
    /** Emblem 구성 요소 */
    self.m_pShareTargetMark: "CNtlShareTargetMark" = None  #/< 공유 타겟 마크 관리 객체

    list m_vecRPBonusEffect  #/< 생성된 RPBonus용 이펙트를 저장하기 위한 벡터

    self.m_pProxyTransform: "CNtlSobCharProxyTransform" = None  #/< 변신 관련 프록시 객체

    self.m_pTitleEffect: "CNtlPLEntity" = None
    self.m_pGuardEffect: "CNtlPLEntity" = None
    self.m_pRpChargeEffect: "CNtlPLEntity" = None
    self.m_pRpChargeGroundEffect: "CNtlPLEntity" = None
    self.m_pRpGuardGroundEffect: "CNtlPLEntity" = None
    self.m_pRpChargePostGroundKey: "RwChar" = None  #/< tw: floor effect left where the charge ended
    self.m_pRpGuardPostGroundKey: "RwChar" = None  #/< tw: floor effect left where the guard ended

    self.bCreatePlayTitle: "bool" = None
    self.m_pDBSMark: "CNtlPLEntity" = None  #/< dragonball scramble mark under the feet
    self.m_byDBSMarkType: "RwUInt8" = None  #/< eDBS_MARK_TYPE of m_pDBSMark
    self.pchBone = [None] * 255  # was char[255]
    self.pchEffect = [None] * 255  # was char[255]

    # protected:  (we are all consenting adults here)

    #
    # shadow decal 생성
    def CreatePLShadowDecal(self) -> None: ...
    def DeletePLShadowDecal(self) -> None: ...
    def ChangePLShadowDecal(self) -> None: ...  # 그림자 색상을 변경한다.

    #
    # Player Name
    def CreatePLPlayerName(self) -> None: ...
    def DeletePLPlayerName(self) -> None: ...

    #
    # player title effect
    def CreatePLPlayerTitle(self, pEffectKey, pBoneKey) -> None: ...
    def DeletePLPlayerTitle(self) -> None: ...

    #
    # character attack mark
    def CreatePLAttackMark(self) -> None: ...
    def DeletePLAttackMark(self) -> None: ...


    # character target mark
    def CreatePLTargetMark(self) -> None: ...
    def DeletePLTargetMark(self) -> None: ...
    def IsNotCreateDecalMark(self) -> "RwBool": ...  #/< 타겟 마크중 바닥 데칼을 표시하지 않는 객첵인지 확인

    #
    # character quest mark
    def CreatePLQuestMark(self, pKey) -> None: ...
    def DeletePLQuestMark(self) -> None: ...

    #/ 공유 타겟 마크
    def CreateShareTargetMark(self, bySlot, type) -> None: ...
    def DeleteShareTargetMark(self) -> None: ...

    # 천하제일 무도회 칭호 이벤트
    def CreateTenkaichiMark(self, byType) -> None: ...
    def DeleteTenkaichiMark(self) -> None: ...

    # 타겟 마킹 이벤트 (메가 도동파)
    def CreateTargetMarkingMark(self) -> None: ...
    def DeleteTargetMarkingMark(self) -> None: ...

    # dragonball scramble participant mark
    def UpdateDBSMark(self) -> None: ...
    def DeleteDBSMark(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetData(self, pSobObj, pPLCharacter) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    #-------------------------------------------------------------------------------
    # event handler
    #-------------------------------------------------------------------------------
    # public:  (we are all consenting adults here)

    def SobFaintingEventHandler(self, pMsg) -> None: ...
    def SobStateTanslation(self, pMsg) -> None: ...
    def SobTargetSelectEventHandler(self, pMsg) -> None: ...
    def SobAttackSelectEventHandler(self, pMsg) -> None: ...
    def SobTargetSelectReleaseEventHandler(self, pMsg) -> None: ...
    def SobAttackMarkReleaseEventHandler(self, pMsg) -> None: ...
    def SobQuestMark(self, pMsg) -> None: ...
    def SobDirectionNfy(self, pMsg) -> None: ...
    def SobShareTargetSelectHandler(self, pMsg) -> None: ...  #/< 공유 타겟 마크 설정 이벤트 처리
    def SobShareTargetReleaseHandler(self, pMsg) -> None: ...  #/< 공유 타겟 마크 해제 이벤트 처리
    def SobTenkaichiMarkingHandler(self, pMsg) -> None: ...  #/< 천하제일 무도회 칭호 이벤트 처리

    def SobTitleEffectHandler(self, pMsg) -> None: ...

    def AddWorld(self) -> None: ...
    def RemoveWorld(self) -> None: ...

    def SetAlpha(self, byAlpha) -> None: ...
    def SetColor(self, byRed, byGreen, byBlue) -> None: ...
    def SetVisible(self, bEnable) -> None: ...
    def SetScale(self, fScale) -> None: ...
    def SetShadowOnOff(self, bOnOff) -> None: ...
    def EnablePlayerNameVisible(self, bVisible) -> None: ...

    def CreateWeightElapsedController(self, fLifeTime, fWeightValue) -> None: ...
    def DeleteWeightElapsedController(self) -> None: ...

    def DetachConvertClassEquipItem(self) -> None: ...
    def AttachConvertClassEquipItem(self, pPLCharacter) -> None: ...

    def SetNameColor(self, pwcName, nameColor, pwcGuildName, guildColor, pwcTitleName, titlecolor) -> None: ...

    def SetNickNameColor(self, pwcNickName, nickNameColor) -> None: ...
    def GetPLPlayerName(self) -> "CNtlPLPlayerName": ...

    def UpdatePlayerNamePosition(self, vPos, fNewHeight=0.0) -> None: ...

    def GetEmblemFactor(self) -> "sEmblemFactor": ...
    def SetEmblemFactor(self, byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor) -> None: ...

    def ResourceLoadComplete(self, bVisible) -> None: ...

    # Director Indicate
    def CreateDirectorIndicate(self) -> None: ...
    def DeleteDirectorIndicate(self) -> None: ...

    # Rp Bonus Skill
    def AttachRPBonusEffect(self) -> "RwBool": ...  #/< RP Bonus Effect를 생성한다.
    def DetachRPBonusEffect(self) -> "RwBool": ...  #/< RP Bonus Effect를 제거한다.

    # Guard Skill
    def CreateGuardEffect(self, pKey) -> None: ...
    def DeleteGuardEffect(self, bPostEffect=False) -> None: ...  # bPostEffect: the guard ended, leave its floor effect (tw)

    # rp charging Skill
    def CreateRpChargeEffect(self, pKey) -> None: ...
    def DeleteRpChargeEffect(self, bPostEffect=False) -> None: ...  # bPostEffect: the charge ended, leave its floor effect (tw)

    def CreateAttachedGroundEffect(self, pKey, pPurpleKey, pRedKey, ppPostKey) -> "CNtlPLEntity": ...
    def CreatePostGroundEffect(self, pKey) -> None: ...

    # Transform
    def SobChangeAdult(self, pPLCharacter) -> None: ...  #/< UI Model이 체인지 되었을때
    def GetProxyTransform(self) -> "CNtlSobCharProxyTransform":
        return m_pProxyTransform
