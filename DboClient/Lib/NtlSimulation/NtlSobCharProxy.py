# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharProxy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharProxy.cpp` (2210 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLRenderGroup import *  # noqa: F403 (it is fine)
from NTLPLCameraRenderTexture import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from ntlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from DBODirectorIndicate import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCQCtrl import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)
from NtlSobCharProxyEquip import *  # noqa: F403 (it is fine)
from NtlSobCharProxyTransform import *  # noqa: F403 (it is fine)
from NtlSLLogicDef import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

SOB_CHAR_PitchANGLE_PROXY = 0.05

def __init__(self):
    m_fAngleX = 0.0
    m_fUpdateAngleTime = 0.0
    m_bCalcAngle = False

    m_pSobObj = None
    m_pPLCharacter = None


def Update(self, fElapsed) -> None:
    if m_bCalcAngle:
        #		m_fUpdateAngleTime += fElapsed;
        #		if(m_fUpdateAngleTime >= SOB_CHAR_PitchANGLE_PROXY)
        #		{
        CalcAngle()
        #		}

def CalcAngle(self) -> None:
    vPos = m_pSobObj.GetPosition()
    vDir = m_pSobObj.GetDirection()

    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)

    fDepth = m_pPLCharacter.GetDepth()/2.0 * 0.7

    RwV3d vFront, vBack
    vFront.x = vPos.x + vDir.x * fDepth
    vFront.y = vPos.y
    vFront.z = vPos.z + vDir.z * fDepth

    vBack.x = vPos.x - vDir.x * fDepth
    vBack.y = vPos.y
    vBack.z = vPos.z - vDir.z * fDepth

    sStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(vFront, sStuff)
    vFront.y = sStuff.fWorldHeight

    Logic_GetWorldHeight(vBack, sStuff)
    vBack.y = sStuff.fWorldHeight

    RwV3dSubMacro(vDir, vFront, vBack)
    RwV3dNormalize(vDir, vDir)

    m_fAngleX = CNtlMath.LineToAngleX(vDir)

    m_pPLCharacter.SetAngleX(m_fAngleX)

    m_fUpdateAngleTime = 0.0
    m_bCalcAngle = False

def ReCalcAngle(self, pSobObj, pPLCharacter) -> None:
    m_pSobObj = pSobObj
    m_pPLCharacter = pPLCharacter
    m_bCalcAngle = True


def GetAngleX(self) -> "RwReal":
    return m_fAngleX

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

CNtlSobCharProxy.MapFuncEventHandler CNtlSobCharProxy.m_mapEventFunc

