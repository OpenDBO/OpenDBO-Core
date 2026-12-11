# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMCharActStateBase.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMCharActStateBase.cpp` (1537 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMCharActStateBase import *  # noqa: F403 (it is fine)

# shared
from NtlResultCode import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlAnimEventData import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMCharActEventProc import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSlGlobal import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLVisualLogic import *  # noqa: F403 (it is fine)

def __init__(self):
    # event handler function link
    m_mapEventFunc[g_EventActionMapSitAndStand.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionSitAndStand
    m_mapEventFunc[g_EventActionMapJump.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapJump
    m_mapEventFunc[g_EventActionMapAirJump.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapAirJump
    m_mapEventFunc[g_EventActionMapSkillUse.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapSkillUse
    m_mapEventFunc[g_EventActionMapHTBUse.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapHTBUse
    m_mapEventFunc[g_EventActionMapItemUse.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapItemUse
    m_mapEventFunc[g_EventActionMapSocialUse.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapSocialUse
    m_mapEventFunc[g_EventActionMapPrivateShopOpen.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapPrivateShopOpen
    m_mapEventFunc[g_EventActionMapCharging.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapCharging
    m_mapEventFunc[g_EventActionMapBlocking.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapBlocking
    m_mapEventFunc[g_EventActionMapAutoFollow.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcActionMapAutoFollow

    m_mapEventFunc[g_EventTerrainClick.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcInputTerrainClick
    m_mapEventFunc[g_EventKeyboardMove.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcInputKeyboardMove
    m_mapEventFunc[g_EventKeyboardMoveStop.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcInputKeyboardMoveStop
    m_mapEventFunc[g_EventMouseDashMove.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcInputMouseDashMove
    m_mapEventFunc[g_EventKeyboardDashMove.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcInputKeyboardDashMove
    m_mapEventFunc[g_EventAirDashMove.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcInputAirDashMove
    m_mapEventFunc[g_EventAirAccelMove.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcInputAirAccelMove
    m_mapEventFunc[g_EventAvatarAirUpDown.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcAvatarAirUpDown
    m_mapEventFunc[g_EventInputChangeHeading.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcInputChangeHeading

    m_mapEventFunc[g_EventSobMove.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobMove
    m_mapEventFunc[g_EventSobSecondDestMove.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobSecondDestMove
    m_mapEventFunc[g_EventSobSplineMove.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobSplineMove
    m_mapEventFunc[g_EventSobDash.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobDash
    m_mapEventFunc[g_EventSobFollowMove.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobFollowMove
    m_mapEventFunc[g_EventSobMoveStop.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobMoveStop
    m_mapEventFunc[g_EventSobJump.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobJump
    m_mapEventFunc[g_EventSobJumpDirection.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobJumpDirection
    m_mapEventFunc[g_EventSobJumpEnd.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobJumpEnd
    m_mapEventFunc[g_EventSobSit.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobSit
    m_mapEventFunc[g_EventSobDirectPlay.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobDirectPlay
    m_mapEventFunc[g_EventSobAnimPlay.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobAnimPlay
    m_mapEventFunc[g_EventSobPrivateShop.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobPrivateShop
    m_mapEventFunc[g_EventPrivateShopState.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobPrivateShopState
    m_mapEventFunc[g_EventSobPushingNfy.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobPushingNfy
    m_mapEventFunc[g_EventSobAirJump.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobAirJump
    m_mapEventFunc[g_EventSobAirAccel.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobAirAccel

    m_mapEventFunc[g_EventSobTargetSelect.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobTargetSelect
    m_mapEventFunc[g_EventSobAttackSelect.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobAttackSelect
    m_mapEventFunc[g_EventSobAttack.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobAttack
    m_mapEventFunc[g_EventSobSpecialAttack.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobSpecialAttack
    m_mapEventFunc[g_EventSobAttacked.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobAttacked
    m_mapEventFunc[g_EventSobHit.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobHit
    m_mapEventFunc[g_EventSobSkillCancel.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobSkillCancel
    m_mapEventFunc[g_EventSobSkillCasting.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobSkillCasting
    m_mapEventFunc[g_EventSobSkillAction.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobSkillAction
    m_mapEventFunc[g_EventSobSkillActioned.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobSkillActioned

    m_mapEventFunc[g_EventSobHTBSkillAction.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobHTBSkillAction
    m_mapEventFunc[g_EventSobSocialAction.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobSocialAction
    m_mapEventFunc[g_EventSobItemCancel.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobItemCancel
    m_mapEventFunc[g_EventSobItemCasting.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobItemCasting
    m_mapEventFunc[g_EventSobFainting.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobFainting
    m_mapEventFunc[g_EventWeightTime.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcSobWeightTime

    m_mapEventFunc[g_EventAfterEffectRemainTimeNfy.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcAfterEffectRemainTime
    m_mapEventFunc[g_EventSobCondConfused.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcCondConfused
    m_mapEventFunc[g_EventSobCondTerror.Get_pEventId()] = CNtlFSMCharActStateBase.EventProcCondTerror
    m_mapEventFunc[g_EventSobTransformSequela.Get_pEventId()] = CNtlFSMCharActStateBase.EventSobTransformSequela

def Create(self) -> "RwBool":
    return CNtlFSMStateBase.Create()

def Destroy(self) -> None:
    CNtlFSMStateBase.Destroy()

def Enter(self) -> None:
    CNtlFSMStateBase.Enter()

def Exit(self) -> None:
    CNtlFSMStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::HandleEvents")

    CNtlFSMStateBase.HandleEvents(pMsg)

    it = m_mapEventFunc.find(pMsg.Id)
    if it != m_mapEventFunc.end():
        uiRes = (self.*(*it).second)(pMsg)
        NTL_RETURN(uiRes)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def Clone(self, pState) -> None:
    CNtlFSMStateBase.Clone(pState)

def EventProcActionSitAndStand(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionSitAndStand")

    if GetFlags() & NTL_FSMSF_NOT_SIT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcActionMapJump(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapJump")

    if GetFlags() & NTL_FSMSF_NOT_JUMP:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActActionMapJump(m_pActor, SNtlEventActionMapJump( pMsg.pData ), self)

    Finish()
    SetNextStateId(NTL_FSMSID_JUMP)
    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcActionMapAirJump(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapAirJump")

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActActionMapAirJump(m_pActor, SNtlEventActionMapAirJump(pMsg.pData), self)

    Finish()
    SetNextStateId(NTL_FSMSID_AIR_JUMP)
    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcActionMapSkillUse(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapSkillUse")

    if GetFlags() & NTL_FSMSF_NOT_SKILLUSE:
        CNtlSLEventGenerator.SysMsg(m_pActor.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        CNtlSLEventGenerator.SysMsg(m_pActor.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    #
    pSkillUse = SNtlEventActionMapSkillUse(pMsg.pData)

    # skill 사용 effect 출력
    Logic_SkillUseVisualEffect(m_pActor, pSkillUse.hSkillSerialId)

    # Event 처리
    FSMEvent_CharActActionMapSkillUse(m_pActor, pSkillUse)

    if Logic_IsNotFollowMoveSkill(m_pActor, pSkillUse.bySkillSlotIdx):
        SetNextStateId(NTL_FSMSID_SKILL_READY)
    else:
        if pSkillUse.hSerialId == pSkillUse.hTargetSerialId:
            SetNextStateId(NTL_FSMSID_SKILL_READY)
        else:
            SetNextStateId(NTL_FSMSID_SKILL_FOLLOW)

    Finish()

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcActionMapHTBUse(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapHTBUse")

    if GetFlags() & NTL_FSMSF_NOT_SKILLUSE:
        CNtlSLEventGenerator.SysMsg(m_pActor.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        CNtlSLEventGenerator.SysMsg(m_pActor.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pHTBUse = SNtlEventActionMapHTBUse(pMsg.pData)

    FSMEvent_CharActActionMapHTBUse(m_pActor, pHTBUse)

    SetNextStateId(NTL_FSMSID_HTB_FOLLOW)

    Finish()
    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcActionMapItemUse(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapItemUse")

    # Disabled by daneos: So we can use items while being stunned/paralyzed etc..
    # if(GetFlags() & NTL_FSMSF_NOT_SKILLUSE)
    # {
    # CNtlSLEventGenerator::SysMsg(m_pActor->GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE");
    #
    # NTL_RETURN(NTL_FSM_EVENTRES_BLOCK);
    # }

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        CNtlSLEventGenerator.SysMsg(m_pActor.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pItemUse = SNtlEventActionMapItemUse(pMsg.pData)
    if pItemUse.byCastingTime > 0:
        SetNextStateId(NTL_FSMSID_ITEM_READY)

        Finish()
        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcActionMapSocialUse(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapSocialUse")

    if GetFlags() & NTL_FSMSF_NOT_SOCIALUSE:
        CNtlSLEventGenerator.SysMsg(m_pActor.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        CNtlSLEventGenerator.SysMsg(m_pActor.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActActionMapSocialUse(m_pActor, SNtlEventActionMapSocialUse( pMsg.pData ))

    Finish()
    SetNextStateId(NTL_FSMSID_SOCIAL_ACTION)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcActionMapPrivateShopOpen(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapSocialUse")

    if GetFlags() & NTL_FSMSF_NOT_SOCIALUSE:
        CNtlSLEventGenerator.SysMsg(m_pActor.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        CNtlSLEventGenerator.SysMsg(m_pActor.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcActionMapCharging(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapCharging")

    if GetFlags() & NTL_FSMSF_NOT_SKILLUSE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pCharging = SNtlEventActionMapCharging( pMsg.pData )
    if pCharging.bStartOrEnd:
        Finish()
        SetNextStateId(NTL_FSMSID_CHARGING)
    else:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcActionMapBlocking(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapBlocking")

    if GetFlags() & NTL_FSMSF_NOT_SKILLUSE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pBlocking = SNtlEventActionMapBlocking( pMsg.pData )
    if pBlocking.bStartOrEnd:
        Finish()
        SetNextStateId(NTL_FSMSID_BLOCKING)
    else:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcActionMapAutoFollow(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapAutoFollow")

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetStateId() == NTL_FSMSID_FOLLOW:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        pAutoFollow = SNtlEventActionMapAutoFollow(pMsg.pData)
        if pAutoFollow.hTargetSerialId == pCtrlStuff.hTargetSerialId:
            NTL_RETURN(NTL_FSM_EVENTRES_PASS)

    FSMEvent_CharActActionMapAutoFollow(m_pActor, SNtlEventActionMapAutoFollow(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_FOLLOW)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcInputTerrainClick(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcTerrainClick")

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActTerrainClick(m_pActor, SNtlEventTerrainClick(pMsg.pData))

    # 현재 이동상태가 아니면.
    uiStateId = GetStateId()
    if uiStateId == NTL_FSMSID_MOVE or uiStateId == NTL_FSMSID_SWIMMING:
        # behavior data를 update한다.
        UpdateBehavior()
    else:
        Finish()

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()

        vPos = m_pActor.GetPosition()
        sHStuff: "SWorldHeightStuff" = None
        if Logic_IsSwimmingActor(m_pActor, vPos, sHStuff):
            pMoveStuff.byForm = NTL_MOVEFORM_SWIMMING
            SetNextStateId(NTL_FSMSID_SWIMMING)
        else:
            if m_pActor.IsAirMode():
                pMoveStuff.byForm = NTL_MOVEFORM_FLY
            else:
                pMoveStuff.byForm = NTL_MOVEFORM_GROUND

            SetNextStateId(NTL_FSMSID_MOVE)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)


def EventProcInputKeyboardMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcKeyboardMove")

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pKeyboardMove = SNtlEventKeyboardMove(pMsg.pData)

    if GetStateId() == NTL_FSMSID_MOVE:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        if pMoveStuff.byType == NTL_MOVETARGET_DIR and pKeyboardMove.byMoveFlags == pMoveStuff.byMoveFlags:
            if pKeyboardMove.bAvatarAngleChange:
                m_pActor.SetAngleY(pKeyboardMove.fAvatarAngleY)

            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActKeyboardMove(m_pActor, pKeyboardMove)

    uiStateId = GetStateId()

    if uiStateId == NTL_FSMSID_MOVE or uiStateId == NTL_FSMSID_SWIMMING:
        # behavior data를 update한다.
        UpdateBehavior()
    else:  # 현재 이동상태가 아니면.
        Finish()

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()

        vPos = m_pActor.GetPosition()
        sHStuff: "SWorldHeightStuff" = None
        if Logic_IsSwimmingActor(m_pActor, vPos, sHStuff):
            pMoveStuff.byForm = NTL_MOVEFORM_SWIMMING
            SetNextStateId(NTL_FSMSID_SWIMMING)
        else:
            if m_pActor.IsAirMode():
                pMoveStuff.byForm = NTL_MOVEFORM_FLY
            else:
                pMoveStuff.byForm = NTL_MOVEFORM_GROUND

            SetNextStateId(NTL_FSMSID_MOVE)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcInputKeyboardMoveStop(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcKeyboardMoveStop")

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)



    FSMEvent_CharActKeyboardMoveStop(m_pActor)

    Finish()
    SetNextStateId(NTL_FSMSID_IDLE)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcInputKeyboardDashMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcKeyboardDashMove")

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActKeyboardDashMove(m_pActor, SNtlEventKeyboardDashMove(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_DASH)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcInputMouseDashMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcMouseDashMove")

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActMouseDashMove(m_pActor, SNtlEventMouseDashMove(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_DASH)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcInputAirDashMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcInputAirDashMove")

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    bUpdateMove = FSMEvent_CharActAirDashMove(m_pActor, SNtlEventAirDashMove(pMsg.pData))

    if not bUpdateMove:
        NTL_RETURN(NTL_FSM_EVENTRES_PASS)  # pass, so we sent packet to the server

    Finish()
    SetNextStateId(NTL_FSMSID_AIR_ACCEL)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcInputAirAccelMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcInputAirAccelMove")

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    bUpdateMove = FSMEvent_CharActAirAccelMove(m_pActor, SNtlEventAirAccelMove(pMsg.pData))

    if not bUpdateMove:
        NTL_RETURN(NTL_FSM_EVENTRES_PASS)  # pass, so we sent packet to the server

    Finish()
    SetNextStateId(NTL_FSMSID_AIR_ACCEL)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcAvatarAirUpDown(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcAvatarAirUpDown")

    # tw: the key is kept in the behavior data, the air move tilts the flight with it while moving.
    # Standing in the air it flies straight up/down, releasing the key stops it.
    pAirUpDown = SNtlEventAvatarAirUpDown(pMsg.pData)
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    if pAirUpDown == None or pBeData == None:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pBeData.SetAirUpDown(pAirUpDown.byUpDown)

    pMoveStuff = pBeData.GetMoveStuff()

    match GetStateId():
        case NTL_FSMSID_IDLE:
            if m_pActor.IsAirMode() and pAirUpDown.byUpDown != AVATAR_AIR_UPDOWN_NONE:
                sKeyboardMove: "SNtlEventKeyboardMove" = None
                memset(sKeyboardMove, 0, len(sKeyboardMove))
                sKeyboardMove.byMoveFlags = (pAirUpDown.byUpDown == AVATAR_AIR_UPDOWN_UP) ? NTL_MOVE_HEIGHT_UP : NTL_MOVE_HEIGHT_DOWN

                FSMEvent_CharActKeyboardMove(m_pActor, sKeyboardMove)

                Finish()
                SetNextStateId(NTL_FSMSID_MOVE)
                NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
        break

        case NTL_FSMSID_AIR_JUMP:
            if pAirUpDown.byUpDown == AVATAR_AIR_UPDOWN_NONE:
                pMoveStuff.byType = NTL_MOVETARGET_NONE

                Finish()
                SetNextStateId(NTL_FSMSID_IDLE)
                NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
        break

        case NTL_FSMSID_MOVE:
            if pAirUpDown.byUpDown == AVATAR_AIR_UPDOWN_NONE and (pMoveStuff.byMoveFlags == NTL_MOVE_HEIGHT_UP or pMoveStuff.byMoveFlags == NTL_MOVE_HEIGHT_DOWN):
                pMoveStuff.byMoveFlags = NTL_MOVE_NONE

                Finish()
                SetNextStateId(NTL_FSMSID_IDLE)
                NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
        break

    NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

def EventProcInputChangeHeading(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcInputChangeHeading")

    pChangeHeading = SNtlEventInputChangeHading( pMsg.pData )

    if GetFlags() & NTL_FSMSF_NOT_CAHNGE_HEADING:
        pChangeHeading.bSuccess = False
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_INPUT:
        pChangeHeading.bSuccess = False
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if not pChangeHeading.bSoothing:
        m_pActor.SetDeltaAngleY(pChangeHeading.fDeltaAngleY)

        if pChangeHeading.bSetAngleX:
            m_pActor.SetDeltaAngleX(pChangeHeading.fDeltaAngleX)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActInputChangeHeading(m_pActor, pChangeHeading)

    Finish()
    SetNextStateId(NTL_FSMSID_SMOOTH_HEADING)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

#/ Sob Object를 클릭했을때 호출된다.
def EventProcSobTargetSelect(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobTargetSelect")

    pSobTargetSelect = SNtlEventSobTargetSelect(pMsg.pData)

    # Let's never erase it.
    # target One guy stops while moving ... (Aug 24, 2007)
    # Because of me, people are struggling.
    if m_pActor.GetSerialID() == pSobTargetSelect.hSerialId:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if not pSobTargetSelect.bFollow:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    uiFlags = GetFlags()
    if (uiFlags & NTL_FSMSF_NOT_ATTACK_CAN) or (uiFlags & NTL_FSMSF_NOT_MOVE):
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pSobTargetActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pSobTargetSelect.hSerialId) )
    if not pSobTargetActor:
        NTL_RETURN(NTL_FSM_EVENTRES_PASS)

    if Logic_IsCommunityActor(pSobTargetActor):
        FSMEvent_CharActSobTargetSelect(m_pActor, pSobTargetSelect)

        # Do not FOLLOW if you are in a community distance, but do it in the AvatarController (by agebreak 2008.01.22)
        if Logic_InFollowRange(GetNtlSLGlobal().GetSobAvatar(), pSobTargetActor, Logic_GetCommunityRange(pSobTargetActor)):
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
        else:
            Finish()
            SetNextStateId(NTL_FSMSID_FOLLOW)
            NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcSobAttackSelect(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobAttackSelect")

    if GetFlags() & NTL_FSMSF_NOT_ATTACK_CAN:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pSobAttackSelect = SNtlEventSobAttackSelect(pMsg.pData)

    pSobTarActor = CNtlSobActor(GetNtlSobManager().GetSobObject(pSobAttackSelect.hSerialId))
    NTL_ASSERT(pSobTarActor, __FUNCTION__ << __LINE__ << "SobTargetActor Is NULL!")
    if not pSobTarActor:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    # Let's not get rid of it.....
    # direciton 이 0, 0, 0 나온다.. (2006. 6. 16)
    # Because of me, people are stunned.
    if m_pActor.GetSerialID() == pSobAttackSelect.hSerialId:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    # When it is equal to existing target
    if pCtrlStuff.hTargetSerialId == pSobTarActor.GetSerialID():
        if GetFlags() & NTL_FSMSF_SKIP_ATTACK_CLICK:
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if Logic_IsCommunityActor(pSobTarActor):
        FSMEvent_CharActSobAttackSelect(m_pActor, pSobAttackSelect)

        Finish()
        SetNextStateId(NTL_FSMSID_FOLLOW)
    else:
        FSMEvent_CharActSobAttackSelect(m_pActor, pSobAttackSelect)
        Finish()

        # CNtlSobAvatar* pAvatar = GetNtlSLGlobal()->GetSobAvatar();
        #
        # if (Logic_InFollowRange(pAvatar, pSobTarActor, Logic_GetAttackRange(pAvatar, pSobAttackSelect->hSerialId)))
        # SetNextStateId(NTL_FSMSID_FIGHTING_POSE);
        # else
        SetNextStateId(NTL_FSMSID_FIGHTING_FOLLOW)

    # if (GetNextStateId() == NTL_FSMSID_FIGHTING_FOLLOW || GetNextStateId() == NTL_FSMSID_FIGHTING_POSE)
    # {
    # if (GetStateId() == NTL_FSMSID_SKILL_READY || GetStateId() == NTL_FSMSID_SKILL_CASTING)
    # NTL_RETURN(NTL_FSM_EVENTRES_PASS);
    # }

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcSobMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobMove")

    FSMEvent_CharActSobMove(m_pActor, SNtlEventSobMove(pMsg.pData))
    Finish()
    SetNextStateId(NTL_FSMSID_MOVE)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobSecondDestMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobSecondDestMove")

    FSMEvent_CharActSobSecondDestMove(m_pActor, SNtlEventSobSecondDestMove(pMsg.pData))
    Finish()
    SetNextStateId(NTL_FSMSID_MOVE)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobSplineMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobSplineMove")

    FSMEvent_CharActSobSplineMove(m_pActor, SNtlEventSobSplineMove(pMsg.pData))
    Finish()
    SetNextStateId(NTL_FSMSID_MOVE)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcSobDash(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobDash")

    FSMEvent_CharActSobDash(m_pActor, SNtlEventSobDash(pMsg.pData))
    Finish()
    SetNextStateId(NTL_FSMSID_DASH)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcSobFollowMove(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobFollowMove")

    if GetFlags() & NTL_FSMSF_NOT_MOVE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pFollowMove = SNtlEventSobFollowMove(pMsg.pData)
    if pFollowMove.byReason == DBO_MOVE_FOLLOW_SKILL_ATTACK:
        FSMEvent_CharActSobSkillFollowMove(m_pActor, pFollowMove)
        Finish()
        SetNextStateId(NTL_FSMSID_SKILL_FOLLOW)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
    elif pFollowMove.byReason == DBO_MOVE_FOLLOW_AUTO_ATTACK:
        FSMEvent_CharActSobFightingFollowMove(m_pActor, pFollowMove)
        Finish()
        SetNextStateId(NTL_FSMSID_FIGHTING_FOLLOW)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
    else:
        FSMEvent_CharActSobFollowMove(m_pActor, pFollowMove)
        Finish()
        SetNextStateId(NTL_FSMSID_FOLLOW)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcSobMoveStop(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobMoveStop")

    pMoveStop = SNtlEventSobMoveStop( pMsg.pData )

    FSMEvent_CharActSobMoveStop(m_pActor, pMoveStop)
    Finish()

    SetNextStateId(NTL_FSMSID_ADJUSTMOVE)

    #   RwReal fLen = CNtlMath::GetLength(m_pActor->GetPosition(), pMoveStop->vLoc);
    #if(fLen >= 0.0f)
    #{
    #	SetNextStateId(NTL_FSMSID_ADJUSTMOVE);
    #}
    #else
    #{
    #	Behavior_AdjustPositionJumping(m_pActor, &pMoveStop->vLoc);
    #	m_pActor->SetDirection(&pMoveStop->vDir);
    #}

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobAttack(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobAttack")

    if GetFlags() & NTL_FSMSF_NOT_ATTACK_STATE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActAttack(m_pActor, SNtlEventSobAttack(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_FIGHTING)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobSpecialAttack(self, pMsg) -> "RwUInt32":
    pSpecialAttack = SNtlEventSobSpecialAttack(pMsg.pData)

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = pSpecialAttack.hDefenderSerialId


    sHit: "SHitStuff" = None
    sHit.Reset()
    sHit.uiAttr.bitBlocking = DBO_GUARD_TYPE_INVALID

    if pSpecialAttack.byAttackResult == BATTLE_ATTACK_RESULT_HIT:
        sHit.uiAttr.bitResult = NTL_ATTACK_RESULT_SUCCESS
    elif pSpecialAttack.byAttackResult == BATTLE_ATTACK_RESULT_CRITICAL_HIT:
        sHit.uiAttr.bitResult = NTL_ATTACK_RESULT_SUCCESS
        sHit.uiAttr.bitCritical = NTL_ATTACK_ATTR_CRITICAL
    elif pSpecialAttack.byAttackResult == BATTLE_ATTACK_RESULT_DODGE:
        sHit.uiAttr.bitResult = NTL_ATTACK_RESULT_DODGE
    elif pSpecialAttack.byAttackResult == BATTLE_ATTACK_RESULT_BLOCK:
        sHit.uiAttr.bitResult = NTL_ATTACK_RESULT_BLOCK
        sHit.uiAttr.bitBlocking = DBO_GUARD_TYPE_DEFENCE
    elif pSpecialAttack.byAttackResult == BATTLE_ATTACK_RESULT_KNOCKDOWN:
        sHit.uiAttr.bitResult = NTL_ATTACK_RESULT_KNOCKDOWN
    elif pSpecialAttack.byAttackResult == BATTLE_ATTACK_RESULT_SLIDING:
        sHit.uiAttr.bitResult = NTL_ATTACK_RESULT_SLIDING
    elif pSpecialAttack.byAttackResult == BATTLE_ATTACK_RESULT_RESISTED:
        sHit.uiAttr.bitResult = NTL_ATTACK_RESULT_RESIST
    elif pSpecialAttack.byAttackResult == BATTLE_ATTACK_RESULT_IMMUNE:
        sHit.uiAttr.bitResult = NTL_ATTACK_RESULT_IMMUNE

    if pSpecialAttack.bySourceType == NTL_ATTACK_LOGIC_SKILL:
        sHit.hAttackerSerialId = pSpecialAttack.hAttackerSerialId
        sHit.hDefenderSerialId = pSpecialAttack.hDefenderSerialId
        sHit.sDamageStuff.iDamage = pSpecialAttack.uiDamage
        sHit.uiAttrLogicTblId = pSpecialAttack.sourceTblidx
        sHit.byShotType = BONE_CHARACTER
        sHit.bySubWeaponShotFlag = BONE_CHARACTER


    CNtlSLEventGenerator.SobHit(sHit.hDefenderSerialId, sHit)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcSobAttacked(self, pMsg) -> "RwUInt32":
    pAttacked = SNtlEventSobAttacked(pMsg.pData)
    m_pActor.SetLastAttackerID(pAttacked.hAttackerSerialId)  #/ last attacker 저장

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcSobHit(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobHit")

    pHit = SNtlEventSobHit(pMsg.pData)
    FSMEvent_CharActHit(m_pActor, pHit)

    LuaExec_Hurt(pHit.sHitStuff.hAttackerSerialId, pHit.sHitStuff.hDefenderSerialId, pHit.sHitStuff)

    # 타겟 마킹된 상태라면 해제한다.
    if m_pActor.GetSerialID() == Logic_GetTargetMarkingID():
        CNtlSLEventGenerator.SobTargetMarkRelease(m_pActor.GetSerialID())

    byResult = pHit.sHitStuff.uiAttr.bitResult
    if byResult == NTL_ATTACK_RESULT_HEALING or byResult == NTL_ATTACK_RESULT_BUFF or byResult == NTL_ATTACK_RESULT_STEAL:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if GetFlags() & NTL_FSMSF_NOT_STATECHANGE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if (GetFSMAgent()).GetServerState() == CHARSTATE_HTB:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if pHit.sHitStuff.uiAttr.bitBehavior == NTL_ATTACK_KNOCKDOWN:
        Finish()
        SetNextStateId(NTL_FSMSID_KNOCKDOWN)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

    if pHit.sHitStuff.uiAttr.bitBehavior == NTL_ATTACK_SLIDING:
        Finish()
        SetNextStateId(NTL_FSMSID_SLIDING)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

    if GetFlags() & NTL_FSMSF_NOT_HURT_STATE:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    Finish()
    SetNextStateId(NTL_FSMSID_HURT)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcSobSit(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobSit")

    if GetFlags() & NTL_FSMSF_NOT_SIT:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pSobSit = SNtlEventSobSit(pMsg.pData)

    if pSobSit.bSitDown and GetFlags() & NTL_FSMSF_SKIP_SITDOWN:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if not pSobSit.bSitDown and GetFlags() & NTL_FSMSF_SKIP_STANDUP:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActSit(m_pActor, pSobSit)

    Finish()

    if pSobSit.bSitDown:
        SetNextStateId(NTL_FSMSID_SITDOWN)
    else:
        SetNextStateId(NTL_FSMSID_STANDUP)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobDirectPlay(self, pMsg) -> "RwUInt32":
    pDirectPlay = SNtlEventSobDirectPlay(pMsg.pData)

    FSMEvent_CharActDirectPlay(m_pActor, pDirectPlay)

    SetNextStateId(NTL_FSMSID_DIRECTION)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobAnimPlay(self, pMsg) -> "RwUInt32":
    pAnimPlay = SNtlEventSobAnimPlay(pMsg.pData)

    FSMEvent_CharActAnimPlay(m_pActor, pAnimPlay)

    SetNextStateId(NTL_FSMSID_DIRECTION)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobPrivateShop(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobPrivateShop")

    pSobPrivateShop = SNtlEventSobPrivateShop(pMsg.pData)

    FSMEvent_CharActPrivateShop(m_pActor, pSobPrivateShop)

    Finish()
    SetNextStateId(NTL_FSMSID_PRIVATESHOP)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobPrivateShopState(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobPrivateShopState")

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)


def EventProcSobJump(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcActionMapJump")

    if GetFlags() & NTL_FSMSF_NOT_JUMP:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActJump(m_pActor, SNtlEventSobJump(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_JUMP)
    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobAirJump(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobAirJump")

    FSMEvent_CharActAirJump(m_pActor, SNtlEventSobAirJump(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_AIR_JUMP)
    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobAirAccel(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobAirAccel")

    bUpdateMove = FSMEvent_CharActAirAccel(m_pActor, SNtlEventSobAirAccel(pMsg.pData))

    if not bUpdateMove:
        NTL_RETURN(NTL_FSM_EVENTRES_PASS)  # pass, so we sent packet to the server

    Finish()
    SetNextStateId(NTL_FSMSID_AIR_ACCEL)
    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobJumpDirection(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobJumpDirection")

    pJumpDiection = SNtlEventSobJumpDirection( pMsg.pData )

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pJumpStuff = pBeData.GetJumpStuff()

    pJumpStuff.Reset()
    RwV3dAssignMacro(pJumpStuff.vJumpDir, pJumpDiection.vJumpDir)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcSobJumpEnd(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobJumpEnd")

    NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)


def EventProcSobSkillCancel(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobSkillCancel")

    Finish()

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobSkillCasting(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobSkillCasting")

    FSMEvent_CharActSkillCasting(m_pActor, SNtlEventSobSkillCasting(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_SKILL_CASTING)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobSkillAction(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobSkillAction")

    if GetStateId() == NTL_FSMSID_DESPAWN:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    FSMEvent_CharActSkillAction(m_pActor, SNtlEventSobSkillAction(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_SKILL_ACTION)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobSkillActioned(self, pMsg) -> "RwUInt32":
    pSkillActioned = SNtlEventSobSkillActioned(pMsg.pData)
    m_pActor.SetLastAttackerID(pSkillActioned.hAttackerSerialId)  #/ last attacker 저장

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcSobHTBSkillAction(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobHTBSkillAction")

    FSMEvent_CharActHTBSkillAction(m_pActor, SNtlEventSobHTBSkillAction(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_HTB)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobSocialAction(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobSocialAction")

    FSMEvent_CharActSocialAction(m_pActor, SNtlEventSobSocialAction(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_SOCIAL_ACTION)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobItemCancel(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobItemCancel")

    Finish()

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobItemCasting(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobItemCasting")

    FSMEvent_CharActItemCasting(m_pActor, SNtlEventSobItemCasting(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_ITEM_CASTING)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventProcSobFainting(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobFainting")

    FSMEvent_CharActFainting(m_pActor, SNtlEventSobFainting(pMsg.pData))

    Finish()
    SetNextStateId(NTL_FSMSID_FAINTING)

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)


def EventProcSobWeightTime(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStateBase::EventProcSobWeightTime")

    pSobWeightTime = SNtlEventWeightTime(pMsg.pData)
    pWeightTimeData = SEventWeightTime(pSobWeightTime.pData)

    GetNtlSobElapsedControlManager().CreateController(m_pActor, pWeightTimeData.fLifeTime, pWeightTimeData.fWeightValue)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcAfterEffectRemainTime(self, pMsg) -> "RwUInt32":
    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcCondConfused(self, pMsg) -> "RwUInt32":
    pData = pMsg.pData
    if pData.hSubject != m_pActor.GetSerialID():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pCharAgent = GetFSMAgent()

    if pData.bAffect and pData.hTargetSerialId != INVALID_SERIAL_ID:
        if not (pCharAgent.GetServerCondition() & CHARCOND_FLAG_CONFUSED):
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

        #pCharAgent->ConditionConfused(TRUE);

        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            CNtlSLEventGenerator.SobAttackSelect(pData.hTargetSerialId)
    else:
        #pCharAgent->ConditionConfused(FALSE);
        Finish()

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcCondTerror(self, pMsg) -> "RwUInt32":
    pData = pMsg.pData
    if pData.hSubject != m_pActor.GetSerialID():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pCharAgent = GetFSMAgent()

    if pData.bAffect:
        if not (pCharAgent.GetServerCondition() & CHARCOND_FLAG_TERROR):
            NTL_RETURN(NTL_FSM_EVENTRES_PASS)

        #pCharAgent->ConditionTerror(TRUE);

        # 1. 자신을 공격한 몹의 위치를 가져온다.
        pActor = GetNtlSobManager().GetSobObject(pData.hAttackerSerialId)
        if not pActor:
            NTL_RETURN(NTL_FSM_EVENTRES_PASS)

        # 2. 아바타의 현재 위치에서 몹과 반대쪽으로 달려간다. (최대 10m)
        vDest = m_pActor.GetPosition() - pActor.GetPosition()
        vDest.y = 0
        RwV3dNormalize(vDest, vDest)
        vDest = m_pActor.GetPosition() + vDest * DBO_MAX_TERROR_MOVEMENT_DISTANCE
        API_GetSLPacketGenerator().SendMouseMove(m_pActor.GetPosition(), vDest, m_pActor.GetServerSyncAvatarType())
        CNtlSLEventGenerator.SobDestMove(m_pActor.GetSerialID(), NTL_MOVE_FLAG_RUN, m_pActor.GetPosition(), vDest, 0)
    else:
        #pCharAgent->ConditionTerror(FALSE);
        Finish()

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def EventProcSobPushingNfy(self, pMsg) -> "RwUInt32":
    pData = pMsg.pData
    if pData.hSerialId != m_pActor.GetSerialID():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    # 현재 상태를 멈추고 Pushing상태로 전이한다.
    FSMEvent_CharActHit(m_pActor, pData.byAttackResult, pData.wAttackResultValue)  # Hit Effect및 데미지 출력

    if pData.byAttackResult == BATTLE_ATTACK_RESULT_DODGE:  # 회피
        pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
        bEquipedStaff = False
        if pItemTblData:
            bEquipedStaff = Logic_IsEquipedStaffWeapon(pItemTblData)

        if bEquipedStaff:
            m_pActor.GetSobProxy().SetBaseAnimation(BTL_STAFF_DODGE, False)
        else:
            m_pActor.GetSobProxy().SetBaseAnimation(BTL_DEF_DODGE, False)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    else:
        FSMEvent_CharActSobPushing(m_pActor, pData)

        SetNextStateId(NTL_FSMSID_PUSHING)
        Finish()

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

def EventSobTransformSequela(self, pMsg) -> "RwUInt32":
    # 아바타 전용 이벤트
    if m_pActor.GetClassID() != SLCLASS_AVATAR:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    SetNextStateId(NTL_FSMSID_SEQUELA)
    Finish()

    NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
