# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobProxy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobProxy.cpp` (698 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLDamageBox import *  # noqa: F403 (it is fine)

# simulation
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlSobProxySystemEffect import *  # noqa: F403 (it is fine)
from NtlSlLogic import *  # noqa: F403 (it is fine)


def __init__(self):
    m_uiSystemFlags = 0
    m_pSobObj = None
    m_uiCompType = 0

    m_byAlpha = 255

    m_pWorldLight = None
    m_bEnableCameraAlpha = False
    m_pCameraAlphaEffect = None

    m_bDisableAniChange = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, uiCompType) -> "RwBool":
    m_uiCompType = uiCompType

    return True

def Destroy(self) -> None:
    if m_pCameraAlphaEffect:
        RemoveVisualSystemEffectAlpha(m_pCameraAlphaEffect)

    # presentation entity clear
    pPLEntity: "CNtlPLEntity" = None
    it: "ListPLEntity.iterator" = None

    for it in range(m_listPLChild.begin(), m_listPLChild.end()):
        pPLEntity = (*it)
        GetSceneManager().DeleteEntity(pPLEntity)

    m_listPLChild.clear()


    #-----------------------------------------------------
    # Proxy system effect clear
    for each(CNtlSobProxySystemEffect* pSystemEffect in m_listProxySystemEffect)
        pSystemEffect.Exit()
        NTL_DELETE(pSystemEffect)
    m_listProxySystemEffect.clear()

def Update(self, fElapsed) -> None:
    if not m_listProxySystemEffect.empty():
        # ProxySystemEffect 업데이트
        bIsCalcWeight = [None] * CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_COUNT  # was RwBool[CNtlSobProxySystemEffect::PROXY_SYSTEM_EFFECT_COUNT]
        ZeroMemory(bIsCalcWeight, len(RwBool) * CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_COUNT)

        pSystemEffect = None
        for t in :iterator it = m_listProxySystemEffect.begin(); it != m_listProxySystemEffect.end();:
            pSystemEffect = (*it)
            if pSystemEffect.IsFinish():  # 종료시에는 이펙트의 삭제후의 값을 계산해야 한다.
                if pSystemEffect.GetType() != CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_SCALE:
                    bIsCalcWeight[pSystemEffect.GetType()] = True

                NTL_DELETE(pSystemEffect)
                it = m_listProxySystemEffect.erase(it)
            else:
                pSystemEffect.Update(fElapsed)
                if pSystemEffect.IsCalcWeightValue():
                    bIsCalcWeight[pSystemEffect.GetType()] = True
                it += 1

        if bIsCalcWeight[CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_COLOR] or bIsCalcWeight[CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_COLOR_FLICKER]:
            UpdateSystemEffectColor(fElapsed)
        if bIsCalcWeight[CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_ALPHA_BLEND]:
            UpdateSystemEffectAlpha(fElapsed)
        if bIsCalcWeight[CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_SCALE]:
            UpdateSystemEffectScale(fElapsed)

def EnableProxySystemVisible(self, bVisible) -> None:
    if bVisible:
        m_uiSystemFlags = m_uiSystemFlags & (~NTL_PROXYSYSTEM_NOT_VISIBLE)
    else:
        m_uiSystemFlags = m_uiSystemFlags | NTL_PROXYSYSTEM_NOT_VISIBLE

def EnableProxySystemGUILPVisible(self, bVisible) -> None:
    if bVisible:
        m_uiSystemFlags = m_uiSystemFlags | NTL_PROXYSYSTEM_LP_VISIBLE
    else:
        m_uiSystemFlags = m_uiSystemFlags & (~NTL_PROXYSYSTEM_LP_VISIBLE)