def __init__(self):
    m_pCharacter = None
    m_pEquipProxy = None
    m_pDecorationProxy = None
    m_pPrivateShopProxy = None
    m_pPitchAngleProxy = None

    m_fInkThickness = DEFAULT_INK_THICKNESS
    m_fCurrHalfOneSecTime = 0.0
    m_fWeightInk = 1.0
    m_bEnableHighlight = True
    m_bResLoaded = False
    m_byAnimBlendNoneOneTime = 0

    m_pUIPcStatusWnd = None
    m_pUIPcStatusRotate = None
    m_pUIPcStatusBarCamera = None

    m_pUIPcDogiWnd = None
    m_pUIPcDogiRotate = None

    m_bRemoveColorChangeEffect = False
    m_ppColorChangeEffect[0] = None
    m_ppColorChangeEffect[1] = None
    m_pFocusColorEffect = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def RegisterEventHandler(self) -> None:
    m_mapEventFunc[g_EventSobCreate.Get_pEventId()] = CNtlSobCharProxy.SobCreateEventHandler
    m_mapEventFunc[g_EventSobEquipChange.Get_pEventId()] = CNtlSobCharProxy.SobEquipChangeEventHandler
    m_mapEventFunc[g_EventSobGotFocus.Get_pEventId()] = CNtlSobCharProxy.SobGotFocusEventHandler
    m_mapEventFunc[g_EventSobLostFocus.Get_pEventId()] = CNtlSobCharProxy.SobLostFocusEventHandler
    m_mapEventFunc[g_EventQuestAcceptProposal_Nfy.Get_pEventId()] = CNtlSobCharProxy.SobQuestAcceptProposalNfy
    m_mapEventFunc[g_EventQuestAcceptReward_Nfy.Get_pEventId()] = CNtlSobCharProxy.SobQuestAcceptRewardNfy
    m_mapEventFunc[g_EventSubWeaponActive.Get_pEventId()] = CNtlSobCharProxy.SobSubWeaponActiveEventHandler
    m_mapEventFunc[g_EventSubWeaponDeActive.Get_pEventId()] = CNtlSobCharProxy.SobSubWeaponDeActiveEventHandler
    m_mapEventFunc[g_EventSobConvertClass.Get_pEventId()] = CNtlSobCharProxy.SobConvertClass
    m_mapEventFunc[g_EventSobChangeAdult.Get_pEventId()] = CNtlSobCharProxy.SobChangeAdult
    m_mapEventFunc[g_EventAnimPostEffect.Get_pEventId()] = CNtlSobCharProxy.SobPostEffectEventHandler
    m_mapEventFunc[g_EventAnimColorChange.Get_pEventId()] = CNtlSobCharProxy.SobColorChangeEventHandler

    # 데코레이션에서 처리하는 이벤트들
    m_mapEventFunc[g_EventSobFainting.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventSobTargetSelect.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventSobAttackSelect.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventSobTargetSelectRelease.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventSobAttackMarkRelease.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventQuestMark.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventDirectionNfy.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventTMQCleintState.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventWorldChange.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventShareTargetSelect.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventShareTargetRelease.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventTenkaichiMarking.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify

    m_mapEventFunc[g_EventSobEventTitleEffect.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify

    m_mapEventFunc[g_EventSobTargetMarkSelect.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventSobTargetMarkRelease.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventTransform.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventMobTransform.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventTransformCandy.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventTransformRollingAttack.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventSobSkillAction.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify
    m_mapEventFunc[g_EventAnimHit.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify

    m_mapEventFunc[g_EventCinematicScale.Get_pEventId()] = CNtlSobCharProxy.SobDecorationNotify

def Create(self, uiCompType) -> "RwBool":
    CNtlSobProxy.Create(uiCompType)

    return True

# Human_Male
def Destroy(self) -> None:
    DetachColorChangeEffect()
    DeleteDecorationProxy()
    DeleteEquipProxy()
    DeletePLCharacter()

    DeleteUIPcStatusWndCharacter()
    DeleteUIPcStatusWndEquipPLItem()
    DeleteUIPcStatusWndCamera()

    DeleteUIPcDogiCharacter()
    DeleteUIPcDogiEquipPLItem()
    DeleteUIPcDogiCamera()

    NTL_DELETE(m_pUIPcStatusWnd)
    NTL_DELETE(m_pUIPcStatusRotate)

    NTL_DELETE(m_pUIPcDogiWnd)
    NTL_DELETE(m_pUIPcDogiRotate)

    if m_pPrivateShopProxy:
        NTL_DELETE(m_pPrivateShopProxy)

    if m_pPitchAngleProxy:
        NTL_DELETE(m_pPitchAngleProxy)

    CNtlSobProxy.Destroy()

def UpdateHalfOneSecTick(self, fElapsed) -> None:
    if m_fCurrHalfOneSecTime >= 0.5:
        UpdateInkThicknessCheck(fElapsed)
        UpdateGUIUpdateCheck(fElapsed)

        m_fCurrHalfOneSecTime = 0.0

def UpdateInkThicknessCheck(self, fElapsed) -> None:
    vPos = m_pSobObj.GetPosition()
    pMatrix = RwFrameGetMatrix( RwCameraGetFrame( CNtlPLGlobal.m_RwCamera ) )

    vDelta: "RwV3d" = None
    RwV3dSubMacro(vDelta, RwMatrixGetPos( pMatrix ), vPos)
    fLen = RwV3dLength(vDelta)

    fWeightInk = 1.0

    if fLen < 20.0:
        fWeightInk = 1.0
    elif fLen < 100.0:
        fWeightInk = 1.0 - fLen/NTL_CHARACTER_EDGE_WEIGHT_DIST
        if fWeightInk < 0.5:
            fWeightInk = 0.5
    else:
        fWeightInk = 0.0

    fWeightInk = m_fWeightInk * fWeightInk

    fInkThinkness = fWeightInk * m_fInkThickness
    m_pCharacter.SetInkThickness(fInkThinkness)

    m_fCurrHalfOneSecTime = 0.0

def UpdateDecoration(self, fElapsed) -> None:
    if m_pEquipProxy:
        m_pEquipProxy.Update(fElapsed)

    if m_pUIPcStatusWnd and m_pUIPcStatusWnd.pUIEquipProxy:
        m_pUIPcStatusWnd.pUIEquipProxy.Update(fElapsed)

    if m_pUIPcStatusRotate and m_pUIPcStatusWnd:
        if m_pUIPcStatusRotate.bLeftRot:
            m_pUIPcStatusRotate.fAngle -= 1.0

        if m_pUIPcStatusRotate.bRightRot:
            m_pUIPcStatusRotate.fAngle += 1.0

    if m_pUIPcDogiWnd and m_pUIPcDogiWnd.pUIEquipProxy:
        m_pUIPcDogiWnd.pUIEquipProxy.Update(fElapsed)

    if m_pUIPcDogiRotate and m_pUIPcDogiWnd:
        if m_pUIPcDogiRotate.bLeftRot:
            m_pUIPcDogiRotate.fAngle -= 1.0

        if m_pUIPcDogiRotate.bRightRot:
            m_pUIPcDogiRotate.fAngle += 1.0

    if m_pDecorationProxy:
        m_pDecorationProxy.Update(fElapsed)

    if m_pPitchAngleProxy:
        m_pPitchAngleProxy.Update(fElapsed)

def UpdateResourceLoadCheck(self, fElapsed) -> None:
    if m_pEquipProxy:
        if not m_pEquipProxy.IsResourceLoaded():
            return

    if m_pCharacter:
        if not m_pCharacter.GetCharScheduleResInfo().bLoadComplete:
            return
    else:
        return

    # character default item
    it: "DEFAULT_ITEM_MAP_ITER" = None
    pPLEquipItem = m_pCharacter.GetEquipItem()
    pPLDefaultMap = pPLEquipItem.GetDefaultItemList()

    if pPLDefaultMap:
        for it in range(pPLDefaultMap.begin(), pPLDefaultMap.end()):
            if not (*it).second.GetItemScheduleResInfo().bLoadComplete:
                return

    # resource load complete...
    bVisible = False

    if IsProxySystemVisible():
        bVisible = m_pSobObj.IsVisible()

        if m_pPrivateShopProxy:
            bVisible = False

    if m_pEquipProxy:
        m_pEquipProxy.ResourceLoadComplete(bVisible)

    ResourceLoadComplete(bVisible)

    # 3D 이름과 2D 이름이 같이 보이는 것 때문에 수정 -by Kell
    if m_pDecorationProxy:
        m_pDecorationProxy.ResourceLoadComplete(bVisible)

    m_bResLoaded = True

def UpdateGUIUpdateCheck(self, fElapsed) -> None:
    uiClassID = m_pSobObj.GetClassID()
    if uiClassID != SLCLASS_NPC:
        return

    pSobNpcAttr = CNtlSobNpcAttr( m_pSobObj.GetSobAttr())
    pNpcTblData = pSobNpcAttr.GetNpcTbl()
    if pNpcTblData == None:
        return

    if not (pNpcTblData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_DISCLOSE_LP):
        return


    vPos = m_pSobObj.GetPosition()
    pCamPos = GetNtlGameCameraManager().GetCameraPos()

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vPos, pCamPos)

    fLen = RwV3dLength(vSub)

    if fLen >= 40.0:
        if m_uiSystemFlags & NTL_PROXYSYSTEM_LP_VISIBLE:
            EnableProxySystemGUILPVisible(False)
            CNtlSLEventGenerator.SobProxyGUIUpdate(m_pSobObj.GetSerialID(), NTL_PROXYSYSTEM_LP_VISIBLE, False)
    else:
        if not (m_uiSystemFlags & NTL_PROXYSYSTEM_LP_VISIBLE):
            EnableProxySystemGUILPVisible(True)
            CNtlSLEventGenerator.SobProxyGUIUpdate(m_pSobObj.GetSerialID(), NTL_PROXYSYSTEM_LP_VISIBLE, True)

def Update(self, fElapsed) -> None:
    m_fCurrHalfOneSecTime += fElapsed

    UpdateHalfOneSecTick(fElapsed)

    UpdateDecoration(fElapsed)

    if not m_bResLoaded:
        UpdateResourceLoadCheck(fElapsed)

    CNtlSobProxy.Update(fElapsed)

def HandleEvents(self, pMsg) -> None:
    it = m_mapEventFunc.find(pMsg.Id)
    if it != m_mapEventFunc.end():
        (self.*(*it).second)(pMsg)

def ResourceLoadComplete(self, bVisible) -> None:
    m_pCharacter.SetVisible(bVisible)

def SobCreateEventHandler(self, pMsg) -> None:
    m_pCharacter = CreatePLCharacter(False)
    if m_pSobObj.GetClassID() == SLCLASS_AVATAR:
        pSobAvatarCreate = SNtlEventSobAvatarCreate(pMsg.pData)
        if pSobAvatarCreate.bUIAvatarCreate:
            CreateUIPcStatusWndCharacter()
            CreateUIPcStatusWndCamera()

            CreateUIPcDogiCharacter()
            CreateUIPcDogiCamera()

    CreateDecorationProxy(pMsg)

    if m_uiCompType & NTL_SLPROXY_COMP_EQUIP_ITEM:
        CreateEquipProxy(pMsg)
        if m_pSobObj.GetClassID() == SLCLASS_AVATAR:
            pSobAvatarCreate = SNtlEventSobAvatarCreate(pMsg.pData)
            if pSobAvatarCreate.bUIAvatarCreate:
                CreateUIPcStatusWndEquipPLItem()
                CreateUIPcDogiEquipPLItem()

    if m_pCharacter.IsApplyGroundPitchAngle():
        m_pPitchAngleProxy = NTL_NEW CNtlSobCharPitchAngleProxy

    if m_pSobObj.GetClassID() == SLCLASS_NPC:
        pSobNpcAttr = CNtlSobNpcAttr( m_pSobObj.GetSobAttr() )
        pNpcTblData = pSobNpcAttr.GetNpcTbl()
        if pNpcTblData and (pNpcTblData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_DISCLOSE_LP):
            EnableProxySystemGUILPVisible(True)
            CNtlSLEventGenerator.SobProxyGUIUpdate(m_pSobObj.GetSerialID(), NTL_PROXYSYSTEM_LP_VISIBLE, True)
            m_pCharacter.SetPickingOrder( NTL_PICK_ORDER_HIGH )

def SobEquipChangeEventHandler(self, pMsg) -> None:
    # It keeps the original weapon information.
    if m_pDecorationProxy and m_pDecorationProxy.GetProxyTransform():
        m_pDecorationProxy.GetProxyTransform().HandleEvents(pMsg)

    pEquipChange = SNtlEventSobEquipChange( pMsg.pData )

    # GM character exception handling
    if m_pSobObj.GetClassID() == SLCLASS_PLAYER and Logic_IsCondition(m_pSobObj, CHARCOND_FLAG_TRANSPARENT):
        return

    if m_pUIPcStatusWnd and m_pUIPcStatusWnd.pUIEquipProxy:
        m_pUIPcStatusWnd.pUIEquipProxy.HandleEvents(pMsg)

    if m_pUIPcDogiWnd and m_pUIPcDogiWnd.pUIEquipProxy:
        m_pUIPcDogiWnd.pUIEquipProxy.HandleEvents(pMsg)

    # Do not attach weapons if you are transforming.
    if pEquipChange.bySlotIdx == EQUIP_SLOT_TYPE_HAND or pEquipChange.bySlotIdx == EQUIP_SLOT_TYPE_SUB_WEAPON:
        if Logic_IsTransformGreatNamek(m_pSobObj):
            return

    if m_pEquipProxy:
        m_pEquipProxy.HandleEvents(pMsg)

def SobGotFocusEventHandler(self, pMsg) -> None:
    SetFocus()

def SobLostFocusEventHandler(self, pMsg) -> None:
    ReleaseFocus()

def SobQuestAcceptProposalNfy(self, pMsg) -> None:
    vOffset: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vOffset, 0.0, 0.0, 0.0)

    CreatePLChildEffect(NTL_VID_QUEST_ACCEPT_PROPOSAL, vOffset)

    SetBaseAnimation(NTL_ANI_QUEST_ACCEPT_PROPOSAL, False)

def SobQuestAcceptRewardNfy(self, pMsg) -> None:
    pRewardInfo = SNtlEventQuestAcceptReward_Nfy(pMsg.pData)

    vOffset: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vOffset, 0.0, 0.0, 0.0)

    pQuestAgency = CNtlSLGlobal.GetInstance().GetSobAvatar().GetQuestAgency()
    if None == pQuestAgency:
        return

    pQCtrl = CDboTSCQCtrl( pQuestAgency.FindProgressTrigger( pRewardInfo.sTSKey.tID ) )

    if pQCtrl:
        pEffectName = None
        match pQCtrl.GetGradeType():
            case eGRADE_TYPE_EASY:
                pEffectName = NTL_VID_QUEST_ACCEPT_REWARD_01
            break
            case eGRADE_TYPE_NORMAL:
                pEffectName = NTL_VID_QUEST_ACCEPT_REWARD_02
            break
            case eGRADE_TYPE_HARD:
                pEffectName = NTL_VID_QUEST_ACCEPT_REWARD_03
            break
            case eGRADE_TYPE_VERY_HARD:
                pEffectName = NTL_VID_QUEST_ACCEPT_REWARD_04
            break

        if pEffectName:
            CreatePLChildEffect( pEffectName, vOffset, True )

    SetBaseAnimation(NTL_ANI_QUEST_ACCEPT_REWARD, False)

def SobSubWeaponActiveEventHandler(self, pMsg) -> None:
    if m_pEquipProxy:
        m_pEquipProxy.HandleEvents(pMsg)

def SobSubWeaponDeActiveEventHandler(self, pMsg) -> None:
    if m_pEquipProxy:
        m_pEquipProxy.HandleEvents(pMsg)

def SobConvertClass(self, pMsg) -> None:
    # 이펙트를 표시한다.
    pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_CLASS_CHANGE)
    if pEffect:
        m_pCharacter.AttachWorldPos(pEffect, ZeroAxis)

