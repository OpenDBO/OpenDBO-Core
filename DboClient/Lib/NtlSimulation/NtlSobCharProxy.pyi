# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharProxy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharProxy.h` (451 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobAtt.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 30
# Abstract		: Simulation object attribute base class
#
# Desc         :
#


# #ifndef __NTL_SOBCHAR_PROXY_H__  (preprocessor? i barely know her)
__NTL_SOBCHAR_PROXY_H__ = True

# Core
from NtlMath import *  # noqa: F403 (it is fine)

# shared
from NtlItem import *  # noqa: F403 (it is fine)

# SL
from NtlSobProxy import *  # noqa: F403 (it is fine)

CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlPLPlayerName = object  # forward declaration (python: "what is a forward declaration")
CNtlPLDecal = object  # forward declaration (python: "what is a forward declaration")
CNtlPLItem = object  # forward declaration (python: "what is a forward declaration")
CNtlPLObject = object  # forward declaration (python: "what is a forward declaration")
CNtlPLCameraRenderTexture = object  # forward declaration (python: "what is a forward declaration")
CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")
CDBODirectorIndicate = object  # forward declaration (python: "what is a forward declaration")
CNtlSobCharDecorationProxy = object  # forward declaration (python: "what is a forward declaration")
CNtlSobCharEquipProxy = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
SEquipItem = object  # forward declaration (python: "what is a forward declaration")