def UpdateSystemEffectColor(self, fElapsed) -> None:
    fWeightRed = 1.0
    fWeightGreen = 1.0
    fWeightBlue = 1.0

    fCurrWeightRed = 1.0
    fCurrWeightGreen = 1.0
    fCurrWeightBlue = 1.0

    crAddColor: "RwRGBAReal" = None
    ZeroMemory(crAddColor, len(RwRGBAReal))

    for each(CNtlSobProxySystemEffectColor *pSystemEffect in m_listProxySystemEffect)
        if pSystemEffect.GetType() != CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_COLOR and pSystemEffect.GetType() != CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_COLOR_FLICKER:
            continue

        pSystemEffect.GetWeightValue(fWeightRed, fWeightGreen, fWeightBlue)

        if pSystemEffect.IsAddColorFlag():
            crAddColor.red += fWeightRed
            crAddColor.green += fWeightGreen
            crAddColor.blue += fWeightBlue
        else:
            fCurrWeightRed *= fWeightRed
            fCurrWeightGreen *= fWeightGreen
            fCurrWeightBlue *= fWeightBlue

    SetColor( (255.0 * fCurrWeightRed), (255.0 * fCurrWeightGreen),(255.0 * fCurrWeightBlue) )

    # Add Color
    GetPLMainEntity().SetAddColor((crAddColor.red * 255.0), (crAddColor.green * 255.0), (crAddColor.blue * 255.0))


def UpdateSystemEffectAlpha(self, fElapsed) -> None:
    bAlphaEffectNum = 0
    fWeightValue = 1.0
    bExceptDecorationProxy = False

    pSystemEffectAlpha: "CNtlSobProxySystemEffectAlphaBlend" = None
    it: "ListProxySystemEffect.iterator" = None
    for it in range(m_listProxySystemEffect.begin(), m_listProxySystemEffect.end()):
        if (*it).GetType() != CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_ALPHA_BLEND:
            continue

        bAlphaEffectNum += 1
        pSystemEffectAlpha = (*it)

        fWeightValue *= pSystemEffectAlpha.GetWeightValue()

        if pSystemEffectAlpha.IsExceptDecorationProxy():
            bExceptDecorationProxy = True

    # 형석 작업(2008.03.10) - 민근 이 코딩 의미 있슴.
    if bAlphaEffectNum == 0:
        return

    if fWeightValue < 1.0:
        SetInkThickness(0.0)
    else:
        SetInkThickness(NTL_INK_THICKNESS)

    if fWeightValue == 0.0:
        if m_pSobObj.IsVisible():
            SetAlpha( 0 )
            m_pSobObj.EnableVisible(False)

        if bExceptDecorationProxy and m_pSobObj.GetSobProxy():
            m_pSobObj.GetSobProxy().SetDecorationProxyAlpha( 255 )  # by daneos: 125 -> 255 to keep name fully visible when in vehicle.
            m_pSobObj.GetSobProxy().EnableDecorationProxyVisible( True )
    else:
        SetAlpha( (fWeightValue*255.0) )

        if not m_pSobObj.IsVisible():
            m_pSobObj.EnableVisible(True)

        if bExceptDecorationProxy and m_pSobObj.GetSobProxy():
            m_pSobObj.GetSobProxy().SetDecorationProxyAlpha( 125 )
            m_pSobObj.GetSobProxy().EnableDecorationProxyVisible( True )

def UpdateSystemEffectScale(self, fElapsed) -> None:
    fScale = 1.0

    pSystemEffectScale = None
    for each(CNtlSobProxySystemEffect* pSystemEffect in m_listProxySystemEffect)
        if pSystemEffect.GetType() == CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_SCALE:
            pSystemEffectScale = pSystemEffect
            fScale *= pSystemEffectScale.GetWeightValue()

    SetScale(fScale)

def CreatePLEffect(self, pKey, pPos=None */, bIgnoreVisible=False */) -> "CNtlPLEntity":
    if not bIgnoreVisible and not m_pSobObj.IsVisible():
        return None

    if pKey == None:
        return None

    iKeyLen = strlen(pKey)
    if iKeyLen == None:
        return None

    pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pKey)
    if pPLEntity == None:
        return None

    if pPos:
        pPLEntity.SetPosition(pPos)
    else:
        pPLEntity.SetPosition(m_pSobObj.GetPosition())

    # elapsed controller setting
    pPLEntity.SetSerialID(m_pSobObj.GetSerialID())
    RwReal fLifeTime, fWeightValue
    if GetNtlSobElapsedControlManager().GetControlFactor(m_pSobObj, fLifeTime, fWeightValue):
        pPLEntity.CreateWeightElapsedController(fLifeTime, fWeightValue)

    pPLEntity.SetScale(GetScale())

    return pPLEntity