def SobChangeAdult(self, pMsg) -> None:
    # 스케쥴 로딩을 끈다.
    GetNtlResourceManager().SetLoadScheduling(False)

    # 변신 해제등을 위해서 캐릭터가 체인지 되기 전에 호출한다.
    if m_pDecorationProxy:
        m_pDecorationProxy.HandleEvents(pMsg)

    m_pEquipProxy.DetachConvertClassEquipItem()

    # character create
    ChangeModel(CreatePLCharacter(False), True, True)

    if m_pUIPcStatusWnd:
        m_pUIPcStatusWnd.pUIEquipProxy.DetachConvertClassEquipItem()
        DeleteUIPcStatusWndCamera()
        DeleteUIPcStatusWndCharacter()

        m_pUIPcStatusWnd.pPLCharacter = CreatePLCharacter(True)
        m_pUIPcStatusWnd.pPLCharacter.SetVisible(False)

        uiPLFlags = m_pUIPcStatusWnd.pPLCharacter.GetFlags()
        m_pUIPcStatusWnd.pPLCharacter.SetFlags(uiPLFlags | NTL_PLEFLAG_DUMMY)

        vPos: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)
        m_pUIPcStatusWnd.pPLCharacter.SetPosition(vPos)
        m_pUIPcStatusWnd.pPLCharacter.SetBaseAnimation(NML_IDLE_LOOP, 0.0, True)

        CreateUIPcStatusWndCamera()
        m_pUIPcStatusWnd.pUIEquipProxy.AttachConvertClassEquipItem(m_pUIPcStatusWnd.pPLCharacter)

    if m_pUIPcDogiWnd:
        m_pUIPcDogiWnd.pUIEquipProxy.DetachConvertClassEquipItem()
        DeleteUIPcDogiCamera()
        DeleteUIPcDogiCharacter()

        m_pUIPcDogiWnd.pPLCharacter = CreatePLCharacter(True)
        m_pUIPcDogiWnd.pPLCharacter.SetVisible(False)

        uiPLFlags = m_pUIPcDogiWnd.pPLCharacter.GetFlags()
        m_pUIPcDogiWnd.pPLCharacter.SetFlags(uiPLFlags | NTL_PLEFLAG_DUMMY)

        vPos: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)
        m_pUIPcDogiWnd.pPLCharacter.SetPosition(vPos)
        m_pUIPcDogiWnd.pPLCharacter.SetBaseAnimation(NML_IDLE_LOOP, 0.0, True)

        CreateUIPcDogiCamera()
        m_pUIPcDogiWnd.pUIEquipProxy.AttachConvertClassEquipItem(m_pUIPcDogiWnd.pPLCharacter)

    GetNtlResourceManager().SetLoadScheduling(True)

    # 이펙트를 표시한다.
    pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_CLASS_CHANGE)
    if pEffect:
        m_pCharacter.AttachWorldPos(pEffect, ZeroAxis)

    if m_pDecorationProxy:
        m_pDecorationProxy.SobChangeAdult(m_pCharacter)

# 모델 포인터를 변경한다. 원래 모델을 삭제하지는 않는다.
def ChangeModel(self, pCharacter, bEquipItem, bDeleteOrgModel) -> None:
    if m_pCharacter:
        m_pDecorationProxy.DetachConvertClassEquipItem()

    # 원래 모델 삭제 유무
    if bDeleteOrgModel:
        GetSceneManager().DeleteEntity(m_pCharacter)

    m_pCharacter = pCharacter

    vPos = m_pSobObj.GetPosition()
    vDir = m_pSobObj.GetDirection()
    SetPosition(vPos)
    SetDirection(vDir)

    if m_pDecorationProxy:
        m_pDecorationProxy.AttachConvertClassEquipItem(m_pCharacter)

    if bEquipItem:
        # 아이템 장착
        m_pEquipProxy.AttachConvertClassEquipItem(m_pCharacter)

def ChangeUIModel(self, pCharacter) -> None:
    if None == pCharacter:
        return

    if m_pUIPcStatusWnd:
        m_pUIPcStatusWnd.pPLCharacter = pCharacter

        vLookAt = m_pUIPcStatusWnd.pPLCharacter.GetFaceCameraLookAt()
        vCamPos = m_pUIPcStatusWnd.pPLCharacter.GetFaceCameraPos()

        m_pUIPcStatusBarCamera.SetCameraPosition(vCamPos, vLookAt)  #/< Camera Transform

def ChangeUIModel_Dogi(self, pCharacter) -> None:
    if None == pCharacter:
        return

    if m_pUIPcDogiWnd:
        m_pUIPcDogiWnd.pPLCharacter = pCharacter

def NotifyStateEnter(self, uiStateId) -> None:
    if m_pEquipProxy:
        m_pEquipProxy.NotifyOwnerStateEnter(uiStateId)

    if uiStateId == NTL_FSMSID_PRIVATESHOP:
        EnableVisible(False)
        m_pPrivateShopProxy = NTL_NEW CNtlSobCharPrivateShopProxy
        m_pPrivateShopProxy.SetData(m_pSobObj, m_pCharacter)

def NotifyStateExit(self, uiOldState, uiNewState) -> None:
    SetAnimSpeed(1.0)

    if m_pEquipProxy:
        m_pEquipProxy.NotifyOwnerStateExit(uiOldState, uiNewState)

    if uiOldState == NTL_FSMSID_PRIVATESHOP:
        EnableVisible(True)
        if m_pPrivateShopProxy:
            NTL_DELETE(m_pPrivateShopProxy)

