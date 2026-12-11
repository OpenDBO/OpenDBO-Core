# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharProxyTransform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharProxyTransform.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSLEvent import *  # noqa: F403 (it is fine)

RWS = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlPLItem = object  # forward declaration (python: "what is a forward declaration")
CNtlInstanceEffect = object  # forward declaration (python: "what is a forward declaration")
CNtlSobProxySystemEffect = object  # forward declaration (python: "what is a forward declaration")
SEquipItem = object  # forward declaration (python: "what is a forward declaration")



#
# \ingroup NtlSimulation
# \brief 변신관련 비쥬얼을 처리하는 클래스
#
# \date 2008-10-07
# \author agebreak
class CNtlSobCharProxyTransform(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pActor, pPLCharacter): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...
    def Destory(self) -> None: ...

    def SetActor(self, pActor, pPLCharacter) -> None: ...  #/< 캐릭터를 설정한다. (포인터가 변경된 경우)
    def PostChangeAdult(self) -> None: ...  #/< 어른/아이로 변경후 호출되는 함수
    def IsTransform(self) -> "RwBool":  #/< 변신했는지 여부를 반환한다.
        return m_bIsTransform

    # 월드 진입/삭제시의 이벤트 함수
    def AddWorld(self) -> None: ...
    def RemoveWorld(self) -> None: ...

    # protected:  (we are all consenting adults here)
    # Event
    def EventSobTransform(self, pData) -> None: ...  #/< 변신 이벤트 처리
    def EventSobSkillAction(self, pMsg) -> None: ...  #/< 스킬 사용 이벤트를 처리한다.
    def EventSobChangeAdult(self, pMsg) -> None: ...  #/< 성인으로 변신을 처리한다.

    # Transform
    def OnTransform_SuperSaiyan(self, bTransform) -> None: ...  #/< 초사이어인 변신 처리
    def OnTransform_KaiOuKen(self, bTransform, byLevel) -> None: ...  #/< 계왕권 변신 처리
    def OnTransform_BigNamek(self, bTransform) -> None: ...  #/< 거대 나메크 변신 처리
    def OnTransform_PureMajin(self, bTransform) -> None: ...  #/< 순수 마인 변신 처리
    def OnTransform_Mob(self, tblIdx) -> None: ...  #/< 몹 변신 처리
    def OnTransform_Candy(self, bTransform) -> None: ...  #/< 캔디 스킬 변신 처리
    def OnTransform_RollingAttack(self, bTransform) -> None: ...  #/< rolling attack ball transformation
    def DetachEffect(self) -> None: ...  #/< 변신시의 부착 이펙트 해제

    def OnTransform_CinematicScale(self, fScale, fTime) -> None: ...

    # Super Saiyan
    def AttachEffectSuperSaiyan(self, pPLCharacter) -> None: ...  #/< 초사이어인 이펙트 부착
    def GetTransformItem(self) -> "CNtlPLItem": ...  #/< 초사이어인 변신 아이템을 반환한다.

    # 계왕권
    def AttachEffectKaiouKen(self, pPLCharacter, byLevel) -> None: ...  #/< 계왕권 이펙트 생성

    # 거대 나멕
    def DetachWeapon(self) -> None: ...  #/< 원래 장착하고 있는 무기를 해제한다.
    def AttachWeapon(self) -> None: ...  #/< 원래 장착하고 있던 무기를 장착한다.
    def ChangeWeapon(self, pMsg) -> None: ...  #/< 변신 상태에서 무기를 변경하였을때

    # 순수 마인
    def CreatePureMajinModel(self) -> "CNtlPLCharacter": ...  #/< 순수 마인 모델을 생성하고 반환한다.

    # 캔디 변신
    def CreateCandyModel(self) -> "CNtlPLCharacter": ...  #/< 캔디 모델을 생성하고 반환한다.

    # rolling attack
    def CreateRollingAttackModel(self) -> "CNtlPLCharacter": ...  #/< creates the ball model (kept until the actor is deleted)

    # protected:  (we are all consenting adults here)
    self.m_pActor: "CNtlSobActor" = None  #/< Actor 객체
    self.m_pPLCharacter: "CNtlPLCharacter" = None  #/< Actor의 PLEntity
    self.m_transFormData: "SNtlEventTransform" = None  #/< 변신 정보 구조체
    self.m_pPLCharacterUI: "CNtlPLCharacter" = None  #/< UI에 표현되는 캐릭터 (아바타만 사용)
    self.m_pPLCharacterUI_Dogi: "CNtlPLCharacter" = None  #/< Dogi UI에 표현되는 캐릭터 (아바타만 사용)
    self.m_bIsTransform: "RwBool" = None  #/< 변신했는지 여부 플래그
    self.m_uiTransformId: "RwUInt32" = None  #/< 무엇으로 변신했는지의 ID
    self.m_bReadyTransform: "RwBool" = None  #/< 변신 스킬을 사용했다
    self.m_bScheduleLoadingCheck: "RwBool" = None  #/< 스케쥴 로딩 체크 플래그
    self.m_byTransformLevel: "BYTE" = None  #/< 변신 레벨
    list m_vecEffect  #/< 변신시의 이펙트

    # 초사이야인
    self.m_pItemTransform: "CNtlPLItem" = None  #/< 초사이야인 변신시의 헤어
    self.m_pItemTransformUI: "CNtlPLItem" = None  #/< UI용 아이템
    self.m_pItemTransformUI_Dogi: "CNtlPLItem" = None  #/< Dogi UI용 아이템
    self.m_pFaceTransform: "RwTexture" = None  #/< 초사이야인 변신 얼굴 텍스쳐
    self.m_pSystemEffectColor = [None] * 2  # was CNtlSobProxySystemEffect[2]  #/< 초사이어인 변신시 Effect Color 컨트롤러

    # 계왕권
    self.m_pKaiOuKenColor = [None] * 2  # was CNtlSobProxySystemEffect[2]  #/< 계왕권 변신시 컬러 컨트롤러

    # 거대 나멕
    self.m_pItemOrgWeapon: "SEquipItem" = None  #/< 나메크 변신시에 원래 차고 있던 무기
    self.m_pItemOrgSubWeapon: "SEquipItem" = None  #/< 나메크 변신시에 원래 차고 있던 서브 웨폰
    self.m_fOrgAttackRange: "RwReal" = None  #/< 변신전의 원래 공격 범위

    # 순수 마인
    self.m_pMajinOrgModel: "CNtlPLCharacter" = None  #/< 원래 마인 모델
    self.m_pMajinOrgModelUI: "CNtlPLCharacter" = None  #/< UI용 원래 마인 모델
    self.m_pMajinOrgModelUI_Dogi: "CNtlPLCharacter" = None  #/< Dogi UI용 원래 마인 모델
    self.m_pMajinPureModel: "CNtlPLCharacter" = None  #/< 변신한 순수 마인 모델
    self.m_pMajinPureModelUI: "CNtlPLCharacter" = None  #/< UI용 순수 마인 모델
    self.m_pMajinPureModelUI_Dogi: "CNtlPLCharacter" = None  #/< Dogi UI용 순수 마인 모델

    # 캔디 변신
    self.m_pCandyOrgModel: "CNtlPLCharacter" = None  #/< 캔디로 변신하기전 원래 모델
    self.m_pCandyOrgModelUI: "CNtlPLCharacter" = None  #/< UI용 원래 모델
    self.m_pCandyOrgModelUI_Dogi: "CNtlPLCharacter" = None  #/< Dogi UI용 원래 모델
    self.m_pCandyModel: "CNtlPLCharacter" = None  #/< 캔디 변신 모델
    self.m_pCandyModelUI: "CNtlPLCharacter" = None  #/< UI용 캔디 모델
    self.m_pCandyModelUI_Dogi: "CNtlPLCharacter" = None  #/< Dogi UI용 캔디 모델

    # rolling attack
    self.m_pRollingOrgModel: "CNtlPLCharacter" = None  #/< model before turning into the ball, NULL when not a ball
    self.m_pRollingModel: "CNtlPLCharacter" = None  #/< ball model