def CreatePLChildEffect(self, pKey, bIgnoreVisible=False*/) -> "CNtlPLEntity":
    if not bIgnoreVisible:
        if not m_pSobObj.IsVisible():
            return None

    if pKey == None:
        return None

    iKeyLen = strlen(pKey)
    if iKeyLen == None:
        return None

    pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pKey)
    if pPLEntity == None:
        return None

    AddPLChildEntity(pPLEntity)

    # elapsed controller setting
    pPLEntity.SetSerialID(m_pSobObj.GetSerialID())
    RwReal fLifeTime, fWeightValue
    if GetNtlSobElapsedControlManager().GetControlFactor(m_pSobObj, fLifeTime, fWeightValue):
        pPLEntity.CreateWeightElapsedController(fLifeTime, fWeightValue)

    return pPLEntity


def CreatePLDamageBox(self, vPos, uiDamage, bHealing=False*/) -> "CNtlPLEntity":
    if not m_pSobObj.IsVisible():
        return None

    vDamagePos: "RwV3d" = None
    sParam: "SPLDamageBoxCreateParam" = None
    RwV3dAssignMacro(vDamagePos, vPos)
    vDamagePos.y += GetPLEntityHeight() + NTL_DAMAGEBOX_OFFSET
    sParam.pPos = vDamagePos
    sParam.uiDamage = uiDamage

    uiClassId = m_pSobObj.GetClassID()
    if bHealing:
        if uiClassId == SLCLASS_AVATAR or uiClassId == SLCLASS_PLAYER:
            sParam.iClolorType = DAMAGEBOX_COLOR_PC_HEAL
        else:
            sParam.iClolorType = DAMAGEBOX_COLOR_MOB_HEAL
    else:
        if uiClassId == SLCLASS_AVATAR or uiClassId == SLCLASS_PLAYER:
            sParam.iClolorType = DAMAGEBOX_COLOR_PC
        else:
            sParam.iClolorType = DAMAGEBOX_COLOR_MOB

    pPLEntity = GetSceneManager().CreateEntity(PLENTITY_DAMAGE_BOX, "NULL", sParam)

    # elapsed controller setting
    pPLEntity.SetSerialID(m_pSobObj.GetSerialID())
    RwReal fLifeTime, fWeightValue
    if GetNtlSobElapsedControlManager().GetControlFactor(m_pSobObj, fLifeTime, fWeightValue):
        pPLEntity.CreateWeightElapsedController(fLifeTime, fWeightValue)

    return pPLEntity

def DeletePLChildEffect(self, pPLEntity) -> None:
    it: "ListPLEntity.iterator" = None
    for it in range(m_listPLChild.begin(), m_listPLChild.end()):
        if (*it) == pPLEntity:
            GetSceneManager().DeleteEntity((*it))
            m_listPLChild.erase(it)
            return

def GetPosition(self) -> "RwV3d":
    return CNtlPLGlobal.m_vZeroV3


def GetDirection(self) -> "RwV3d":
    return CNtlPLGlobal.m_vZeroV3

def AddPLChildEntity(self, pPLEntity) -> None:
    if pPLEntity == None:
        return

    vPos = m_pSobObj.GetPosition()
    vDir = m_pSobObj.GetDirection()

    mat: "RwMatrix" = None
    CNtlMath.MathRwMatrixAssign(mat, vPos, vDir)
    pPLEntity.SetMatrix(mat)

    if pPLEntity.IsAutoDelete():
        return

    m_listPLChild.push_back(pPLEntity)


def TransformPLChildEntity(self, mat) -> None:
    it: "ListPLEntity.iterator" = None
    for it in range(m_listPLChild.begin(), m_listPLChild.end()):
        (*it).SetMatrix(mat)

def GetBonePosition(self, pBoneName) -> "RwV3d":
    return m_pSobObj.GetPosition()