def UIPcStatusWndRender(self) -> "RwTexture":
    if m_pUIPcStatusWnd == None:
        return None

    pCameraFrame = RwCameraGetFrame(m_pUIPcStatusWnd.pUICamera.GetCamera())
    pMatCam = RwFrameGetMatrix( pCameraFrame )
    matOrg = *pMatCam
    RwMatrixRotate(pMatCam, YAxis, m_pUIPcStatusRotate.fAngle, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate( pMatCam )
    RwFrameUpdateObjects( pCameraFrame )

    m_pUIPcStatusWnd.pUICamera.RenderTexture(m_pUIPcStatusWnd.pPLCharacter)

    *pMatCam = matOrg
    RwMatrixUpdate(pMatCam)

    return m_pUIPcStatusWnd.pUICamera.GetTexture()

def UIPcStatusBarRender(self) -> "RwTexture":
    if m_pUIPcStatusBarCamera == None:
        return None

    m_pUIPcStatusBarCamera.RenderTexture(m_pUIPcStatusWnd.pPLCharacter)

    return m_pUIPcStatusBarCamera.GetTexture()

def UIPcDogiWndRender(self) -> "RwTexture":
    if m_pUIPcDogiWnd == None:
        return None

    pCameraFrame = RwCameraGetFrame(m_pUIPcDogiWnd.pUICamera.GetCamera())
    pMatCam = RwFrameGetMatrix( pCameraFrame )
    matOrg = *pMatCam
    RwMatrixRotate(pMatCam, YAxis, m_pUIPcDogiRotate.fAngle, rwCOMBINEPOSTCONCAT)
    RwMatrixUpdate( pMatCam )
    RwFrameUpdateObjects( pCameraFrame )

    m_pUIPcDogiWnd.pUICamera.RenderTexture(m_pUIPcDogiWnd.pPLCharacter)

    *pMatCam = matOrg
    RwMatrixUpdate(pMatCam)

    return m_pUIPcDogiWnd.pUICamera.GetTexture()

def SetInkThickness(self, fValue=1.2 */) -> None:
    m_fInkThickness = fValue

    if m_pCharacter:
        m_pCharacter.SetInkThickness(fValue * m_fWeightInk)

def SetInkColor(self, byRed, byGreen, byBlue) -> None:
    if not m_pCharacter:
        return

    # 초사이야인 변신중이면 Ink Color는 흰색이다.
    if byRed + byGreen + byBlue == 0 and Logic_GetPlayerRace(m_pSobObj) == RACE_HUMAN and Logic_IsTransform(m_pSobObj):
        byRed = byGreen = byBlue = 255

    m_pCharacter.SetInkColor(byRed, byGreen, byBlue)

def SetInkThicknessWeight(self, fWeightValue) -> None:
    m_fWeightInk = fWeightValue

    if m_pCharacter:
        m_pCharacter.SetInkThickness(m_fInkThickness * m_fWeightInk)

def EnableProxySystemVisible(self, bVisible) -> None:
    CNtlSobProxy.EnableProxySystemVisible(bVisible)

    if bVisible:
        bCurrVisible = m_pSobObj.IsVisible()
        if m_pPrivateShopProxy:
            bCurrVisible = False

        EnableVisible(bCurrVisible)
    else:
        EnableVisible(False)

def EnablePlayerNameVisible(self, bVisible) -> None:
    if m_pDecorationProxy:
        m_pDecorationProxy.EnablePlayerNameVisible(bVisible)

def GetActiveSubWeapon(self) -> "RwBool":
    if m_pEquipProxy:
        return m_pEquipProxy.GetActiveSubWeapon()

    return False

def CreatePLChildEffect(self, pKey, pAttachBoneName, vOffset=ZeroAxis */, bIgnoreVisible=False */, fEffectScale=0 */) -> "CNtlPLEntity":
    pPLEntity = CNtlSobProxy.CreatePLChildEffect(pKey, bIgnoreVisible)
    if pPLEntity == None:
        return None

    if m_pCharacter == None or pAttachBoneName == None:
        return pPLEntity

    Scale: "RwV3d" = None
    Scale.x = 0.
    Scale.y = 0.
    Scale.z = 0.

    if fEffectScale > 0.:
        Scale.x = fEffectScale
        Scale.y = fEffectScale
        Scale.z = fEffectScale

    Helper_AttachBone(m_pCharacter, pPLEntity, pAttachBoneName, ZeroAxis, Scale)

    return pPLEntity

# offset position에 attach시키면서 effect 생성.
def CreatePLChildEffect(self, pKey, vOffset, bIgnoreVisible=False */, bApplyRotate=False */) -> "CNtlPLEntity":
    pPLEntity = CNtlSobProxy.CreatePLChildEffect(pKey, bIgnoreVisible)
    if pPLEntity == None:
        return None

    if m_pCharacter == None:
        return pPLEntity

    Helper_AttachWorldPos(m_pCharacter, pPLEntity, vOffset, bApplyRotate)

    return pPLEntity

def AddWorld(self) -> None:

    if m_pCharacter:
        m_pCharacter.AddWorld()

    if m_pEquipProxy:
        m_pEquipProxy.AddWorld()

    if m_pDecorationProxy:
        m_pDecorationProxy.AddWorld()


    if m_pUIPcStatusWnd:
        if m_pUIPcStatusWnd.pPLCharacter:
            m_pUIPcStatusWnd.pPLCharacter.AddWorld()

        if m_pUIPcStatusWnd.pUIEquipProxy:
            m_pUIPcStatusWnd.pUIEquipProxy.AddWorld()

    if m_pUIPcDogiWnd:
        if m_pUIPcDogiWnd.pPLCharacter:
            m_pUIPcDogiWnd.pPLCharacter.AddWorld()

        if m_pUIPcDogiWnd.pUIEquipProxy:
            m_pUIPcDogiWnd.pUIEquipProxy.AddWorld()

def RemoveWorld(self) -> None:
    if m_pDecorationProxy:
        m_pDecorationProxy.RemoveWorld()

    if m_pEquipProxy:
        m_pEquipProxy.RemoveWorld()

    if m_pCharacter:
        m_pCharacter.RemoveWorld()

    if m_pUIPcStatusWnd:
        if m_pUIPcStatusWnd.pUIEquipProxy:
            m_pUIPcStatusWnd.pUIEquipProxy.RemoveWorld()

        if m_pUIPcStatusWnd.pPLCharacter:
            m_pUIPcStatusWnd.pPLCharacter.RemoveWorld()

    if m_pUIPcDogiWnd:
        if m_pUIPcDogiWnd.pUIEquipProxy:
            m_pUIPcDogiWnd.pUIEquipProxy.RemoveWorld()

        if m_pUIPcDogiWnd.pPLCharacter:
            m_pUIPcDogiWnd.pPLCharacter.RemoveWorld()


def SetPosition(self, pPos) -> None:
    if m_pCharacter:
        m_pCharacter.SetPosition(pPos)
        if m_pPitchAngleProxy:
            m_pPitchAngleProxy.ReCalcAngle(m_pSobObj, m_pCharacter)

def SetDirection(self, pDir) -> None:
    if m_pCharacter:
        pActor = CNtlSobActor( m_pSobObj )

        if pActor and (Logic_IsBus( pActor ) or Logic_IsVehicleDriver( pActor ) or pActor.IsAirMode()):
            RwReal fXAngle, fYAngle
            CNtlMath.LineToAngleXY( pDir, fXAngle, fYAngle )
            m_pCharacter.SetAngleX( fXAngle )
            m_pCharacter.SetAngleY( fYAngle )
        else:
            fAngle = CNtlMath.LineToAngleY(pDir)
            m_pCharacter.SetAngleY(fAngle)

            if m_pPitchAngleProxy:
                m_pPitchAngleProxy.ReCalcAngle(m_pSobObj, m_pCharacter)

def SetAngleY(self, fAngle) -> None:
    if m_pCharacter == None:
        return

    m_pCharacter.SetAngleY(fAngle)
    vDir = m_pCharacter.GetDirection()
    m_pSobObj.SetDirection(vDir)

def SetDeltaAngleY(self, fAngle) -> None:
    if m_pCharacter == None:
        return

    vDir = m_pSobObj.GetDirection()
    fCurrAngle = CNtlMath.LineToAngleY(vDir)
    fCurrAngle += fAngle
    m_pCharacter.SetAngleY(fCurrAngle)

    vDir = m_pCharacter.GetDirection()
    m_pSobObj.SetDirection(vDir)

def SetAngleX(self, fAngle) -> None:
    if m_pCharacter == None:
        return

    m_pCharacter.SetAngleX(fAngle)
    vDir = m_pCharacter.GetDirection()
    m_pSobObj.SetDirection(vDir)

def SetDeltaAngleX(self, fAngle) -> None:
    if m_pCharacter == None:
        return

    vDir = m_pSobObj.GetDirection()
    fCurrAngle = CNtlMath.LineToAngleX(vDir)
    fCurrAngle += fAngle

    if fabsf(fCurrAngle) < 60.:  # NTL_MAX_HEADING_ANGLE_X
        m_pCharacter.SetAngleX(fCurrAngle)

        vDir = m_pCharacter.GetDirection()
        m_pSobObj.SetDirection(vDir)

def SetScale(self, fScale) -> None:
    if m_pCharacter:
        m_pCharacter.SetScale(fScale)

    if m_pDecorationProxy:
        m_pDecorationProxy.SetScale(fScale)

def SetAlpha(self, byAlpha) -> None:
    if m_pCharacter:
        m_pCharacter.SetAlpha(byAlpha)

    if m_pEquipProxy:
        m_pEquipProxy.SetAlpha(byAlpha)

    if m_pDecorationProxy:
        m_pDecorationProxy.SetAlpha(byAlpha)

    CNtlSobProxy.SetAlpha(byAlpha)

def SetColor(self, byRed, byGreen, byBlue) -> None:
    if m_pCharacter:
        m_pCharacter.SetColor(byRed, byGreen, byBlue)

    if m_pEquipProxy:
        m_pEquipProxy.SetColor(byRed, byGreen, byBlue)

    CNtlSobProxy.SetColor(byRed, byGreen, byBlue)

def CreatePLCharacter(self, bNotShading) -> "CNtlPLCharacter":
    NTL_FUNCTION("CNtlSobCharProxy::CreatePLCharacter")

    pModelKey = None
    pSobAttr = m_pSobObj.GetSobAttr()

    byClass = PC_CLASS_HUMAN_FIGHTER
    byRace = RACE_HUMAN
    byGender = GENDER_MALE
    byFace = DEF_ITEM_START
    byHair = DEF_ITEM_START
    byHairColor = DEF_ITEM_START
    bySkinColor = DEF_ITEM_START
    bPcFlag = True
    bIsAdult = False

    pSobActor = CNtlSobActor( m_pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_SOCIAL:
        pSobSocialAttr = CNtlSobSocialAttr(pSobAttr)

        byClass = pSobSocialAttr.GetClass()
        byRace = pSobSocialAttr.GetRace()
        byGender = pSobSocialAttr.GetGender()
        pModelKey = pSobSocialAttr.GetModelName()
        byFace = pSobSocialAttr.GetFace()
        byHair = pSobSocialAttr.GetHair()
        byHairColor = pSobSocialAttr.GetHairColor()
        bySkinColor = pSobSocialAttr.GetSkinColor()
        bIsAdult = pSobSocialAttr.IsAdult()
    else:
        if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
            pSobLifeAttr = CNtlSobLifeAttr(pSobAttr)
            pModelKey = pSobLifeAttr.GetModelName()

        bPcFlag = False

    sParam: "SPLCharacterCreateParam" = None

    vPos = m_pSobObj.GetPosition()
    sParam.pPos = vPos
    sParam.uiSerialId = m_pSobObj.GetSerialID()
    sParam.bPcFlag = bPcFlag
    sParam.uiClass = byClass
    sParam.uiRace = byRace
    sParam.uiGender = byGender
    sParam.uiFaceType = byFace
    sParam.uiHeadType = byHair
    sParam.uiHeadColorType = byHairColor
    sParam.uiSkinColorType = bySkinColor
    sParam.bNotShadingFlag = bNotShading
    sParam.bIsAdult = bIsAdult

    #	DBO_WARNING_MESSAGE("CREATE MODEL: " << pModelKey);
    pPLCharacter: "CNtlPLCharacter" = None
    pPLCharacter = CNtlPLCharacter(GetSceneManager().CreateEntity(PLENTITY_CHARACTER, pModelKey, sParam))
    NTL_ASSERT(pPLCharacter, "Character proxy is NULL  : " << pModelKey)
    pPLCharacter.SetSerialID(m_pSobObj.GetSerialID())

    # Monster일 경우 resize picking box를 flag를 setting 해 준다.
    if m_pSobObj.GetClassID() == SLCLASS_MONSTER:
        uiFlags = pPLCharacter.GetFlags()
        pPLCharacter.SetFlags(uiFlags | NTL_PLEFLAG_RESIZE_PICKING_BBOX)

    if m_bResLoaded:
        pPLCharacter.SetVisible(True)
    else:
        pPLCharacter.SetVisible(False)

    NTL_RETURN(pPLCharacter)

def DeletePLCharacter(self) -> None:
    # pl character destroy
    if m_pCharacter:
        GetSceneManager().DeleteEntity(m_pCharacter)
        m_pCharacter = None


def CreateEquipProxy(self, pMsg) -> None:
    m_pEquipProxy = NTL_NEW CNtlSobCharEquipProxy
    m_pEquipProxy.SetData(m_pSobObj, m_pCharacter, False)
    m_pEquipProxy.HandleEvents(pMsg)



def DeleteEquipProxy(self) -> None:
    if m_pEquipProxy:
        NTL_DELETE(m_pEquipProxy)

def CreateDecorationProxy(self, pMsg) -> None:
    m_pDecorationProxy = NTL_NEW CNtlSobCharDecorationProxy

    pSobBaseCreate = SNtlEventSobBaseCreate( pMsg.pData )
    if pSobBaseCreate.uiClassId == SLCLASS_PLAYER:
        pSobPlayerCreate = pMsg.pData
        SetEmblemFactor(pSobPlayerCreate.pPcBrief.sMark.byMarkMain, pSobPlayerCreate.pPcBrief.sMark.byMarkMainColor, pSobPlayerCreate.pPcBrief.sMark.byMarkInLine, pSobPlayerCreate.pPcBrief.sMark.byMarkInColor, pSobPlayerCreate.pPcBrief.sMark.byMarkOutLine, pSobPlayerCreate.pPcBrief.sMark.byMarkOutColor)

    m_pDecorationProxy.SetData(m_pSobObj, m_pCharacter)


def DeleteDecorationProxy(self) -> None:
    if m_pDecorationProxy:
        NTL_DELETE(m_pDecorationProxy)

def CreateUIPcStatusWndCharacter(self) -> None:
    m_pUIPcStatusWnd = NTL_NEW SUICharacter
    m_pUIPcStatusWnd.pPLCharacter = CreatePLCharacter(True)
    m_pUIPcStatusWnd.pPLCharacter.SetVisible(False)

    uiPLFlags = m_pUIPcStatusWnd.pPLCharacter.GetFlags()
    m_pUIPcStatusWnd.pPLCharacter.SetFlags(uiPLFlags | NTL_PLEFLAG_DUMMY)

    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)
    m_pUIPcStatusWnd.pPLCharacter.SetPosition(vPos)
    m_pUIPcStatusWnd.pPLCharacter.SetBaseAnimation(NML_IDLE_LOOP, 0.0, True)

    m_pUIPcStatusRotate = NTL_NEW SUIPcStatusRotate
    m_pUIPcStatusRotate.bLeftRot = False
    m_pUIPcStatusRotate.bRightRot = False
    m_pUIPcStatusRotate.fAngle = 0.0

def DeleteUIPcStatusWndCharacter(self) -> None:
    if m_pUIPcStatusWnd and m_pUIPcStatusWnd.pPLCharacter:
        GetSceneManager().DeleteEntity(m_pUIPcStatusWnd.pPLCharacter)
        m_pUIPcStatusWnd.pPLCharacter = None

def CreateUIPcStatusWndEquipPLItem(self) -> None:
    m_pUIPcStatusWnd.pUIEquipProxy = NTL_NEW CNtlSobCharEquipProxy
    m_pUIPcStatusWnd.pUIEquipProxy.SetData(m_pSobObj, m_pUIPcStatusWnd.pPLCharacter, True)

    *m_pUIPcStatusWnd.pUIEquipProxy = *m_pEquipProxy

def DeleteUIPcStatusWndEquipPLItem(self) -> None:
    if m_pUIPcStatusWnd and m_pUIPcStatusWnd.pUIEquipProxy:
        NTL_DELETE(m_pUIPcStatusWnd.pUIEquipProxy)

def CreateUIPcStatusWndCamera(self) -> None:
    m_pUIPcStatusWnd.pUICamera = NTL_NEW CNtlPLCameraRenderTexture
    m_pUIPcStatusWnd.pUICamera.Create(512, 512, 386, 512)

    fHeight = m_pUIPcStatusWnd.pPLCharacter.GetHeight()
    vPos = m_pUIPcStatusWnd.pPLCharacter.GetPosition()
    vPos.y += fHeight*0.5

    RwV3d vCamPos, vLookAt

    RwV3dAssignMacro(vLookAt, vPos)
    CNtlMath.MathRwV3dAssign(vCamPos, vPos.x, vPos.y, vPos.z + fHeight)

    m_pUIPcStatusWnd.pUICamera.SetCameraPosition(vCamPos, vLookAt)  #/< Camera Transform


    # pc status bar camera
    m_pUIPcStatusBarCamera = NTL_NEW CNtlPLCameraRenderTexture
    m_pUIPcStatusBarCamera.Create(128, 128, 128, 128)
    vLookAt = m_pUIPcStatusWnd.pPLCharacter.GetFaceCameraLookAt()
    vCamPos = m_pUIPcStatusWnd.pPLCharacter.GetFaceCameraPos()
    m_pUIPcStatusBarCamera.SetCameraPosition(vCamPos, vLookAt)  #/< Camera Transform

def DeleteUIPcStatusWndCamera(self) -> None:
    if m_pUIPcStatusWnd and m_pUIPcStatusWnd.pUICamera:
        m_pUIPcStatusWnd.pUICamera.Destroy()
        NTL_DELETE(m_pUIPcStatusWnd.pUICamera)

    if m_pUIPcStatusBarCamera:
        m_pUIPcStatusBarCamera.Destroy()
        NTL_DELETE(m_pUIPcStatusBarCamera)

def CreateUIPcDogiCharacter(self) -> None:
    m_pUIPcDogiWnd = NTL_NEW SUICharacter
    m_pUIPcDogiWnd.pPLCharacter = CreatePLCharacter(True)
    m_pUIPcDogiWnd.pPLCharacter.SetVisible(False)

    uiPLFlags = m_pUIPcDogiWnd.pPLCharacter.GetFlags()
    m_pUIPcDogiWnd.pPLCharacter.SetFlags(uiPLFlags | NTL_PLEFLAG_DUMMY)

    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)
    m_pUIPcDogiWnd.pPLCharacter.SetPosition(vPos)
    m_pUIPcDogiWnd.pPLCharacter.SetBaseAnimation(NML_IDLE_LOOP, 0.0, True)

    m_pUIPcDogiRotate = NTL_NEW SUIPcStatusRotate
    m_pUIPcDogiRotate.bLeftRot = False
    m_pUIPcDogiRotate.bRightRot = False
    m_pUIPcDogiRotate.fAngle = 0.0

