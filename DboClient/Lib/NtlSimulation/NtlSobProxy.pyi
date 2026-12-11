# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobProxy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobProxy.h` (346 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobProxy.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 4. 26
# Abstract		: Simulation object proxy base class
#
# Desc         :
#


# #ifndef __NTL_SOB_PROXY_H__  (preprocessor? i barely know her)
__NTL_SOB_PROXY_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlSobProxyDef import *  # noqa: F403 (it is fine)


class CNtlSobProxy(RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    ListPLEntity = list
    ListProxySystemEffect = list

    # protected:  (we are all consenting adults here)

    self.m_uiSystemFlags: "RwUInt32" = None
    self.m_uiCompType: "RwUInt32" = None
    self.m_pSobObj: "CNtlSob" = None
    self.m_listPLChild: "ListPLEntity" = None

    self.m_byAlpha: "RwUInt8" = None
    self.m_pWorldLight: "CNtlSobProxySystemEffectColor" = None
    self.m_listProxySystemEffect: "ListProxySystemEffect" = None

    self.m_bEnableCameraAlpha: "RwBool" = None
    self.m_pCameraAlphaEffect: "CNtlSobProxySystemEffect" = None

    self.m_bDisableAniChange: "bool" = None

    # protected:  (we are all consenting adults here)

    def ResetRemoveSystemEffectAlpha(self) -> None: ...

    def UpdateSystemEffectColor(self, fElapsed) -> None: ...
    def UpdateSystemEffectAlpha(self, fElapsed) -> None: ...
    def UpdateSystemEffectScale(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, uiCompType) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None:
        pass



    # public:  (we are all consenting adults here)

    def SetDisableAniChange(self, bFlag) -> None:
        m_bDisableAniChange = bFlag
    def GetDisableAniChange(self) -> "bool":
        return m_bDisableAniChange

    #---------------------------------------------------
    # proxy system flag 설정에 관한 함수.
    #---------------------------------------------------

    def EnableProxySystemVisible(self, bVisible) -> None: ...
    def IsProxySystemVisible(self) -> "RwBool": ...

    def EnableProxySystemGUILPVisible(self, bVisible) -> None: ...
    def IsProxySystemGUILPVisible(self) -> "RwBool": ...

    #---------------------------------------------------
    # owner simulation object  설정에 관한 함수.
    #---------------------------------------------------

    def SetSobObj(self, pSobObj) -> None: ...
    def SetCompType(self, uiCompType) -> None: ...
    def GetCompType(self) -> "RwUInt32": ...

    def NotifyStateEnter(self, uiStateId) -> None:
        pass
    def NotifyStateExit(self, uiOldState, uiNewState) -> None:
        pass

    #---------------------------------------------------
    # presentation entity 생성 함수.
    #---------------------------------------------------

    # attach 시키지 않고 effect 생성.
    def CreatePLEffect(self, pKey, pPos=None, bIgnoreVisible=False) -> "CNtlPLEntity": ...

    # attach 시키지 않고 effect 생성
    # child list에 추가한다.
    def CreatePLChildEffect(self, pKey, bIgnoreVisible=False) -> "CNtlPLEntity": ...

    # bone attach시키면서 effect 생성.
    def CreatePLChildEffect(self, pKey, pAttachBoneName, vOffset=ZeroAxis, bIgnoreVisible=False) -> "CNtlPLEntity":
        return None

    # offset position에 attach시키면서 effect 생성.
    def CreatePLChildEffect(self, pKey, vOffset, bIgnoreVisible=False, bApplyRotate=False) -> "CNtlPLEntity":
        return None

    # offset position에 attach시키면서 effect 생성.
    def CreatePLDamageBox(self, vPos, uiDamage, bHealing=False) -> "CNtlPLEntity": ...

    # child로 생성된 effect를 삭제한다.
    def DeletePLChildEffect(self, pPLEntity) -> None: ...

    #---------------------------------------------------
    # main presentation entity에 관련된 함수
    #---------------------------------------------------

    #
    # Functions related to add and remove in world.

    def AddWorld(self) -> None:
        pass
    def RemoveWorld(self) -> None:
        pass

    #
    # transform에 관현된 함수.

    def SetPosition(self, pPos) -> None:
        pass
    def GetPosition(self) -> "RwV3d": ...

    def SetDirection(self, pDir) -> None:
        pass
    def GetDirection(self) -> "RwV3d": ...

    def SetAngleY(self, fAngle) -> None:
        pass
    def SetDeltaAngleY(self, fAngle) -> None:
        pass
    def SetAngleX(self, fAngle) -> None:
        pass
    def SetDeltaAngleX(self, fAngle) -> None:
        pass

    def SetScale(self, fScale) -> None:
        pass

    #
    # material에 관현된 함수.

    def SetAlpha(self, byAlpha) -> None: ...

    def GetAlpha(self) -> "RwUInt8": ...

    def AddAlpha(self, byAddValue) -> None: ...

    def SetColor(self, byRed, byGreen, byBlue) -> None:
        pass

    def EnableWorldLight(self, bEnable, byRed, byGreen, byBlue) -> None: ...

    def SetInkThicknessWeight(self, fWeightValue=1.0) -> None:
        pass

    def SetInkThickness(self, fValue=NTL_INK_THICKNESS) -> None:
        pass

    def SetInkColor(self, byRed, byGreen, byBlue) -> None:
        pass

    #
    # animation에 관련된 함수.

    # animation setting
    def SetBaseAnimation(self, uiAnimKey, bLoop=True, fStartTime=0.0) -> None:
        pass

    def IsExistBaseAnimation(self, uiAnimKey) -> "RwBool":
        return False

    # 현재 play 하는 animation key를 얻어온다.
    def GetBaseAnimationKey(self) -> "RwUInt32":
        return 0

    def IsBaseAnimationEnd(self) -> "RwBool":
        return True

    def SetAnimSpeed(self, fAniSpeed) -> None:
        pass
    def GetAnimSpeed(self) -> "RwReal":
        return 1.0

    def SetAnimBlendNoneOneTime(self) -> None:
        pass

    #
    # Decoration에 관련된 함수

    # Entity 상단의 이름 색상을 변경한다
    def SetNameColor(self, pwcName, color) -> None:
        pass

    def SetNickNameColor(self, pwcNickName, nickNameColor) -> None:
        pass

    def SetEmblemFactor(self, byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor) -> None:
        pass

    def SetDecorationProxyAlpha(self, byAlpha) -> None:
        pass
    def EnableDecorationProxyVisible(self, bShow) -> None:
        pass

    #
    # entity 정보에 관한 함수.

    # main entity를 얻어오는 함수.
    def GetPLMainEntity(self) -> "CNtlPLEntity":
        return None

    # bone position을 얻어온다.
    def GetBonePosition(self, pBoneName) -> "RwV3d": ...

    # 장착한 무기의 bone position
    def GetWeaponBonePosition(self, pBoneName) -> "RwV3d": ...

    # 장착한 sub weapon의 bone position
    def GetSubWeaponBonePosition(self, pBoneName) -> "RwV3d": ...

    # pl entity의 폭을 얻어온다.
    def GetPLEntityWidth(self) -> "RwReal": ...

    # pl entity의 높이를 얻어온다.
    def GetPLEntityHeight(self) -> "RwReal": ...

    # pl entity의 depth을 얻어온다.
    def GetPLEntityDepth(self) -> "RwReal": ...

    # pl entity의 base scale을 얻어온다.
    def GetPLEntityBaseScale(self) -> "RwReal": ...

    # 임의로 조정된 Scale을 얻어온다.
    def GetScale(self) -> "RwReal": ...

    #
    # child presentation entity에 관련된 함수

    # child entity 추가.
    def AddPLChildEntity(self, pPLEntity) -> None: ...

    # child entity 갯수 얻어오기.
    def GetPLChildEntityCount(self) -> "RwInt32": ...

    # child entity transform.
    def TransformPLChildEntity(self, mat) -> None: ...

    #
    # dynamic effect control.
    def AddVisualSystemEffectAlphaBlend(self, fWeightAlpha, fLifeTime, bLoop, bExceptDecorationProxy=False) -> "CNtlSobProxySystemEffect": ...
    def AddVisualSystemEffectAlphaBlend(self, fStartWeightAlpha, fEndWeightAlpha, fBlendTime, fLifeTime, bLoop, bExceptDecorationProxy=False) -> "CNtlSobProxySystemEffect": ...
    def RemoveVisualSystemEffectAlpha(self, pSystemEffect) -> None: ...

    def AddVisualSystemEffectColor(self, byRed, byGreen, byBlue, bAddColor=False) -> "CNtlSobProxySystemEffect": ...
    def RemoveVisualSystemEffectColor(self, pSystemEffect) -> None: ...

    def AddVisualSystemEffectColorFlickering(self, byRed, byGreen, byBlue, fFlickerTime) -> "CNtlSobProxySystemEffect": ...
    def RemoveVisualSystemEffectColorFlickering(self, pSystemEffect) -> None: ...

    def AddVisualSystemEffectScale(self, fEndScale, fTime) -> "CNtlSobProxySystemEffect": ...

    def IsExitSystemEffect(self, pSystemEffect) -> "RwBool": ...

    #////////////////////////////////////////////////////////////////////////
    def EnableVisible(self, bEnable) -> None: ...
    def EnablePicking(self, bEnable) -> None:
        pass
    def EnableShadowRendering(self, bEnable) -> None:
        pass
    def EnableHighlight(self, bEnable) -> None:
        pass
    def CreateElapsedController(self, fCtrlTime, fWeightValue) -> None: ...
    def DeleteElapsedController(self) -> None: ...
    def EnableCameraAlpha(self, bEnable) -> None: ...  #/< 카메라 거리에 따른 알파를 적용한다.

    #------------------------------------------------------------------------------------------------------------
    # event에 관련된 함수.
    #------------------------------------------------------------------------------------------------------------

    # public:  (we are all consenting adults here)


    # mouse focus를 받았을 경우.
    def SetFocus(self) -> None:
        pass

    # mouse focus를 읽어 버렸을 경우.
    def ReleaseFocus(self) -> None:
        pass


def IsProxySystemVisible(self) -> "RwBool":
    if m_uiSystemFlags & NTL_PROXYSYSTEM_NOT_VISIBLE:
        return False

    return True

def IsProxySystemGUILPVisible(self) -> "RwBool":
    if m_uiSystemFlags & NTL_PROXYSYSTEM_LP_VISIBLE:
        return False

    return True

def SetSobObj(self, pSobObj) -> None:
    m_pSobObj = pSobObj

def SetCompType(self, uiCompType) -> None:
    m_uiCompType = uiCompType

def GetCompType(self) -> "RwUInt32":
    return m_uiCompType

def GetPLChildEntityCount(self) -> "RwInt32":
    return m_listPLChild.size()

# pl entity의 폭을 얻어온다.
def GetPLEntityWidth(self) -> "RwReal":
    return 1.0

def GetPLEntityHeight(self) -> "RwReal":
    return 2.0

# Retrieves the depth of pl entity.
def GetPLEntityDepth(self) -> "RwReal":
    return 1.0

def GetPLEntityBaseScale(self) -> "RwReal":
    return 1.0
def GetScale(self) -> "RwReal":
    return 1.0


# #endif