def GetWeaponBonePosition(self, pBoneName) -> "RwV3d":
    return m_pSobObj.GetPosition()

def GetSubWeaponBonePosition(self, pBoneName) -> "RwV3d":
    return m_pSobObj.GetPosition()

def EnableVisible(self, bEnable) -> None:
    it: "ListPLEntity.iterator" = None
    for it in range(m_listPLChild.begin(), m_listPLChild.end()):
        (*it).SetVisible(bEnable)

def CreateElapsedController(self, fCtrlTime, fWeightValue) -> None:
    it: "ListPLEntity.iterator" = None
    for it in range(m_listPLChild.begin(), m_listPLChild.end()):
        (*it).CreateWeightElapsedController(fCtrlTime, fWeightValue)

def DeleteElapsedController(self) -> None:
    it: "ListPLEntity.iterator" = None
    for it in range(m_listPLChild.begin(), m_listPLChild.end()):
        (*it).DeleteWeightElapsedController()

def AddVisualSystemEffectAlphaBlend(self, fWeightAlpha, fLifeTime, bLoop, bExceptDecorationProxy=False*/) -> "CNtlSobProxySystemEffect":
    pAlphaBlend = NTL_NEW CNtlSobProxySystemEffectAlphaBlend(self)
    pAlphaBlend.SetData(fWeightAlpha, fLifeTime, bLoop, bExceptDecorationProxy)
    pAlphaBlend.Enter()

    m_listProxySystemEffect.push_back(pAlphaBlend)

    return pAlphaBlend

def AddVisualSystemEffectAlphaBlend(self, fStartWeightAlpha, fEndWeightAlpha, fBlendTime, fLifeTime, bLoop, bExceptDecorationProxy=False*/) -> "CNtlSobProxySystemEffect":
    pAlphaBlend = NTL_NEW CNtlSobProxySystemEffectAlphaBlend(self)
    pAlphaBlend.SetData(fStartWeightAlpha, fEndWeightAlpha, fBlendTime, fLifeTime, bLoop, bExceptDecorationProxy)
    pAlphaBlend.Enter()

    m_listProxySystemEffect.push_back(pAlphaBlend)

    return pAlphaBlend

def ResetRemoveSystemEffectAlpha(self) -> None:
    SetAlpha( 255 )
    SetInkThickness(NTL_INK_THICKNESS)

    if not m_pSobObj.IsVisible():
        m_pSobObj.EnableVisible(True)

def RemoveVisualSystemEffectAlpha(self, pSystemEffect) -> None:
    bRemoveSystemEffectAlpha = False
    if pSystemEffect.GetType() == CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_ALPHA_BLEND:
        bRemoveSystemEffectAlpha = True

    it: "ListProxySystemEffect.iterator" = None
    for it in range(m_listProxySystemEffect.begin(), m_listProxySystemEffect.end()):
        if (*it) == pSystemEffect:
            pSystemEffect.Exit()
            NTL_DELETE(pSystemEffect)
            m_listProxySystemEffect.erase(it)
            break

    # (형석 - 2008.05.20)
    # system effect alpha가 존재하는지를 판단. 없으면 reset 해준다.
    if not bRemoveSystemEffectAlpha:
        return

    for it in range(m_listProxySystemEffect.begin(), m_listProxySystemEffect.end()):
        # update에서 alpha system effect가 존재한다면?
        if (*it).GetType() == CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_ALPHA_BLEND:
            return

    ResetRemoveSystemEffectAlpha()

def AddVisualSystemEffectColor(self, byRed, byGreen, byBlue, bAddColor) -> "CNtlSobProxySystemEffect":
    pSystemColor = NTL_NEW CNtlSobProxySystemEffectColor(self)
    pSystemColor.SetData(byRed, byGreen, byBlue, bAddColor)
    pSystemColor.Enter()

    m_listProxySystemEffect.push_back(pSystemColor)

    return pSystemColor

def RemoveVisualSystemEffectColor(self, pSystemEffect) -> None:
    it: "ListProxySystemEffect.iterator" = None
    for it in range(m_listProxySystemEffect.begin(), m_listProxySystemEffect.end()):
        if (*it) == pSystemEffect:
            pSystemEffect.Exit()
            NTL_DELETE(pSystemEffect)
            m_listProxySystemEffect.erase(it)
            UpdateSystemEffectColor(0.0)
            return