def DeleteUIPcDogiCharacter(self) -> None:
    if m_pUIPcDogiWnd and m_pUIPcDogiWnd.pPLCharacter:
        GetSceneManager().DeleteEntity(m_pUIPcDogiWnd.pPLCharacter)
        m_pUIPcDogiWnd.pPLCharacter = None

def CreateUIPcDogiEquipPLItem(self) -> None:
    m_pUIPcDogiWnd.pUIEquipProxy = NTL_NEW CNtlSobCharEquipProxy
    m_pUIPcDogiWnd.pUIEquipProxy.SetData(m_pSobObj, m_pUIPcDogiWnd.pPLCharacter, True)

    *m_pUIPcDogiWnd.pUIEquipProxy = *m_pEquipProxy

def DeleteUIPcDogiEquipPLItem(self) -> None:
    if m_pUIPcDogiWnd and m_pUIPcDogiWnd.pUIEquipProxy:
        NTL_DELETE(m_pUIPcDogiWnd.pUIEquipProxy)

def CreateUIPcDogiCamera(self) -> None:
    m_pUIPcDogiWnd.pUICamera = NTL_NEW CNtlPLCameraRenderTexture
    m_pUIPcDogiWnd.pUICamera.Create(512, 512, 386, 512)

    fHeight = m_pUIPcDogiWnd.pPLCharacter.GetHeight()
    vPos = m_pUIPcDogiWnd.pPLCharacter.GetPosition()
    vPos.y += fHeight * 0.5

    RwV3d vCamPos, vLookAt

    RwV3dAssignMacro(vLookAt, vPos)
    CNtlMath.MathRwV3dAssign(vCamPos, vPos.x, vPos.y, vPos.z + fHeight)

    m_pUIPcDogiWnd.pUICamera.SetCameraPosition(vCamPos, vLookAt)  #/< Camera Transform