class CNtlSubWeaponController:
    # public:  (we are all consenting adults here)

    class SLOT_SUBWEAPON_STATE(IntEnum):
        SSWS_NONE = auto()
        SSWS_IDLE = auto()
        SSWS_MOVE = auto()
        SSWS_ATTACK = auto()

    self.m_pActor: "CNtlSobActor" = None
    self.m_pPLCharacter: "CNtlPLCharacter" = None
    self.m_pPLItem: "CNtlPLItem" = None
    self.m_pMatSubWeaponBone: "RwMatrix" = None
    self.m_matWorld: "RwMatrix" = None

    self.m_bResLoaded: "RwBool" = None
    self.m_bResLoadComplete: "RwBool" = None
    self.m_bySWState: "RwUInt8" = None
    /** sub weapon state */

    # private:  (we are all consenting adults here)

    def UpdateCreate(self, fElapsed) -> None: ...
    def UpdateIdle(self, fElapsed) -> None: ...
    def UpdateMove(self, fElapsed) -> None: ...
    def UpdateAttack(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetData(self, pActor, pPLCharacter, pPLItem, bResLoadComplete) -> None: ...
    def SetChangeItem(self) -> None: ...
    def RemoveChangeItem(self) -> None: ...

    def SetState(self, byState) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def NotifyOwnerStateEnter(self, uiStateId) -> None: ...
    def NotifyOwnerStateExit(self, uiStateId) -> None: ...

    def ResourceLoadComplete(self, bVisible) -> None: ...
    def IsResourceLoaded(self) -> "RwBool": ...
#////////////////////////////////////////////////////////////////////////

class CNtlSobCharPrivateShopProxy:
    # private:  (we are all consenting adults here)

    self.m_pPLShop: "CNtlPLEntity" = None
    self.m_fWidth: "RwReal" = None
    self.m_fHeight: "RwReal" = None
    self.m_fDepth: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetData(self, pSobObj, pPLCharacter) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def GetHeight(self) -> "RwReal": ...

#////////////////////////////////////////////////////////////////////////

class CNtlSobCharPitchAngleProxy:
    # private:  (we are all consenting adults here)

    self.m_fAngleX: "RwReal" = None
    self.m_fUpdateAngleTime: "RwReal" = None
    self.m_bCalcAngle: "RwBool" = None
    self.m_pSobObj: "CNtlSob" = None
    self.m_pPLCharacter: "CNtlPLCharacter" = None

    # private:  (we are all consenting adults here)

    def CalcAngle(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def ReCalcAngle(self, pSobObj, pPLCharacter) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def GetAngleX(self) -> "RwReal": ...

#/////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////
class CNtlSobCharProxy(CNtlSobProxy):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class _SUICharacter:
        self.pPLCharacter: "CNtlPLCharacter" = None
        self.pUIEquipProxy: "CNtlSobCharEquipProxy" = None
        self.pUICamera: "CNtlPLCameraRenderTexture" = None
        /** UI render camera */

    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class SUIPcStatusRotate:
        self.bLeftRot: "RwBool" = None
        self.bRightRot: "RwBool" = None
        self.fAngle: "RwReal" = None

    self.m_pCharacter: "CNtlPLCharacter" = None
    /** character resource */
    self.m_pDecorationProxy: "CNtlSobCharDecorationProxy" = None
    /** character decoration proxy */
    self.m_pEquipProxy: "CNtlSobCharEquipProxy" = None
    /** character equip proxy */
    self.m_pPrivateShopProxy: "CNtlSobCharPrivateShopProxy" = None
    /** private shop */
    self.m_pPitchAngleProxy: "CNtlSobCharPitchAngleProxy" = None
    /** pitch angle proxy */

    self.m_fInkThickness: "RwReal" = None
    self.m_fWeightInk: "RwReal" = None
    self.m_fCurrHalfOneSecTime: "RwReal" = None
    self.m_bEnableHighlight: "RwBool" = None
    self.m_pFocusColorEffect: "CNtlSobProxySystemEffect" = None  #/< 픽킹시 하이라이트 이펙트
    self.m_bResLoaded: "RwBool" = None
    self.m_byAnimBlendNoneOneTime: "RwUInt8" = None
    /** animation blending을 한번만 하지 않는다 */


    self.m_pUIPcStatusWnd: "SUICharacter" = None
    self.m_pUIPcStatusRotate: "SUIPcStatusRotate" = None
    self.m_pUIPcStatusBarCamera: "CNtlPLCameraRenderTexture" = None

    self.m_pUIPcDogiWnd: "SUICharacter" = None
    self.m_pUIPcDogiRotate: "SUIPcStatusRotate" = None


    self.m_bRemoveColorChangeEffect: "RwBool" = None  #/< 색상 변경 이펙트 삭제 플래그
    self.m_ppColorChangeEffect = [None] * 2  # was CNtlSobProxySystemEffect[2]  #/< 색상 변경 이벤트에 사용되는 시스템 이펙트

    #-------------------------------------------------------------------------------
    # event handler
    #-------------------------------------------------------------------------------

    # public:  (we are all consenting adults here)

    # typedef void (CNtlSobCharProxy::*FuncEventHander)(RWS::CMsg &pMsg)
    MapFuncEventHandler = dict
    self.m_mapEventFunc: "MapFuncEventHandler" = None

    def RegisterEventHandler(self) -> None: ...

    # event handler function
    def SobCreateEventHandler(self, pMsg) -> None: ...
    def SobEquipChangeEventHandler(self, pMsg) -> None: ...
    def SobGotFocusEventHandler(self, pMsg) -> None: ...
    def SobLostFocusEventHandler(self, pMsg) -> None: ...
    def SobQuestAcceptProposalNfy(self, pMsg) -> None: ...
    def SobQuestAcceptRewardNfy(self, pMsg) -> None: ...
    def SobSubWeaponActiveEventHandler(self, pMsg) -> None: ...
    def SobSubWeaponDeActiveEventHandler(self, pMsg) -> None: ...
    def SobConvertClass(self, pMsg) -> None: ...
    def SobChangeAdult(self, pMsg) -> None: ...
    def SobDecorationNotify(self, pMsg) -> None: ...
    def SobPostEffectEventHandler(self, pMsg) -> None: ...
    def SobColorChangeEventHandler(self, pMsg) -> None: ...


    # protected:  (we are all consenting adults here)

    #
    # character 생성
    def CreatePLCharacter(self, bNotShading) -> "CNtlPLCharacter": ...
    def DeletePLCharacter(self) -> None: ...

    #
    # equipment item

    def CreateEquipProxy(self, pMsg) -> None: ...
    def DeleteEquipProxy(self) -> None: ...

    def CreateDecorationProxy(self, pMsg) -> None: ...
    def DeleteDecorationProxy(self) -> None: ...

    #
    # UI pc status window rendering equipment item

    def CreateUIPcStatusWndCharacter(self) -> None: ...
    def DeleteUIPcStatusWndCharacter(self) -> None: ...

    def CreateUIPcStatusWndEquipPLItem(self) -> None: ...
    def DeleteUIPcStatusWndEquipPLItem(self) -> None: ...

    def CreateUIPcStatusWndCamera(self) -> None: ...
    def DeleteUIPcStatusWndCamera(self) -> None: ...

    def CreateUIPcDogiCharacter(self) -> None: ...
    def DeleteUIPcDogiCharacter(self) -> None: ...

    def CreateUIPcDogiEquipPLItem(self) -> None: ...
    def DeleteUIPcDogiEquipPLItem(self) -> None: ...

    def CreateUIPcDogiCamera(self) -> None: ...
    def DeleteUIPcDogiCamera(self) -> None: ...

    #
    # Update

    def UpdateHalfOneSecTick(self, fElapsed) -> None: ...
    def UpdateInkThicknessCheck(self, fElapsed) -> None: ...
    def UpdateDecoration(self, fElapsed) -> None: ...
    def UpdateResourceLoadCheck(self, fElapsed) -> None: ...
    def UpdateGUIUpdateCheck(self, fElapsed) -> None: ...

    #
    # resource

    def ResourceLoadComplete(self, bVisible) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, uiCompType) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    #---------------------------------------------------
    # proxy system flag 설정에 관한 함수.
    #---------------------------------------------------

    def EnableProxySystemVisible(self, bVisible) -> None: ...

    #---------------------------------------------------
    # character 속성에 관련된 함수.
    #---------------------------------------------------
    def EnablePlayerNameVisible(self, bVisible) -> None: ...
    def GetActiveSubWeapon(self) -> "RwBool": ...

    #---------------------------------------------------
    # Inventory UI 에 관련된 함수.
    #---------------------------------------------------
    def UIPcStatusWndRender(self) -> "RwTexture": ...
    def UIPcStatusBarRender(self) -> "RwTexture": ...
    def UIPcDogiWndRender(self) -> "RwTexture": ...
    def GetUICharacter(self) -> "SUICharacter":  #/< UI화면상의 캐릭터 객체를 반환한다.
        return m_pUIPcStatusWnd
    def GetUIDogiCharacter(self) -> "SUICharacter":  #/< UI화면상의 캐릭터 객체를 반환한다.
        return m_pUIPcDogiWnd

    #---------------------------------------------------
    # owner simulation object  설정에 관한 함수.
    #---------------------------------------------------
    def NotifyStateEnter(self, uiStateId) -> None: ...
    def NotifyStateExit(self, uiOldState, uiNewState) -> None: ...

    #---------------------------------------------------
    # presentation entity 생성 함수.
    #---------------------------------------------------

    # bone attach시키면서 effect 생성.
    def CreatePLChildEffect(self, pKey, pAttachBoneName, vOffset=ZeroAxis, bIgnoreVisible=False, fEffectScale=0) -> "CNtlPLEntity": ...

    # offset position에 attach시키면서 effect 생성.
    def CreatePLChildEffect(self, pKey, vOffset, bIgnoreVisible=False, bApplyRotate=False) -> "CNtlPLEntity": ...

    #---------------------------------------------------
    # main presentation entity에 관련된 함수
    #---------------------------------------------------

    #
    # world에 add 및 remove 관련된 함수.

    def AddWorld(self) -> None: ...
    def RemoveWorld(self) -> None: ...

    #
    # transform에 관현된 함수.

    def SetPosition(self, pPos) -> None: ...
    def SetDirection(self, pDir) -> None: ...
    def SetAngleY(self, fAngle) -> None: ...
    def SetDeltaAngleY(self, fAngle) -> None: ...
    def SetAngleX(self, fAngle) -> None: ...
    def SetDeltaAngleX(self, fAngle) -> None: ...
    def SetScale(self, fScale) -> None: ...

    #
    # material에 관현된 함수.

    def SetAlpha(self, byAlpha) -> None: ...
    def SetColor(self, byRed, byGreen, byBlue) -> None: ...
    def SetInkThicknessWeight(self, fWeightValue=1.0) -> None: ...
    def SetInkThickness(self, fValue=NTL_INK_THICKNESS) -> None: ...
    def SetInkColor(self, byRed, byGreen, byBlue) -> None: ...
    def DetachColorChangeEffect(self) -> None: ...
    def SetStoneMaterial(self, bApply) -> None: ...

    #
    # animation에 관련된 함수.

    # animation
    def SetBaseAnimation(self, uiAnimKey, bLoop=True, fStartTime=0.0) -> None: ...
    def IsExistBaseAnimation(self, uiAnimKey) -> "RwBool": ...
    def GetBaseAnimationKey(self) -> "RwUInt32": ...
    def IsBaseAnimationEnd(self) -> "RwBool": ...
    def SetAnimSpeed(self, fAniSpeed) -> None: ...
    def GetAnimSpeed(self) -> "RwReal": ...
    def SetAnimBlendNoneOneTime(self) -> None: ...
    def SetSkillCancel(self) -> None: ...

    #
    # entity 정보에 관한 함수.
    def GetPLMainEntity(self) -> "CNtlPLEntity": ...  # presentation main entity
    def GetBonePosition(self, pBoneName) -> "RwV3d": ...  # bone position을 구한다.
    def GetWeaponBonePosition(self, pBoneName) -> "RwV3d": ...  # 장착한 무기의 bone position
    def GetSubWeaponBonePosition(self, pBoneName) -> "RwV3d": ...  # 장착한 sub weapon의 bone position

    def GetPLEntityHeight(self) -> "RwReal": ...  # pl entity의 높이를 얻어온다.
    def GetPLEntityWidth(self) -> "RwReal": ...  # pl entity의 폭을 얻어온다.
    def GetPLEntityDepth(self) -> "RwReal": ...  # pl entity의 깊이을 얻어온다.
    def GetPLEntityBaseScale(self) -> "RwReal": ...  # pl entity의 base scale을 얻어온다.
    def GetScale(self) -> "RwReal": ...
    def ChangeModel(self, pCharacter, bEquipItem, bDeleteOrgModel=False) -> None: ...  #/< 메인 Entity 모델을 변경한다.
    def ChangeUIModel(self, pCharacter) -> None: ...  #/< UI창에 렌더링될 모델을 변경한다.
    def ChangeUIModel_Dogi(self, pCharacter) -> None: ...  #/< UI창에 렌더링될 모델을 변경한다.

    # Item 관련 함수
    def GetEquipItem(self, bySlotIdx) -> "SEquipItem": ...  #/< 장착하고 있는 Item을 반환한다.
    def CreateEquipItem(self, uiTblId, bySlotIdx, byGrade) -> None: ...  #/< Item을 장착한다.
    def DeleteEquipItem(self, bySlotIdx) -> None: ...
    def SetVisibleEquipItem(self, bVisible, bySlotIdx) -> None: ...  #/< 장착하고 있는 Item의 Visible을 설정한다.

    #
    # Decoration에 관련된 함수

    # Rp Bonus Skill
    def AttachRPBonusEffect(self) -> None: ...  #/< RP Bonus Effect를 생성한다.
    def DetachRPBonusEffect(self) -> None: ...  #/< RP Bonus Effect를 제거한다.

    # Guard Skill
    def CreateGuardEffect(self) -> None: ...
    def DeleteGuardEffect(self) -> None: ...

    # rp charging Skill
    def CreateRpChargeEffect(self) -> None: ...
    def DeleteRpChargeEffect(self) -> None: ...

    # Entity 상단의 이름 색상을 변경한다
    def SetNameColor(self, pwcName, nameColor, pwcGuildName, guildColor, pwcTitleName, titlecolor) -> None: ...

    def SetNickNameColor(self, pwcNickName, nickNameColor) -> None: ...

    def SetEmblemFactor(self, byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor) -> None: ...


    def SetDecorationProxyAlpha(self, byAlpha) -> None: ...
    def EnableDecorationProxyVisible(self, bShow) -> None: ...

    #
    # pc status window rotate
    def PcStatusRotateLeft(self) -> None: ...
    def PcStatusRotateRight(self) -> None: ...
    def PcStatusRotateStop(self) -> None: ...
    def PcStatusRotateReset(self) -> None: ...
    def PcStatusRotate(self, fDelta) -> None: ...

    def PcDogiRotateLeft(self) -> None: ...
    def PcDogiRotateRight(self) -> None: ...
    def PcDogiRotateStop(self) -> None: ...
    def PcDogiRotateReset(self) -> None: ...
    def PcDogiRotate(self, fDelta) -> None: ...

    def EnableVisible(self, bEnable) -> None: ...
    def EnablePicking(self, bEnable) -> None: ...
    def EnableShadowRendering(self, bEnable) -> None: ...
    def EnableHighlight(self, bEnable) -> None: ...
    def CreateElapsedController(self, fCtrlTime, fWeightValue) -> None: ...
    def DeleteElapsedController(self) -> None: ...

    #---------------------------------------------------
    # event에 관련된 함수.
    #---------------------------------------------------

    # mouse focus를 받았을 경우.
    def SetFocus(self) -> None: ...

    # mouse focus를 읽어 버렸을 경우.
    def ReleaseFocus(self) -> None: ...

    def GetDecorationProxy(self) -> "CNtlSobCharDecorationProxy":
        return m_pDecorationProxy
    def GetEuqipProxy(self) -> "CNtlSobCharEquipProxy":
        return m_pEquipProxy

# #endif