def AddVisualSystemEffectColorFlickering(self, byRed, byGreen, byBlue, fFlickerTime) -> "CNtlSobProxySystemEffect":
    pColorFlickering = NTL_NEW CNtlSobProxySystemEffectColorFlickering(self)
    pColorFlickering.SetData(byRed, byGreen, byBlue, fFlickerTime)
    pColorFlickering.Enter()

    m_listProxySystemEffect.push_back(pColorFlickering)

    return pColorFlickering

def RemoveVisualSystemEffectColorFlickering(self, pSystemEffect) -> None:
    it: "ListProxySystemEffect.iterator" = None
    for it in range(m_listProxySystemEffect.begin(), m_listProxySystemEffect.end()):
        if (*it) == pSystemEffect:
            pSystemEffect.Exit()
            NTL_DELETE(pSystemEffect)
            m_listProxySystemEffect.erase(it)
            break

    bEmpty = True
    for each(CNtlSobProxySystemEffect* pProxySystemEffect in m_listProxySystemEffect)
        if pProxySystemEffect.GetType() == CNtlSobProxySystemEffect.PROXY_SYSTEM_EFFECT_COLOR_FLICKER:
            bEmpty = False
            break

    if bEmpty:
        SetColor(255, 255, 255)

def AddVisualSystemEffectScale(self, fEndScale, fTime) -> "CNtlSobProxySystemEffect":
    pScaleEffect = NTL_NEW CNtlSobProxySystemEffectScale(self)
    pScaleEffect.SetData(fEndScale, fTime)
    pScaleEffect.Enter()

    m_listProxySystemEffect.push_back(pScaleEffect)

    return pScaleEffect

def IsExitSystemEffect(self, pSystemEffect) -> "RwBool":
    it: "ListProxySystemEffect.iterator" = None
    for it in range(m_listProxySystemEffect.begin(), m_listProxySystemEffect.end()):
        if (*it) == pSystemEffect:
            return True

    return False

def SetAlpha(self, byAlpha) -> None:
    m_byAlpha = byAlpha

def GetAlpha(self) -> "RwUInt8":
    return m_byAlpha

def AddAlpha(self, byAddValue) -> None:
    iAlpha = m_byAlpha + byAddValue
    if iAlpha < 0:
        iAlpha = 0

    if iAlpha > 255:
        iAlpha = 255

    SetAlpha(iAlpha)

def EnableWorldLight(self, bEnable, byRed, byGreen, byBlue) -> None:
    if bEnable:
        if not m_pWorldLight:
            m_pWorldLight = NTL_NEW CNtlSobProxySystemEffectColor(self)
            m_pWorldLight.Enter()

            m_listProxySystemEffect.push_back(m_pWorldLight)

        m_pWorldLight.SetData(byRed, byGreen, byBlue)
    else:
        if m_pWorldLight:
            RemoveVisualSystemEffectColorFlickering(m_pWorldLight)
            m_pWorldLight = None

#
# 카메라와의 거리에 따른 알파 이펙트 적용시에 사용하는 함수
# \param bEnable 적용 유무
def EnableCameraAlpha(self, bEnable) -> None:
    if m_bEnableCameraAlpha == bEnable:
        return

    uiFlags = m_pSobObj.GetFlags()

    # 형석.
    # 현재 camera와 충돌한 object가 Community NPC 이면 aplha를 적용하지 않느다.
    if bEnable and uiFlags & SLFLAG_NOT_ALPHA_CAMERA_COLLI:
        return

    m_bEnableCameraAlpha = bEnable

    fAlpha = 100.0 / 255.0

    if bEnable:
        m_pCameraAlphaEffect = AddVisualSystemEffectAlphaBlend(fAlpha, 0.0, True)
    elif m_pCameraAlphaEffect:
        RemoveVisualSystemEffectAlpha(m_pCameraAlphaEffect)
        m_pCameraAlphaEffect = None