def DeleteUIPcDogiCamera(self) -> None:
    if m_pUIPcDogiWnd and m_pUIPcDogiWnd.pUICamera:
        m_pUIPcDogiWnd.pUICamera.Destroy()
        NTL_DELETE(m_pUIPcDogiWnd.pUICamera)

def GetPLMainEntity(self) -> "CNtlPLEntity":
    return m_pCharacter

def SetBaseAnimation(self, uiAnimKey, bLoop=True*/, fStartTime=0.0*/) -> None:
    if m_pCharacter == None:
        return

    if m_pUIPcStatusWnd:
        if uiAnimKey == NML_IDLE_LOOP or uiAnimKey == NML_STAFF_IDLE_LOOP or uiAnimKey == NML_DGUN_IDLE_LOOP:
            uiCurrTargetAnimKey = m_pUIPcStatusWnd.pPLCharacter.GetCurBaseAnimKey()
            if uiAnimKey != uiCurrTargetAnimKey:
                m_pUIPcStatusWnd.pPLCharacter.SetBaseAnimation(uiAnimKey, 0.0, True)

    if m_pUIPcDogiWnd:
        if uiAnimKey == NML_IDLE_LOOP or uiAnimKey == NML_STAFF_IDLE_LOOP or uiAnimKey == NML_DGUN_IDLE_LOOP:
            uiCurrTargetAnimKey = m_pUIPcDogiWnd.pPLCharacter.GetCurBaseAnimKey()
            if uiAnimKey != uiCurrTargetAnimKey:
                m_pUIPcDogiWnd.pPLCharacter.SetBaseAnimation(uiAnimKey, 0.0, True)

    if m_byAnimBlendNoneOneTime == 1:
        m_byAnimBlendNoneOneTime = 2
        m_pCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.0)
    elif m_byAnimBlendNoneOneTime == 2:
        m_byAnimBlendNoneOneTime = 0
        m_pCharacter.SetBlend(BLEND_TWEEN)

    if m_bRemoveColorChangeEffect:
        DetachColorChangeEffect()
        m_bRemoveColorChangeEffect = True

    m_pCharacter.SetBaseAnimation(uiAnimKey, fStartTime, bLoop)

def IsExistBaseAnimation(self, uiAnimKey) -> "RwBool":
    if m_pCharacter == None:
        return False

    return m_pCharacter.IsExistAnim(uiAnimKey)


def GetBaseAnimationKey(self) -> "RwUInt32":
    if m_pCharacter == None:
        return 0

    return m_pCharacter.GetCurBaseAnimKey()


def IsBaseAnimationEnd(self) -> "RwBool":
    if m_pCharacter == None:
        return CNtlSobProxy.IsBaseAnimationEnd()

    return m_pCharacter.GetBaseCurrentAnimEnd()

def SetAnimSpeed(self, fAniSpeed) -> None:
    if m_pCharacter == None:
        return

    m_pCharacter.SetAnimSpeed(fAniSpeed)

def GetAnimSpeed(self) -> "RwReal":
    if not m_pCharacter:
        return 1.0

    return m_pCharacter.GetAnimSpeed()

def SetAnimBlendNoneOneTime(self) -> None:
    m_byAnimBlendNoneOneTime = 1


def GetBonePosition(self, pBoneName) -> "RwV3d":
    pMat = m_pCharacter.GetBoneMatrix(pBoneName)
    if pMat == None:
        return CNtlSobProxy.GetBonePosition(pBoneName)

    return pMat.pos

def GetWeaponBonePosition(self, pBoneName) -> "RwV3d":
    if m_pEquipProxy == None:
        return CNtlSobProxy.GetWeaponBonePosition(pBoneName)

    return m_pEquipProxy.GetWeaponBonePosition(pBoneName)

def GetSubWeaponBonePosition(self, pBoneName) -> "RwV3d":
    if m_pEquipProxy == None:
        return CNtlSobProxy.GetSubWeaponBonePosition(pBoneName)

    return m_pEquipProxy.GetSubWeaponBonePosition(pBoneName)

# pl entity의 높이를 얻어온다.
def GetPLEntityHeight(self) -> "RwReal":
    if m_pPrivateShopProxy:
        return m_pPrivateShopProxy.GetHeight()

    return m_pCharacter.GetHeight()

# pl entity의 폭을 얻어온다.
def GetPLEntityWidth(self) -> "RwReal":
    return m_pCharacter.GetWidth()

# pl entity의 깊이을 얻어온다.
def GetPLEntityDepth(self) -> "RwReal":
    return m_pCharacter.GetDepth()

def GetPLEntityBaseScale(self) -> "RwReal":
    return m_pCharacter.GetBaseScale()


def EnableVisible(self, bEnable) -> None:
    # 투명상태 처리
    if bEnable and Logic_IsCondition(m_pSobObj, CHARCOND_FLAG_TRANSPARENT):
        if m_pSobObj.GetClassID() == SLCLASS_PLAYER:
            bEnable = False

    if IsProxySystemVisible():
        # 캐릭터는 로딩되지 않아도 그림자는 로딩되기 깨문에, 캐릭터와 별개로 처리한다. (by agebreak)
        if m_pDecorationProxy:
            m_pDecorationProxy.SetVisible(bEnable)

        if not m_bResLoaded:
            return

        CNtlSobProxy.EnableVisible(bEnable)

        if m_pCharacter:
            m_pCharacter.SetVisible(bEnable)

        if m_pEquipProxy:
            m_pEquipProxy.SetVisible(bEnable)
    else:
        if m_pDecorationProxy:
            m_pDecorationProxy.SetVisible(False)

        CNtlSobProxy.EnableVisible(False)

        if m_pCharacter:
            m_pCharacter.SetVisible(False)

        if m_pEquipProxy:
            m_pEquipProxy.SetVisible(False)


def EnablePicking(self, bEnable) -> None:
    if m_pCharacter:
        m_pCharacter.SetPicking(bEnable)

    if m_pEquipProxy:
        m_pEquipProxy.SetPicking(bEnable)

def EnableShadowRendering(self, bEnable) -> None:
    if m_pDecorationProxy:
        m_pDecorationProxy.SetShadowOnOff(bEnable)

def EnableHighlight(self, bEnable) -> None:
    m_bEnableHighlight = bEnable

    if not m_bEnableHighlight:
        if m_pCharacter:
            m_pCharacter.SetAddColor(0, 0, 0)

        if m_pFocusColorEffect:
            RemoveVisualSystemEffectColor(m_pFocusColorEffect)
            m_pFocusColorEffect = None

def CreateElapsedController(self, fLifeTime, fWeightValue) -> None:
    CNtlSobProxy.CreateElapsedController(fLifeTime, fWeightValue)

    if m_pCharacter:
        m_pCharacter.CreateWeightElapsedController(fLifeTime, fWeightValue)

    if m_pDecorationProxy:
        m_pDecorationProxy.CreateWeightElapsedController(fLifeTime, fWeightValue)

    #
    # // 일단은 attach된 entity만 control 조정한다.
    # // 여기는 attach된 entity외에 attach 되지 않으면서, character 가 생성한 entity도 찾을 수 있는 방법인데,
    # // attach된 entity와 겹칠 수 있다... 또한 모든 effect를 검색하므로 속도가 저하될 수 있다. (형석)
    # // 기존에 출력된 effect에 elapsed control setting
    # if(GetNtlSobElapsedControlManager()->GetControlFactor(m_pSobObj, fLifeTime, fWeightValue))
    # {
    # SERIAL_HANDLE hSerialId = m_pSobObj->GetSerialID();
    # CNtlPLVisualManager *pVisualManager = reinterpret_cast<CNtlPLVisualManager*>( GetSceneManager() );
    # CNtlPLRenderGroup *pGroup = pVisualManager->FindInstanceGroup(PLENTITY_EFFECT);
    # if(pGroup)
    # {
    # CNtlPLEntity *pPLEffect;
    # CNtlPLRenderGroup::MapEntity::iterator it;
    # CNtlPLRenderGroup::MapEntity *pMapEntities = pGroup->GetEntities();
    #
    # for(it = pMapEntities->begin(); it != pMapEntities->end(); ++it)
    # {
    # pPLEffect = (*it).second;
    # if(pPLEffect->GetSerialID() == hSerialId)
    # {
    # pPLEffect->CreateWeightElapsedController(fLifeTime, fWeightValue);
    # }
    # }
    # }
    # }


def DeleteElapsedController(self) -> None:
    CNtlSobProxy.DeleteElapsedController()

    if m_pCharacter:
        m_pCharacter.DeleteWeightElapsedController()

    if m_pDecorationProxy:
        m_pDecorationProxy.DeleteWeightElapsedController()


# mouse focus를 받았을 경우.
def SetFocus(self) -> None:
    # input enable 켜 있지 않으면?
    if not m_pSobObj.IsInput():
        return

    if m_pCharacter:
        if m_bEnableHighlight and not m_pFocusColorEffect:
            m_pFocusColorEffect = AddVisualSystemEffectColor(40, 40, 40, True)

# mouse focus를 읽어 버렸을 경우.
def ReleaseFocus(self) -> None:
    # input enable 켜 있지 않으면?
    if not m_pSobObj.IsInput():
        return

    if m_pCharacter:
        if m_pFocusColorEffect:
            RemoveVisualSystemEffectColor(m_pFocusColorEffect)
            m_pFocusColorEffect = None

def SetNameColor(self, pwcName, nameColor, pwcGuildName, guildColor, pwcTitleName, titlecolor) -> None:
    m_pDecorationProxy.SetNameColor(pwcName, nameColor, pwcGuildName, guildColor, pwcTitleName, titlecolor)

def SetNickNameColor(self, pwcNickName, nickNameColor) -> None:
    m_pDecorationProxy.SetNickNameColor( pwcNickName, nickNameColor )

def SetEmblemFactor(self, byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor) -> None:
    if m_pDecorationProxy:
        m_pDecorationProxy.SetEmblemFactor(byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor)

    if m_pEquipProxy:
        m_pEquipProxy.SetEmblemFactor(byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor)

    if m_pUIPcStatusWnd and m_pUIPcStatusWnd.pUIEquipProxy:
        m_pUIPcStatusWnd.pUIEquipProxy.SetEmblemFactor(byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor)

    if m_pUIPcDogiWnd and m_pUIPcDogiWnd.pUIEquipProxy:
        m_pUIPcDogiWnd.pUIEquipProxy.SetEmblemFactor(byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor)

def SetDecorationProxyAlpha(self, byAlpha) -> None:
    if m_pDecorationProxy:
        m_pDecorationProxy.SetAlpha(byAlpha)

def EnableDecorationProxyVisible(self, bShow) -> None:
    if m_pDecorationProxy:
        m_pDecorationProxy.SetVisible(bShow)

def PcStatusRotateLeft(self) -> None:
    if m_pUIPcStatusRotate == None:
        return

    m_pUIPcStatusRotate.bLeftRot = True
    m_pUIPcStatusRotate.bRightRot = False

def PcStatusRotateRight(self) -> None:
    if m_pUIPcStatusRotate == None:
        return

    m_pUIPcStatusRotate.bLeftRot = False
    m_pUIPcStatusRotate.bRightRot = True

def PcStatusRotateStop(self) -> None:
    if m_pUIPcStatusRotate == None:
        return

    m_pUIPcStatusRotate.bLeftRot = False
    m_pUIPcStatusRotate.bRightRot = False

def PcStatusRotateReset(self) -> None:
    if m_pUIPcStatusRotate == None:
        return

    m_pUIPcStatusRotate.bLeftRot = False
    m_pUIPcStatusRotate.bRightRot = False
    m_pUIPcStatusRotate.fAngle = 0.0

def PcStatusRotate(self, fDelta) -> None:
    if m_pUIPcStatusRotate == None:
        return

    m_pUIPcStatusRotate.fAngle -= fDelta

def PcDogiRotateLeft(self) -> None:
    if m_pUIPcDogiRotate == None:
        return

    m_pUIPcDogiRotate.bLeftRot = True
    m_pUIPcDogiRotate.bRightRot = False

def PcDogiRotateRight(self) -> None:
    if m_pUIPcDogiRotate == None:
        return

    m_pUIPcDogiRotate.bLeftRot = False
    m_pUIPcDogiRotate.bRightRot = True

def PcDogiRotateStop(self) -> None:
    if m_pUIPcDogiRotate == None:
        return

    m_pUIPcDogiRotate.bLeftRot = False
    m_pUIPcDogiRotate.bRightRot = False

def PcDogiRotateReset(self) -> None:
    if m_pUIPcDogiRotate == None:
        return

    m_pUIPcDogiRotate.bLeftRot = False
    m_pUIPcDogiRotate.bRightRot = False
    m_pUIPcDogiRotate.fAngle = 0.

def PcDogiRotate(self, fDelta) -> None:
    if m_pUIPcDogiRotate == None:
        return

    m_pUIPcDogiRotate.fAngle -= fDelta

def SobDecorationNotify(self, pMsg) -> None:
    if not m_pDecorationProxy:
        return

    m_pDecorationProxy.HandleEvents(pMsg)

def GetScale(self) -> "RwReal":
    if not m_pCharacter:
        return 1.0

    return m_pCharacter.GetScale()

def AttachRPBonusEffect(self) -> None:
    # 이펙트 생성
    m_pDecorationProxy.AttachRPBonusEffect()

def DetachRPBonusEffect(self) -> None:
    # 이펙트 해제
    m_pDecorationProxy.DetachRPBonusEffect()

def CreateGuardEffect(self) -> None:
    #m_pDecorationProxy->CreateGuardEffect();
    mGrade = m_pEquipProxy.GetEquipItem(EQUIP_SLOT_TYPE_JACKET).byGrade  #get's jacket grade

    match mGrade:
        case (0):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_SUCCESS)
            break
        case (1):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_BLUE)
            break
        case (2):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_BLUE)
            break
        case (3):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_BLUE)
            break
        case (4):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_BLUE)
            break
        case (5):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_GREEN)
            break
        case (6):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_GREEN)
            break
        case (7):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_GREENT)
            break
        case (8):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_GREENT)
            break
        case (9):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_YELLOW)
            break
        case (10):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_YELLOW)
            break
        case (11):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_YELLOWT)
            break
        case (12):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_YELLOWT)
            break
        case (13):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_RED)
            break
        case (14):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_REDT)
            break
        case (15):
            m_pDecorationProxy.CreateGuardEffect(NTL_VID_GUARD_PURPLE)
            break


def DeleteGuardEffect(self) -> None:
    m_pDecorationProxy.DeleteGuardEffect(True)

def CreateRpChargeEffect(self) -> None:
    mGrade = m_pEquipProxy.GetEquipItem(EQUIP_SLOT_TYPE_PANTS).byGrade  #get's pants grade


    match mGrade:
        case (0):  #if no upgrades then it's a normal aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE)
            break
        case (1):  #if upgraded successfully once then it has a blue aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_BLUE)
            break
        case (2):  #if upgraded successfully twice then it still has a blue aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_BLUE)
            break
        case (3):  #if upgraded successfully three times then it still has a blue aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_BLUE)
            break
        case (4):  #if upgraded successfully four times then it still has a blue aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_BLUE)
            break
        case (5):  #if upgraded successfully 5 times then it has a green aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_GREEN)
            break
        case (6):  #if upgraded successfully 6 times then it has a green aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_GREEN)
            break
        case (7):  #if upgraded successfully 7 times then it has a refined green aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_GREENT)
            break
        case (8):  #if upgraded successfully 8 times then it has a refined green aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_GREENT)
            break
        case (9):  #if upgraded successfully 9 times then it has a yellow aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_YELLOW)
            break
        case (10):  #if upgraded successfully 10 times then it has a yellow aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_YELLOW)
            break
        case (11):  #if upgraded successfully 11 times then it has a refined yellow aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_YELLOWT)
            break
        case (12):  #if upgraded successfully 12 times then it has a refined yellow aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_YELLOWT)
            break
        case (13):  #if upgraded successfully 13 times then it has a red aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_RED)
            break
        case (14):  #if upgraded successfully 14 times then it has a refined red aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_REDT)
            break
        case (15):  #if upgraded successfully 15 times then it has a purple aura
            m_pDecorationProxy.CreateRpChargeEffect(NTL_VID_RP_CHARGE_PURPLE)
            break



def DeleteRpChargeEffect(self) -> None:
    m_pDecorationProxy.DeleteRpChargeEffect(True)

def SobPostEffectEventHandler(self, pMsg) -> None:
    pData = pMsg.pData
    pEventPostEffect = pData.pData
    pPLPostEffect = None

    if pEventPostEffect.eTarget == POST_EFFECT_TARGET_TYPE_SELF:
        if strlen(pEventPostEffect.szPCBoneName):
            pPLPostEffect = CreatePLChildEffect(pEventPostEffect.szPostEffectName, pEventPostEffect.szPCBoneName, pEventPostEffect.v3dOffset)
        else:
            pPLPostEffect = CreatePLChildEffect(pEventPostEffect.szPostEffectName, pEventPostEffect.v3dOffset)
    elif pEventPostEffect.eTarget == POST_EFFECT_TARGET_TYPE_TARGET:
        # 타겟이 대상인 경우에는 타겟에 이펙트 생성
        pSobTarget = GetNtlSobManager().GetSobObject(Logic_GetActorTargetSerialId(m_pSobObj))
        if not pSobTarget:
            return

        vTargetOffset = pEventPostEffect.v3dOffset
        vTargetOffset.y += GetPLEntityHeight() * pEventPostEffect.fTargetHeight
        pSobTarget.GetSobProxy().CreatePLChildEffect(pEventPostEffect.szPostEffectName, vTargetOffset)

    if pPLPostEffect:
        # Center Fix Enable
        pPLPostEffect.SetPostEffect_CenterFixEnable(pEventPostEffect.bCenterFixEnable)

def SobColorChangeEventHandler(self, pMsg) -> None:
    pData = pMsg.pData
    pEvent = pData.pData

    DetachColorChangeEffect()

    match pEvent.eType:
        case COLOR_CHANGE_TYPE_START:
            SetInkColor(pEvent.colorEdge.red, pEvent.colorEdge.green, pEvent.colorEdge.blue)
        m_ppColorChangeEffect[0] = AddVisualSystemEffectColor(pEvent.colorBody.red, pEvent.colorBody.green, pEvent.colorBody.blue)
        m_ppColorChangeEffect[1] = AddVisualSystemEffectColor(pEvent.colorAdd.red, pEvent.colorAdd.green, pEvent.colorAdd.blue, True)
        m_bRemoveColorChangeEffect = False
        break
        case COLOR_CHANGE_TYPE_END:
            break
        case COLOR_CHANGE_TYPE_ANIM:
            SetInkColor(pEvent.colorEdge.red, pEvent.colorEdge.green, pEvent.colorEdge.blue)
        m_ppColorChangeEffect[0] = AddVisualSystemEffectColor(pEvent.colorBody.red, pEvent.colorBody.green, pEvent.colorBody.blue)
        m_ppColorChangeEffect[1] = AddVisualSystemEffectColor(pEvent.colorAdd.red, pEvent.colorAdd.green, pEvent.colorAdd.blue, True)
        m_bRemoveColorChangeEffect = True
        break

def GetEquipItem(self, bySlotIdx) -> "SEquipItem":
    return m_pEquipProxy.GetEquipItem(bySlotIdx)

def CreateEquipItem(self, uiTblId, bySlotIdx, byGrade) -> None:
    if m_pEquipProxy:
        m_pEquipProxy.CreateEquipItem(uiTblId, bySlotIdx, byGrade)

def DeleteEquipItem(self, bySlotIdx) -> None:
    if m_pEquipProxy:
        m_pEquipProxy.DeleteEquipItem(bySlotIdx)

def SetVisibleEquipItem(self, bVisible, bySlotIdx) -> None:
    if m_pEquipProxy:
        m_pEquipProxy.SetVisible(bVisible, bySlotIdx)

def DetachColorChangeEffect(self) -> None:
    SetInkColor(0, 0, 0)

    if m_ppColorChangeEffect[0]:
        RemoveVisualSystemEffectColor(m_ppColorChangeEffect[0])
    if m_ppColorChangeEffect[1]:
        RemoveVisualSystemEffectColor(m_ppColorChangeEffect[1])

    m_ppColorChangeEffect[0] = None
    m_ppColorChangeEffect[1] = None
    UpdateSystemEffectColor(0.0)

def SetStoneMaterial(self, bApply) -> None:
    if not m_pCharacter:
        return

    m_pCharacter.SetPetrifyMaterial(bApply)

def SetSkillCancel(self) -> None:
    if not m_pCharacter:
        return

    m_pCharacter.OnAfterAnimEventRun()
