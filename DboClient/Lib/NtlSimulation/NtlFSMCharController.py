# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMCharController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMCharController.cpp` (2509 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMCharController import *  # noqa: F403 (it is fine)

#shared
from NtlMovement import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

#core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# DboTrigger
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlFSMUtil import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)
from NtlFSMEventQueuingHelper import *  # noqa: F403 (it is fine)
from NtlPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLVisualLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlClock import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetControllerId(SLCONTROLLER_PLYAER)

        m_pAutoCmdAI = None
        m_pSyncMsgAttacKBegin = NTL_NEW CNtlFSMSyncMsgAttackBegin
        m_pSyncMsgAttacKBegin.SetAvatarControlId(0)

        m_bAttackRangeCheck = False
        m_byKeyboardMoveFlags = NTL_MOVE_NONE
        m_bFallingEchoPending = False

        # event handler function link
        m_mapEventFunc[g_EventSobCreate.Get_pEventId()] = CNtlFSMPlayerController.SobCreateEventHandler
        m_mapEventFunc[g_EventSobServerUpdateState.Get_pEventId()] = CNtlFSMPlayerController.SobServerUpdateStateEventHandler

        m_mapEventFunc[g_EventActionMapHalt.Get_pEventId()] = CNtlFSMPlayerController.ActionMapHaltEventHandler
        m_mapEventFunc[g_EventActionMapSitAndStand.Get_pEventId()] = CNtlFSMPlayerController.ActionMapSitAndStandEventHandler
        m_mapEventFunc[g_EventActionMapJump.Get_pEventId()] = CNtlFSMPlayerController.ActionMapJumpEventHandler
        m_mapEventFunc[g_EventActionMapAirJump.Get_pEventId()] = CNtlFSMPlayerController.ActionMapAirJumpEventHandler
        m_mapEventFunc[g_EventActionMapSkillUse.Get_pEventId()] = CNtlFSMPlayerController.ActionMapSkillUseEventHandler
        m_mapEventFunc[g_EventActionMapHTBUse.Get_pEventId()] = CNtlFSMPlayerController.ActionMapHTBUseEventHandler
        m_mapEventFunc[g_EventActionMapItemUse.Get_pEventId()] = CNtlFSMPlayerController.ActionMapItemUseEventHandler
        m_mapEventFunc[g_EventActionMapSocialUse.Get_pEventId()] = CNtlFSMPlayerController.ActionMapSocialUseEventHandler
        m_mapEventFunc[g_EventActionMapPrivateShopOpen.Get_pEventId()] = CNtlFSMPlayerController.ActionMapPrivateShopOpenEventHandler
        m_mapEventFunc[g_EventActionMapCharging.Get_pEventId()] = CNtlFSMPlayerController.ActionMapChargingEventHandler
        m_mapEventFunc[g_EventActionMapAutoFollow.Get_pEventId()] = CNtlFSMPlayerController.ActionMapAutoFollowEventHandler

        m_mapEventFunc[g_EventTerrainClick.Get_pEventId()] = CNtlFSMPlayerController.TerrainClickEventHandler
        m_mapEventFunc[g_EventKeyboardMove.Get_pEventId()] = CNtlFSMPlayerController.KeyboardMoveEventHandler
        m_mapEventFunc[g_EventKeyboardMoveStop.Get_pEventId()] = CNtlFSMPlayerController.KeyboardMoveStopEventHandler
        m_mapEventFunc[g_EventMouseDashMove.Get_pEventId()] = CNtlFSMPlayerController.MouseDashMoveEventHandler
        m_mapEventFunc[g_EventKeyboardDashMove.Get_pEventId()] = CNtlFSMPlayerController.KeyboardDashMoveEventHandler
        m_mapEventFunc[g_EventAirDashMove.Get_pEventId()] = CNtlFSMPlayerController.AirDashMoveEventHandler
        m_mapEventFunc[g_EventAirAccelMove.Get_pEventId()] = CNtlFSMPlayerController.AirAccelMoveEventHandler
        m_mapEventFunc[g_EventInputChangeHeading.Get_pEventId()] = CNtlFSMPlayerController.InputChangeHeadingEventHandler
        m_mapEventFunc[g_EventSobTargetSelect.Get_pEventId()] = CNtlFSMPlayerController.SobTargetSelectEventHandler
        m_mapEventFunc[g_EventSobAttackSelect.Get_pEventId()] = CNtlFSMPlayerController.SobAttackSelectEventHandler
        m_mapEventFunc[g_EventSobSendAttackEnd.Get_pEventId()] = CNtlFSMPlayerController.SobSendAttackEndHandler

        m_mapEventFunc[g_EventSobFainting.Get_pEventId()] = CNtlFSMPlayerController.SobFaintingEventHandler

        # notify event handler function link
        m_mapNotifyEventFunc[g_EventActionMapJump.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapJumpEventHandler
        m_mapNotifyEventFunc[g_EventActionMapAirJump.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapAirJumpEventHandler
        m_mapNotifyEventFunc[g_EventActionMapCharging.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapChargingEventHandler
        m_mapNotifyEventFunc[g_EventActionMapBlocking.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapBlockingEventHandler
        m_mapNotifyEventFunc[g_EventActionMapSitAndStand.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapSitAndDownEventHandler
        m_mapNotifyEventFunc[g_EventActionMapSkillUse.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapSkillUseEventHandler
        m_mapNotifyEventFunc[g_EventActionMapSocialUse.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapSocialUseEventHandler
        m_mapNotifyEventFunc[g_EventActionMapPrivateShopOpen.Get_pEventId()]= CNtlFSMPlayerController.NotifyActionMapPrivateShopOpenEventHandler
        m_mapNotifyEventFunc[g_EventActionMapHTBUse.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapHTBUseEventHandler
        m_mapNotifyEventFunc[g_EventActionMapItemUse.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapItemUseEventHandler
        m_mapNotifyEventFunc[g_EventActionMapAutoFollow.Get_pEventId()] = CNtlFSMPlayerController.NotifyActionMapAutoFollowEventHandler

        m_mapNotifyEventFunc[g_EventInputChangeHeading.Get_pEventId()] = CNtlFSMPlayerController.NotifyInputChangeHeadingEventHandler
        m_mapNotifyEventFunc[g_EventSobSkillCancel.Get_pEventId()] = CNtlFSMPlayerController.NotifySobSkillCancelEventHandler
        m_mapNotifyEventFunc[g_EventTerrainClick.Get_pEventId()] = CNtlFSMPlayerController.NotifyTerrainClickEventHandler
        m_mapNotifyEventFunc[g_EventKeyboardMove.Get_pEventId()] = CNtlFSMPlayerController.NotifyKeyboardMoveEventHandler
        m_mapNotifyEventFunc[g_EventKeyboardMoveStop.Get_pEventId()] = CNtlFSMPlayerController.NotifyKeyboardMoveStopEventHandler
        m_mapNotifyEventFunc[g_EventMouseDashMove.Get_pEventId()] = CNtlFSMPlayerController.NotifyMouseDashMoveEventHandler
        m_mapNotifyEventFunc[g_EventKeyboardDashMove.Get_pEventId()] = CNtlFSMPlayerController.NotifyKeyboardDashMoveEventHandler
        m_mapNotifyEventFunc[g_EventAirDashMove.Get_pEventId()] = CNtlFSMPlayerController.NotifyAirDashMoveEventHandler
        m_mapNotifyEventFunc[g_EventAirAccelMove.Get_pEventId()] = CNtlFSMPlayerController.NotifyAirAccelMoveEventHandler
        m_mapNotifyEventFunc[g_EventAvatarAirUpDown.Get_pEventId()] = CNtlFSMPlayerController.NotifyAvatarAirUpDownEventHandler
        m_mapNotifyEventFunc[g_EventSobTargetSelect.Get_pEventId()] = CNtlFSMPlayerController.NotifySobTargetSelectEventHandler
        m_mapNotifyEventFunc[g_EventSobAttackSelect.Get_pEventId()] = CNtlFSMPlayerController.NotifySobAttackSelectEventHandler
        m_mapNotifyEventFunc[g_EventSobFollowMove.Get_pEventId()] = CNtlFSMPlayerController.NotifySobFollowMoveEventHandler
        m_mapNotifyEventFunc[g_EventSobHit.Get_pEventId()] = CNtlFSMPlayerController.NotifySobHitEventHandler
        m_mapNotifyEventFunc[g_EventSobSpecialAttack.Get_pEventId()] = CNtlFSMPlayerController.NotifySobSpecialAttackEventHandler
        m_mapNotifyEventFunc[g_EventSobAnimPlay.Get_pEventId()] = CNtlFSMPlayerController.NotifySobAnimPlayEventHandler


def __del__(self):
    if m_pSyncMsgAttacKBegin:
        NTL_DELETE(m_pSyncMsgAttacKBegin)

#//////////////////////////////////////////////////////////////////////////
#  des : auto command AI 객체 생성.
#  ------------------------------------------------------------------------
#  paramater :
#//////////////////////////////////////////////////////////////////////////

def CreateAutoCmdAI(self) -> None:
    if m_pAutoCmdAI:
        ReleaseAutoCmdAI()

    m_pAutoCmdAI = NTL_NEW CNtlFSMAutoFollowCmdAI(m_pActor)

#//////////////////////////////////////////////////////////////////////////
#  des : auto command AI 객체 삭제.
#  ------------------------------------------------------------------------
#  paramater :
#//////////////////////////////////////////////////////////////////////////

def ReleaseAutoCmdAI(self) -> None:
    if m_pAutoCmdAI:
        NTL_DELETE(m_pAutoCmdAI)

#//////////////////////////////////////////////////////////////////////////
#  des : auto command AI update.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : tick elapsed time.
#//////////////////////////////////////////////////////////////////////////


def UpdateAutoCmdAI(self, fElapsed) -> None:
    if m_pAutoCmdAI:
        m_pAutoCmdAI.Update(fElapsed)
        if m_pAutoCmdAI.IsFinish():
            NTL_DELETE(m_pAutoCmdAI)

#//////////////////////////////////////////////////////////////////////////
#  des : follow check function.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : tick elapsed time.
#//////////////////////////////////////////////////////////////////////////


def UpdateFollowCheck(self, fElapsed) -> None:
    if not m_pSyncMsgAttacKBegin.GetAttackBeginFlag() and m_bAttackRangeCheck:
        m_fRangeCheckTime += fElapsed
        if m_fRangeCheckTime >= 0.1:
            m_fRangeCheckTime = 0.0

            pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
            if not pCharActAgent.IsFightingMode():
                return

            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pCtrlStuff = pBeData.GetCtrlStuff()
            pTarSob = GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId)
            if pTarSob == None:
                return

            pCtrlStuff.fFollowRange = Logic_GetAttackRange(m_pActor, pCtrlStuff.hTargetSerialId)

            vPos = m_pActor.GetPosition()
            vTarPos = pTarSob.GetPosition()

            vSub: "RwV3d" = None
            RwV3dSubMacro(vSub, vTarPos, vPos)
            fLen = RwV3dLength(vSub)
            if fabs(pCtrlStuff.fFollowRange - fLen) < 0.1:
                return

            CNtlSLEventGenerator.SobStateTransition(m_pActor.GetSerialID(), NTL_FSMSID_FIGHTING_FOLLOW)

            # follow packet을 보낸다.
            if not pCharActAgent.IsFightingMode():
                pCharActAgent.SetFightingMode(True)
                API_GetSLPacketGenerator().SendCharToggleFighting(True, m_pActor.GetServerSyncAvatarType())

            API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_AUTO_ATTACK, m_pActor.GetServerSyncAvatarType())

#//////////////////////////////////////////////////////////////////////////
#  des : server state update function to analyze.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : update data structer.
#//////////////////////////////////////////////////////////////////////////

def ServerStateUpdateAnalysis(self, pServerState) -> "RwUInt32":

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
    byServerOldState = pCharActAgent.GetServerState()
    byServerState = pServerState.pState.sCharStateBase.byStateID

    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        # time clock setting
        if byServerState == CHARSTATE_SPAWNING or byServerState == CHARSTATE_TELEPORTING:
            API_GetGameClock().SetPause_AvatarTime(True, GetTickCount())
        else:
            if API_GetGameClock().IsPause_AvatarTime():
                API_GetGameClock().SetPause_AvatarTime(False, GetTickCount())

    # any other state means our falling is over, a later falling comes from the server
    if byServerState != CHARSTATE_FALLING:
        m_bFallingEchoPending = False

    match byServerState:
        case CHARSTATE_SPAWNING:
            if m_pActor.IsAirMode():
                m_pActor.SetAngleX(0)  # reset angle

            pCharState = pServerState.pState
            pSpawn = &pCharState.sCharStateDetail.sCharStateSpawning
            if pSpawn.byTeleportType == TELEPORT_TYPE_GAME_IN:
                return NTL_FSM_EVENTRES_BLOCK
            else:
                return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_STANDING:
            if byServerOldState == CHARSTATE_SITTING:
                CNtlSLEventGenerator.SobSit(m_pActor.GetSerialID(), False)
            elif byServerOldState == CHARSTATE_KNOCKDOWN or byServerOldState == CHARSTATE_STUNNED or byServerOldState == CHARSTATE_SLEEPING or byServerOldState == CHARSTATE_SLIDING or byServerOldState == CHARSTATE_CHARGING or byServerOldState == CHARSTATE_GUARD or byServerOldState == CHARSTATE_SANDBAG or byServerOldState == CHARSTATE_PRIVATESHOP or byServerOldState == CHARSTATE_OPERATING or byServerOldState == CHARSTATE_KEEPING_EFFECT or byServerOldState == CHARSTATE_PARALYZED:
                vPos = m_pActor.GetPosition()
                vDir = m_pActor.GetDirection()

                CNtlSLEventGenerator.SobStanding(m_pActor.GetSerialID(), vPos, vDir)
            elif byServerOldState == CHARSTATE_TELEPORTING:
                CNtlSLEventGenerator.SobStateTransition(m_pActor.GetSerialID(), NTL_FSMSID_CREATE)
            elif byServerOldState == CHARSTATE_DIRECT_PLAY or byServerOldState == CHARSTATE_RIDEON:
                return NTL_FSM_EVENTRES_PASS
            elif byServerOldState == CHARSTATE_FALLING:
                if m_pActor.IsAirMode():
                    pActAgent = CNtlFSMCharActAgent(m_pAgent)
                    pActAgent.SetAirMode(AIR_STATE_OFF)

                    m_pActor.SetAngleX(0)  # reset angle

                    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
                    pSobProxy.SetBaseAnimation(Logic_GetIdleAnimationID(m_pActor))
        return NTL_FSM_EVENTRES_BLOCK
        break
        case CHARSTATE_CHARGING:
            return NTL_FSM_EVENTRES_BLOCK
        break
        case CHARSTATE_GUARD:
            CNtlSLEventGenerator.BlockingNfy(True, 0)
        return NTL_FSM_EVENTRES_BLOCK
        break
        case CHARSTATE_SITTING:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_MOVING:
            return NTL_FSM_EVENTRES_BLOCK
        break
        case CHARSTATE_DESTMOVE:
            return NTL_FSM_EVENTRES_BLOCK
        break
        case CHARSTATE_DASH_PASSIVE:
            return NTL_FSM_EVENTRES_BLOCK
        break
        case CHARSTATE_FOLLOWING:
            return NTL_FSM_EVENTRES_BLOCK
        break
        case CHARSTATE_FALLING:
            # the falling we started ourself was already played, its echo would play the landing again (tw blocks it)
            if m_bFallingEchoPending:
                m_bFallingEchoPending = False
                return NTL_FSM_EVENTRES_BLOCK

        return NTL_FSM_EVENTRES_PASS  # pass, the server makes us fall (flight canceled, no AP left, ...)
        break
        case CHARSTATE_TELEPORTING:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_SLIDING:
            return NTL_FSM_EVENTRES_BLOCK
        break
        case CHARSTATE_KNOCKDOWN:
            return NTL_FSM_EVENTRES_PASS  # pass, so it will apply on ourself too
        break
        case CHARSTATE_STUNNED:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_SLEEPING:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_FOCUSING:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_CASTING:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_HTB:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_SANDBAG:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_CASTING_ITEM:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_FAINTING:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_PRIVATESHOP:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_DIRECT_PLAY:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_OPERATING:
            pOperation = &pServerState.pState.sCharStateDetail.sCharStateOperating
            CNtlSLEventGenerator.OperateObjectTimeBar(True, pOperation.dwOperateTime)
        return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_DESPAWNING:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_CAMPING:
            return NTL_FSM_EVENTRES_BLOCK
        break
        case CHARSTATE_LEAVING:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_RIDEON:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_KEEPING_EFFECT:
            return NTL_FSM_EVENTRES_PASS
        break
        case CHARSTATE_PARALYZED:
            return NTL_FSM_EVENTRES_PASS
        break

        case CHARSTATE_AIR_JUMP:
            return NTL_FSM_EVENTRES_BLOCK  # block, so we dont apply it on avatar
        break
        case CHARSTATE_AIR_DASH_ACCEL:
            # check if we switch from dash to accel
            if byServerOldState == CHARSTATE_AIR_DASH_ACCEL:
                pAirAccel = &pServerState.pState.sCharStateDetail.sCharStateAirAccel

                pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
                pMoveStuff = pBeData.GetMoveStuff()

                if pMoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_DASH and pAirAccel.byMoveFlag == NTL_MOVE_FLAG_FLY_ACCEL:
                    return NTL_FSM_EVENTRES_PASS

            return NTL_FSM_EVENTRES_BLOCK
        break

    return NTL_FSM_EVENTRES_BLOCK


#//////////////////////////////////////////////////////////////////////////
#  des : player controller를 update 한다.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : delta time.
#//////////////////////////////////////////////////////////////////////////

def Update(self, fElapsed) -> None:
    UpdateAutoCmdAI(fElapsed)
    m_pSyncMsgAttacKBegin.Update(GetActor(), fElapsed)
    UpdateFollowCheck(fElapsed)

#//////////////////////////////////////////////////////////////////////////
#  des : event 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message
#//////////////////////////////////////////////////////////////////////////

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::HandleEvents")

    it = m_mapEventFunc.find(pMsg.Id)
    if it != m_mapEventFunc.end():
        uiRes = (self.*(*it).second)(pMsg)
        NTL_RETURN(uiRes)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)


#//////////////////////////////////////////////////////////////////////////
#  des : sob create event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def SobCreateEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::SobCreateEventHandler")
    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : server update state event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def SobServerUpdateStateEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::SobServerUpdateStateEventHandler")

    pUpdateState = SNtlEventSobServerUpdateState(pMsg.pData)

    NTL_RETURN(ServerStateUpdateAnalysis(pUpdateState))

#//////////////////////////////////////////////////////////////////////////
#  des : action map halt event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapHaltEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapHaltEventHandler")

    ReleaseAutoCmdAI()

    NTL_RETURN(NTL_FSM_EVENTRES_QUEUING_REFRESH)


#//////////////////////////////////////////////////////////////////////////
#  des : action map sit and stand event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapSitAndStandEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapSitAndStandEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if pCharActAgent.IsFightingMode():
        pCharActAgent.SetFightingMode(False)
        API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : action map jump event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapJumpEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapJumpEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : action map air jump event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapAirJumpEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapAirJumpEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : action map skill use event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapSkillUseEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapSkillUseEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : action map HTB use event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapHTBUseEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapHTBUseEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : action map item use event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapItemUseEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapItemUseEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)


#//////////////////////////////////////////////////////////////////////////
#  des : action social use event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapSocialUseEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapSocialUseEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : action normal use event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapPrivateShopOpenEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapPrivateShopOpenEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)


#//////////////////////////////////////////////////////////////////////////
#  des : action charging event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapChargingEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapChargingEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)


#//////////////////////////////////////////////////////////////////////////
#  des : auto follow event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def ActionMapAutoFollowEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::ActionMapAutoFollowEventHandler")

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    pAutoFollow = SNtlEventActionMapAutoFollow( pMsg.pData )
    pTarSobObj = GetNtlSobManager().GetSobObject(pAutoFollow.hTargetSerialId)
    if pTarSobObj == None:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if m_pActor.GetSerialID() == pTarSobObj.GetSerialID():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if not (pTarSobObj.GetFlags() & SLFLAG_CAN_AUTO_FOLLOW_TARGET):
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)


#//////////////////////////////////////////////////////////////////////////
#  des : action mouse dash move event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def MouseDashMoveEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::MouseDashMoveEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsFightingMode():
        pCharActAgent.SetFightingMode(False)
        API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : action keyboard dash move event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def KeyboardDashMoveEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::KeyboardDashMoveEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsFightingMode():
        pCharActAgent.SetFightingMode(False)
        API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def AirDashMoveEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::AirDashMoveEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def AirAccelMoveEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::AirAccelMoveEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : action input change heading event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def InputChangeHeadingEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::InputChangeHeadingEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : terrain click event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def TerrainClickEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::TerrainClickEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if pCharActAgent.IsFightingMode():
        pCharActAgent.SetFightingMode(False)
        API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : keyboard move event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////


def KeyboardMoveEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::KeyboardMoveEventHandler")

    ReleaseAutoCmdAI()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    if pCharActAgent.IsFightingMode():
        pCharActAgent.SetFightingMode(False)
        API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

    pKeyboardMove = SNtlEventKeyboardMove( pMsg.pData )
    m_byKeyboardMoveFlags = pKeyboardMove.byMoveFlags

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : keyboard move stop event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////


def KeyboardMoveStopEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::KeyboardMoveStopEventHandler")

    ReleaseAutoCmdAI()

    m_byKeyboardMoveFlags = NTL_MOVE_NONE

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    if pCharActAgent.IsDirectMode():
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : sob click event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def SobTargetSelectEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::SobTargetSelectEventHandler")

    if m_pActor.GetClassID() != SLCLASS_AVATAR:
        NTL_RETURN(NTL_FSM_EVENTRES_PASS)

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
    # by daneos: disabled, so when we press ESC during confusion, the auto attack and movement stops.
    # if(pCharActAgent->IsDirectMode())
    # {
    # NTL_RETURN(NTL_FSM_EVENTRES_BLOCK);
    # }

    ReleaseAutoCmdAI()

    #SNtlEventSobTargetSelect *pSobTargetSelect = reinterpret_cast<SNtlEventSobTargetSelect*>(pMsg.pData);

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

    if pCharActAgent.IsFightingMode():
        pCharActAgent.SetFightingMode(False)
        API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

    uiCurrStateId = m_pAgent.GetCurrStateId()
    if uiCurrStateId == NTL_FSMSID_FOLLOW or uiCurrStateId == NTL_FSMSID_FIGHTING_FOLLOW:
        CNtlSLEventGenerator.SobStateTransition(m_pActor.GetSerialID(), NTL_FSMSID_IDLE)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : sob double click event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def SobAttackSelectEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::SobAttackSelectEventHandler")

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    ReleaseAutoCmdAI()

    pSobAttackSelect = SNtlEventSobAttackSelect(pMsg.pData)
    if m_pActor.GetSerialID() == pSobAttackSelect.hSerialId:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()
        pCtrlStuff.hTargetSerialId = INVALID_SERIAL_ID

        if pCharActAgent.IsFightingMode():
            pCharActAgent.SetFightingMode(False)
            API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

        uiCurrStateId = m_pAgent.GetCurrStateId()
        if uiCurrStateId == NTL_FSMSID_FOLLOW or uiCurrStateId == NTL_FSMSID_FIGHTING_FOLLOW:
            CNtlSLEventGenerator.SobStateTransition(m_pActor.GetSerialID(), NTL_FSMSID_IDLE)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

#//////////////////////////////////////////////////////////////////////////
#  des : sob faintint event handler
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : CMsg.
#//////////////////////////////////////////////////////////////////////////

def SobFaintingEventHandler(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMPlayerController::SobFaintingEventHandler")

    ReleaseAutoCmdAI()

    m_pSyncMsgAttacKBegin.SetAttackBeginFlag(False)

    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        CNtlSLEventGenerator.SobUpdate(m_pActor.GetSerialID(), EVENT_AIUT_DIE, 0)

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)


#//////////////////////////////////////////////////////////////////////////
#  des : update에 의해서 상태가 바뀌었을 경우 notify 해 주는 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state.
#  \param2 : next state.
#//////////////////////////////////////////////////////////////////////////

# 상태 update에 의해서 상태가 바뀌는 경우.
def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None:
    #/DBO_WARNING_MESSAGE("CNtlFSMPlayerController::NotifyUpdateChangeState");
    # old state check.
    NotifyOldUpdateStateProc(uiOldState, uiNextState)

    if uiNextState == NTL_FSMSID_SPAWN:
        NotifyNextUpdateStateSpawnProc(uiOldState)
    elif uiNextState == NTL_FSMSID_IDLE:
        NotifyNextUpdateStateIdleProc(uiOldState)
    elif uiNextState == NTL_FSMSID_HURT:
        NotifyNextUpdateStateHurtProc(uiOldState)
    elif uiNextState == NTL_FSMSID_SKILL_READY:
        NotifyNextUpdateStateSkillReadyProc(uiOldState)
    elif uiNextState == NTL_FSMSID_HTB_READY:
        NotifyNextUpdateStateHTBReadyProc(uiOldState)
    elif uiNextState == NTL_FSMSID_FOLLOW:
        NotifyNextUpdateStateChaseFollowProc(uiOldState)
    elif uiNextState == NTL_FSMSID_FIGHTING_FOLLOW:
        NotifyNextUpdateStateFightingFollowProc(uiOldState)
    elif uiNextState == NTL_FSMSID_SKILL_FOLLOW:
        NotifyNextUpdateStateSkillFollowProc(uiOldState)
    elif uiNextState == NTL_FSMSID_FALLING:
        NotifyNextUpdateStateFallingProc(uiOldState)

    # attack range check
    NotifyUpdateStateAttackRangeCheck(uiOldState, uiNextState)

#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 idle state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////

def NotifyOldUpdateStateProc(self, uiOldState, uiNextState) -> None:
    #DBO_WARNING_MESSAGE("CNtlFSMPlayerController::NotifyOldUpdateStateProc: uiOldState: " << uiOldState << " uiNextState: " << uiNextState);

    if uiOldState == NTL_FSMSID_FOLLOW or uiOldState == NTL_FSMSID_FIGHTING_FOLLOW or uiOldState == NTL_FSMSID_SKILL_FOLLOW or uiOldState == NTL_FSMSID_MOVE or uiOldState == NTL_FSMSID_DASH:
        if uiNextState != NTL_FSMSID_SWIMMING and uiNextState != NTL_FSMSID_FALLING:
            vPos = m_pActor.GetPosition()
            vDir = m_pActor.GetDirection()

            API_GetSLPacketGenerator().SendKeyboardMove(vPos, vDir, NTL_MOVE_NONE, m_pActor.GetServerSyncAvatarType())

    if uiOldState == NTL_FSMSID_FOLLOW:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()
        pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId) )
        if pTarActor:

            if Logic_IsCommunityActor(pTarActor) and Logic_CanActorCommunity(m_pActor, pTarActor, pCtrlStuff.fFollowRange):
                Logic_BeginActorCommunity(m_pActor, pTarActor)
    elif uiOldState == NTL_FSMSID_JUMP:
        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.Reset()

        vPos = m_pActor.GetPosition()
        vDir = m_pActor.GetDirection()

        API_GetSLPacketGenerator().SendJumpEnd()

        pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
        if pCharActAgent.IsAutoRun():  # When jumping during automatic running
            pMoveStuff.byType = NTL_MOVETARGET_DIR
            pMoveStuff.byForm = NTL_MOVEFORM_GROUND
            pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN
            pMoveStuff.byMoveFlags = NTL_MOVE_F

            API_GetSLPacketGenerator().SendKeyboardMove(vPos, vDir, NTL_MOVE_F, m_pActor.GetServerSyncAvatarType())
    elif uiOldState == NTL_FSMSID_CHARGING:
        pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
        if pCharActAgent.IsCharging():
            pCharActAgent.SetCharging(False)
            API_GetSLPacketGenerator().SendChargingEnd()
    elif uiOldState == NTL_FSMSID_FIGHTING_POSE:
        pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
        if pCharActAgent.IsFightingMode():
            pCharActAgent.SetFightingMode(False)
            API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())
    elif uiOldState == NTL_FSMSID_SKILL_ACTION:
        vPos = m_pActor.GetPosition()
        vDir = m_pActor.GetDirection()
        API_GetSLPacketGenerator().SendChangePosition(vPos, vDir)

    elif uiOldState == NTL_FSMSID_TRIGGER_OPERATE:
        CNtlSLEventGenerator.OperateObjectTimeBar(False, 0)

    elif uiOldState == NTL_FSMSID_FALLING:
        vPos = m_pActor.GetPosition()
        vDir = m_pActor.GetDirection()

        if m_pActor.IsAirMode():
            API_GetSLPacketGenerator().SendAirEnd(vPos, vDir)
        else:
            API_GetSLPacketGenerator().SendFalling(False, vPos, vDir, NTL_MOVE_F)


#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 spawn state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////

def NotifyNextUpdateStateSpawnProc(self, uiOldState) -> None:
    m_pSyncMsgAttacKBegin.SetAttackBeginFlag(False)

#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 idle state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////

def NotifyNextUpdateStateIdleProc(self, uiOldState) -> None:
    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
    if uiOldState == NTL_FSMSID_FIGHTING_POSE or uiOldState == NTL_FSMSID_FIGHTING_SHRINK:
        if pCharActAgent.IsFightingMode():
            pCharActAgent.SetFightingMode(False)
            API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())
    elif uiOldState == NTL_FSMSID_SITDOWN or uiOldState == NTL_FSMSID_SIT:
        if pCharActAgent.IsSitDown():
            pCharActAgent.SetSitDown(False)
            API_GetSLPacketGenerator().SendSitAndStand(False)

#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 hurt state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////


def NotifyNextUpdateStateHurtProc(self, uiOldState) -> None:
    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
    if pCharActAgent.IsSitDown():
        pCharActAgent.SetSitDown(False)
        API_GetSLPacketGenerator().SendSitAndStand(False)


#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 skill ready state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////


def NotifyNextUpdateStateSkillReadyProc(self, uiOldState) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pSkillStuff = pBeData.GetSkillStuff()

    API_GetSLPacketGenerator().SendCharSkillReq(m_pActor, pSkillStuff.hTargetSerialId, pSkillStuff.bySlotIdx, pSkillStuff.byRpBonusType, m_pActor.GetServerSyncAvatarType())


#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 HTB ready state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////


def NotifyNextUpdateStateHTBReadyProc(self, uiOldState) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHTBStuff = pBeData.GetHTBStuff()

    API_GetSLPacketGenerator().SendCharHTBReq(pHTBStuff.hTargetSerialId, pHTBStuff.bySlotIdx)

#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 fighting follow state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////


def NotifyNextUpdateStateChaseFollowProc(self, uiOldState) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_FRIENDLY, m_pActor.GetServerSyncAvatarType())


#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 fighting follow state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////


def NotifyNextUpdateStateFightingFollowProc(self, uiOldState) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
    if not pCharActAgent.IsFightingMode():
        pCharActAgent.SetFightingMode(True)
        API_GetSLPacketGenerator().SendCharToggleFighting(True, m_pActor.GetServerSyncAvatarType())

    API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_AUTO_ATTACK, m_pActor.GetServerSyncAvatarType())

#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 skill follow state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////

def NotifyNextUpdateStateSkillFollowProc(self, uiOldState) -> None:
    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()

    API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_SKILL_ATTACK, m_pActor.GetServerSyncAvatarType())

#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 falling state change 될 경우 처리 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#//////////////////////////////////////////////////////////////////////////

def NotifyNextUpdateStateFallingProc(self, uiOldState) -> None:
    vPos = m_pActor.GetPosition()
    vDir = m_pActor.GetDirection()

    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()

    byMoveDirection = pCtrlStuff.uExtra.sFalling.byMoveDirection

    m_bFallingEchoPending = True

    if m_pActor.IsAirMode():
        API_GetSLPacketGenerator().SendAirFalling(vPos, vDir, NTL_MOVE_NONE)
    else:
        if byMoveDirection == NTL_MOVE_NONE or byMoveDirection >= NTL_MOVE_MOUSE_MOVEMENT:
            byMoveDirection = NTL_MOVE_F

        API_GetSLPacketGenerator().SendFalling(True, vPos, vDir, byMoveDirection)



#//////////////////////////////////////////////////////////////////////////
#  des : update에 의한 state change시 attack range check.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : previous state
#  \param2 : next state
#//////////////////////////////////////////////////////////////////////////

def NotifyUpdateStateAttackRangeCheck(self, uiOldState, uiNextState) -> None:
    if uiNextState == NTL_FSMSID_FIGHTING_POSE or uiNextState == NTL_FSMSID_FIGHTING_SHRINK or uiNextState == NTL_FSMSID_HURT:
        m_bAttackRangeCheck = True
        m_fRangeCheckTime = 0.0
    else:
        m_bAttackRangeCheck = False


#//////////////////////////////////////////////////////////////////////////
#  des : event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

# event에 의해서 상태가 바뀌는 경우.
def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    uiCurrState = uiParam1
    uiNextState = uiParam2

    # attack range check

    if uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE:
        # disabled by daneos. Maybe need enable? This is used for air-jump, so we send jump-end packet when we go into air-jump state
        # if (uiCurrState == NTL_FSMSID_JUMP)
        # {
        # CNtlBeCharData* pBeData = reinterpret_cast<CNtlBeCharData*>(m_pActor->GetBehaviorData());
        # SMoveStuff* pMoveStuff = pBeData->GetMoveStuff();
        # pMoveStuff->Reset();
        # DBO_WARNING_MESSAGE("SEND JUMP END. SHOULD WE DO THIS?");
        # API_GetSLPacketGenerator()->SendJumpEnd();
        # }

        if uiNextState == NTL_FSMSID_FIGHTING_POSE or uiNextState == NTL_FSMSID_FIGHTING_SHRINK or uiNextState == NTL_FSMSID_HURT:
            m_bAttackRangeCheck = True
            m_fRangeCheckTime = 0.0
        else:
            m_bAttackRangeCheck = False

        if uiCurrState == NTL_FSMSID_TRIGGER_OPERATE:
            CNtlSLEventGenerator.OperateObjectTimeBar(False, 0)

    it = m_mapNotifyEventFunc.find(pMsg.Id)
    if it != m_mapNotifyEventFunc.end():
        (self.*(*it).second)(pMsg, uiEventResult, uiParam1, uiParam2)


#//////////////////////////////////////////////////////////////////////////
#  des : ActionMapJump event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapJumpEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pActionMapJump = SNtlEventActionMapJump(pMsg.pData)

    vDir = m_pActor.GetDirection()
    vLoc = m_pActor.GetPosition()

    # by daneos: so we send correct move flag to server
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    API_GetSLPacketGenerator().SendJump(pMoveStuff.byMoveFlags, vLoc, vDir)

    # event queueing.
    if pActionMapJump.uiMoveFlags != NTL_MOVE_NONE:
        AgentQueuingKeyboardMove(m_pAgent, m_byKeyboardMoveFlags)


#//////////////////////////////////////////////////////////////////////////
#  des : ActionMapAirJump event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapAirJumpEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pActionMapAirJump = SNtlEventActionMapAirJump(pMsg.pData)

    API_GetSLPacketGenerator().SendAirJump(pActionMapAirJump.uiMoveFlags, m_pActor.GetPosition(), m_pActor.GetDirection())


#//////////////////////////////////////////////////////////////////////////
#  des : ActionMapCharging event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapChargingEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pCharging = SNtlEventActionMapCharging( pMsg.pData )

    pActAgent = CNtlFSMCharActAgent(m_pAgent)
    if pCharging.bStartOrEnd:
        if pActAgent.IsSitDown():
            pActAgent.SetSitDown(False)
            API_GetSLPacketGenerator().SendSitAndStand(False)

        if pActAgent.IsFightingMode():
            pActAgent.SetFightingMode(False)
            API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

        pActAgent.SetCharging(True)

        API_GetSLPacketGenerator().SendCharging()
    else:
        pActAgent.SetCharging(False)
        API_GetSLPacketGenerator().SendChargingEnd()

#//////////////////////////////////////////////////////////////////////////
#  des : ActionMapBlocking event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapBlockingEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pBlocking = SNtlEventActionMapBlocking( pMsg.pData )

    if pBlocking.bStartOrEnd:
        pActAgent = CNtlFSMCharActAgent(m_pAgent)
        if pActAgent.IsSitDown():
            pActAgent.SetSitDown(False)

        API_GetSLPacketGenerator().SendBlocking()
    else:
        API_GetSLPacketGenerator().SendBlockingEnd()


#//////////////////////////////////////////////////////////////////////////
#  des : ActionMapSitAndDown event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////


def NotifyActionMapSitAndDownEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    if uiParam1 == NTL_FSMSID_SKILL_READY or uiParam1 == NTL_FSMSID_SKILL_CASTING:
        pass  # TODO(snake): port the rest of this
        # skill cancel 을 보낸다.

    # agent
    pActAgent = CNtlFSMCharActAgent(m_pAgent)
    pActAgent.SetSitDown(not pActAgent.IsSitDown())
    API_GetSLPacketGenerator().SendSitAndStand(pActAgent.IsSitDown())



#//////////////////////////////////////////////////////////////////////////
#  des : ActionSkillUse event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapSkillUseEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pActionMapSkillUse = SNtlEventActionMapSkillUse(pMsg.pData)
    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)

    uiNextState = uiParam2
    if uiNextState == NTL_FSMSID_SKILL_FOLLOW:
        API_GetSLPacketGenerator().SendCharFollowMove(pActionMapSkillUse.hTargetSerialId, pActionMapSkillUse.fFollowRange, DBO_MOVE_FOLLOW_SKILL_ATTACK, m_pActor.GetServerSyncAvatarType())

    elif uiNextState == NTL_FSMSID_SKILL_READY:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pSkillStuff = pBeData.GetSkillStuff()

        if pCharActAgent.IsSitDown():
            pCharActAgent.SetSitDown(False)
            API_GetSLPacketGenerator().SendSitAndStand(False)

        API_GetSLPacketGenerator().SendCharSkillReq(m_pActor, pSkillStuff.hTargetSerialId, pSkillStuff.bySlotIdx, pSkillStuff.byRpBonusType, m_pActor.GetServerSyncAvatarType())

    # war mode로 변경
    if m_pActor.GetSerialID() != pActionMapSkillUse.hTargetSerialId:
        if not pCharActAgent.IsFightingMode() and Logic_IsSkillUseAfterAttack(pActionMapSkillUse.hSkillSerialId):
            m_pSyncMsgAttacKBegin.SetTargetSerialId(pActionMapSkillUse.hTargetSerialId)
            pCharActAgent.SetFightingMode(True)
            API_GetSLPacketGenerator().SendCharToggleFighting(True, m_pActor.GetServerSyncAvatarType())
            Logic_VisualAttackSelect(pActionMapSkillUse.hTargetSerialId)


#//////////////////////////////////////////////////////////////////////////
#  des : ActionSocialUse event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapSocialUseEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    # social action use를 보낸다.
    uiOldState = uiParam1
    if uiOldState != NTL_FSMSID_IDLE:
        vPos = m_pActor.GetPosition()
        vDir = m_pActor.GetDirection()
        API_GetSLPacketGenerator().SendKeyboardMove(vPos, vDir, NTL_MOVE_NONE, m_pActor.GetServerSyncAvatarType())

    pActAgent = CNtlFSMCharActAgent(m_pAgent)
    if pActAgent.IsFightingMode():
        pActAgent.SetFightingMode(False)
        API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

    pSocialUse = SNtlEventActionMapSocialUse( pMsg.pData )
    API_GetSLPacketGenerator().SendCharSocialReq(pSocialUse.uiTblId)
    CNtlSLEventGenerator.SobSocialActionCooling(pSocialUse.uiTblId)

#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapPrivateShopOpenEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    API_GetSLPacketGenerator().SendPrivateShopCreateReq()


#//////////////////////////////////////////////////////////////////////////
#  des : ActionHTBUse event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapHTBUseEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    uiNextState = uiParam2
    if uiNextState == NTL_FSMSID_HTB_FOLLOW:
        pActionMapHTBUse = SNtlEventActionMapHTBUse(pMsg.pData)
        API_GetSLPacketGenerator().SendCharFollowMove(pActionMapHTBUse.hTargetSerialId, pActionMapHTBUse.fFollowRange, DBO_MOVE_FOLLOW_HTB_ATTACK, m_pActor.GetServerSyncAvatarType())

#//////////////////////////////////////////////////////////////////////////
#  des : ActionItemUse event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapItemUseEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pEvent = SNtlEventActionMapItemUse(pMsg.pData)
    API_GetSLPacketGenerator().SendCharItemUseReq(m_pActor, pEvent.hTargetSerialId, pEvent.byPlace, pEvent.byPos, pEvent.hRefObject, pEvent.byKeyPlace, pEvent.byKeyPos)

#//////////////////////////////////////////////////////////////////////////
#  des : ActionItemUse event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyActionMapAutoFollowEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    ReleaseAutoCmdAI()

    CreateAutoCmdAI()

    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()

    API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_FRIENDLY, m_pActor.GetServerSyncAvatarType())


#//////////////////////////////////////////////////////////////////////////
#  des : ActionSkillUse event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyInputChangeHeadingEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    uiOldState = uiParam1

    if uiOldState == NTL_FSMSID_MOVE or uiOldState == NTL_FSMSID_FOLLOW or uiOldState == NTL_FSMSID_FIGHTING_FOLLOW or uiOldState == NTL_FSMSID_SKILL_FOLLOW:
        vPos = m_pActor.GetPosition()
        vDir = m_pActor.GetDirection()

        pActAgent = CNtlFSMCharActAgent(m_pAgent)
        if pActAgent.IsFightingMode():
            pActAgent.SetFightingMode(False)
            API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())
        DBO_WARNING_MESSAGE("NotifyInputChangeHeadingEventHandler")
        API_GetSLPacketGenerator().SendKeyboardMove(vPos, vDir, NTL_MOVE_NONE, m_pActor.GetServerSyncAvatarType())

#//////////////////////////////////////////////////////////////////////////
#  des : skill cancel event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifySobSkillCancelEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    if uiParam2 != NTL_FSMSID_SKILL_FOLLOW:
        return

    # Rp Bonus가 적용되어 있으면 이펙트를 제거한다.
    pProxy = m_pActor.GetSobProxy()
    pProxy.DetachRPBonusEffect()

    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()

    API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_SKILL_ATTACK, m_pActor.GetServerSyncAvatarType())

#//////////////////////////////////////////////////////////////////////////
#  des : TerraionClick event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyTerrainClickEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pActAgent = CNtlFSMCharActAgent(m_pAgent)
    pActAgent.SetSitDown(False)

    uiCurrState = uiParam1
    if uiCurrState == NTL_FSMSID_SKILL_READY or uiCurrState == NTL_FSMSID_SKILL_CASTING:
        pass  # TODO(snake): port the rest of this
        # skill cancel 을 보낸다.

    pTerrainClick = SNtlEventTerrainClick(pMsg.pData)
    if pTerrainClick.bServerSend:
        if m_pActor.IsAirMode():
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()

            API_GetSLPacketGenerator().SendKeyboardAirMove(m_pActor.GetPosition(), m_pActor.GetDirection(), pMoveStuff.byMoveFlags)
        else:
            API_GetSLPacketGenerator().SendMouseMove(m_pActor.GetPosition(), pTerrainClick.vPickPos, m_pActor.GetServerSyncAvatarType())

#//////////////////////////////////////////////////////////////////////////
#  des : KeyboardMove event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyKeyboardMoveEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if uiEventResult == NTL_FSM_EVENTRES_BLOCK:
        return

    pActAgent = CNtlFSMCharActAgent(m_pAgent)
    pActAgent.SetSitDown(False)

    uiCurrState = uiParam1
    if uiCurrState == NTL_FSMSID_SKILL_READY or uiCurrState == NTL_FSMSID_SKILL_CASTING:
        pass  # TODO(snake): port the rest of this
        # skill cancel 을 보낸다.

    if uiCurrState == NTL_FSMSID_DASH or uiCurrState == NTL_FSMSID_FALLING:  # by daneos
        return

    pKeyboardMove = SNtlEventKeyboardMove(pMsg.pData)

    vPos = m_pActor.GetPosition()
    vDir = m_pActor.GetDirection()

    if uiCurrState == NTL_FSMSID_JUMP /* or uiCurrState == NTL_FSMSID_FALLING*/:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        #	DBO_WARNING_MESSAGE("move: pMoveStuff->byMoveFlags = " << (int)pMoveStuff->byMoveFlags << " pKeyboardMove->byMoveFlags: " << (int)pKeyboardMove->byMoveFlags);

        if pMoveStuff.byMoveFlags != NTL_MOVE_NONE:
            API_GetSLPacketGenerator().SendChangeDirectionFloating(pMoveStuff.byMoveFlags, vDir)
    else:
        if m_pActor.IsAirMode():
            API_GetSLPacketGenerator().SendKeyboardAirMove(vPos, vDir, pKeyboardMove.byMoveFlags)
        else:
            API_GetSLPacketGenerator().SendKeyboardMove(vPos, vDir, pKeyboardMove.byMoveFlags, m_pActor.GetServerSyncAvatarType())


#//////////////////////////////////////////////////////////////////////////
#  des : KeyboardMoveStop event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyKeyboardMoveStopEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if uiEventResult == NTL_FSM_EVENTRES_BLOCK:
        return

    uiCurrState = uiParam1
    if uiCurrState == NTL_FSMSID_SKILL_READY or uiCurrState == NTL_FSMSID_SKILL_CASTING:
        pass  # TODO(snake): port the rest of this
        # skill cancel 을 보낸다.

    pKeyboardMove = SNtlEventKeyboardMove(pMsg.pData)

    vPos = m_pActor.GetPosition()
    vDir = m_pActor.GetDirection()


    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    #	DBO_WARNING_MESSAGE("movestop: Stuff->byMoveFlags= " << (int)pMoveStuff->byMoveFlags << " keyboard->byMoveFlags= " << (int)pKeyboardMove->byMoveFlags);
    if uiCurrState == NTL_FSMSID_JUMP or uiCurrState == NTL_FSMSID_FALLING:
        API_GetSLPacketGenerator().SendChangeDirectionFloating(pMoveStuff.byMoveFlags, vDir)
    else:
        if m_pActor.IsAirMode():
            API_GetSLPacketGenerator().SendKeyboardAirMove(vPos, vDir, NTL_MOVE_NONE)
        else:
            API_GetSLPacketGenerator().SendKeyboardMove(vPos, vDir, NTL_MOVE_NONE, m_pActor.GetServerSyncAvatarType())



#//////////////////////////////////////////////////////////////////////////
#  des : Mouse Dash Move event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyMouseDashMoveEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    API_GetSLPacketGenerator().SendMouseDashMove(pMoveStuff.vDest)

    # event queueing.
    if pMoveStuff.byMoveFlags != NTL_MOVE_NONE:
        AgentQueuingKeyboardMove(m_pAgent, m_byKeyboardMoveFlags)


#//////////////////////////////////////////////////////////////////////////
#  des : Keyboard Dash Move event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifyKeyboardDashMoveEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pKeyboardDashMove = SNtlEventKeyboardDashMove(pMsg.pData)

    API_GetSLPacketGenerator().SendKeyboardDashMove(m_pActor.GetPosition(), m_pActor.GetDirection(), pKeyboardDashMove.uiMoveFlags)

    # event queueing.
    if pKeyboardDashMove.uiMoveFlags != NTL_MOVE_NONE:
        AgentQueuingKeyboardMove(m_pAgent, m_byKeyboardMoveFlags)

def NotifyAirDashMoveEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pAirDashMove = SNtlEventAirDashMove(pMsg.pData)
    API_GetSLPacketGenerator().SendAirDashMove(m_pActor.GetPosition(), m_pActor.GetDirection(), pAirDashMove.uiMoveFlags)

def NotifyAirAccelMoveEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pAirAccelMove = SNtlEventAirAccelMove(pMsg.pData)
    API_GetSLPacketGenerator().SendAirAccelMove(m_pActor.GetPosition(), m_pActor.GetDirection(), pAirAccelMove.byMoveDirection)

# tw: the server gets the move when flying straight up/down starts (from idle) or stops
def NotifyAvatarAirUpDownEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pAirUpDown = SNtlEventAvatarAirUpDown(pMsg.pData)
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    if pAirUpDown == None or pBeData == None:
        return

    byMoveFlags = pBeData.GetMoveStuff().byMoveFlags
    uiPrevState = uiParam1

    bSend = False
    if uiPrevState == NTL_FSMSID_IDLE:
        bSend = True
    elif uiPrevState == NTL_FSMSID_AIR_JUMP:
        bSend = (pAirUpDown.byUpDown == AVATAR_AIR_UPDOWN_NONE)
    elif uiPrevState == NTL_FSMSID_MOVE:
        bSend = (byMoveFlags == NTL_MOVE_NONE)

    if bSend:
        API_GetSLPacketGenerator().SendKeyboardAirMove(m_pActor.GetPosition(), m_pActor.GetDirection(), byMoveFlags)


#//////////////////////////////////////////////////////////////////////////
#  des : SobDbClick event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifySobTargetSelectEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pSobTargetSelect = SNtlEventSobTargetSelect(pMsg.pData)

    uiNextState = uiParam2
    if uiNextState == NTL_FSMSID_FOLLOW:
        m_pSyncMsgAttacKBegin.SetTargetSerialId(pSobTargetSelect.hSerialId)

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_FRIENDLY, m_pActor.GetServerSyncAvatarType())
    else:
        m_pSyncMsgAttacKBegin.SetTargetSerialId(INVALID_SERIAL_ID)


#//////////////////////////////////////////////////////////////////////////
#  des : SobDbClick event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifySobAttackSelectEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pSobAttackSelect = SNtlEventSobAttackSelect(pMsg.pData)

    uiNextState = uiParam2

    if uiNextState == NTL_FSMSID_FIGHTING_FOLLOW:
        m_pSyncMsgAttacKBegin.SetTargetSerialId(pSobAttackSelect.hSerialId)

        pActAgent = CNtlFSMCharActAgent(m_pAgent)
        if not pActAgent.IsFightingMode():
            pActAgent.SetFightingMode(True)
            API_GetSLPacketGenerator().SendCharToggleFighting(True, m_pActor.GetServerSyncAvatarType())
    elif uiNextState == NTL_FSMSID_FOLLOW:
        m_pSyncMsgAttacKBegin.SetTargetSerialId(pSobAttackSelect.hSerialId)

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_FRIENDLY, m_pActor.GetServerSyncAvatarType())
    else:
        m_pSyncMsgAttacKBegin.SetTargetSerialId(INVALID_SERIAL_ID)


#//////////////////////////////////////////////////////////////////////////
#  des : SobFollowMove event에 의한 처리 결과를 notify 해주는 함수. .
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : event message.
#  \param2 : event 처리 결과.
#  \param3 : previous state.
#  \param4 : next state.
#//////////////////////////////////////////////////////////////////////////

def NotifySobFollowMoveEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    uiNextState = uiParam2

    pActAgent = CNtlFSMCharActAgent(m_pAgent)
    if uiNextState == NTL_FSMSID_FOLLOW:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        if pActAgent.IsFightingMode():
            pActAgent.SetFightingMode(False)
            API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

        API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_FRIENDLY, m_pActor.GetServerSyncAvatarType())
    elif uiNextState == NTL_FSMSID_FIGHTING_FOLLOW:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        if not pActAgent.IsFightingMode():
            pActAgent.SetFightingMode(True)
            API_GetSLPacketGenerator().SendCharToggleFighting(True, m_pActor.GetServerSyncAvatarType())

        API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_AUTO_ATTACK, m_pActor.GetServerSyncAvatarType())


def NotifySobHitEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    ReleaseAutoCmdAI()

    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
    if pCharActAgent.IsSitDown():
        pCharActAgent.SetSitDown(False)
        API_GetSLPacketGenerator().SendSitAndStand(False)

def NotifySobSpecialAttackEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    ReleaseAutoCmdAI()

    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return

    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
    if pCharActAgent.IsSitDown():
        pCharActAgent.SetSitDown(False)
        API_GetSLPacketGenerator().SendSitAndStand(False)

def NotifySobAnimPlayEventHandler(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    if not (uiEventResult == NTL_FSM_EVENTRES_PASS or uiEventResult == NTL_FSM_EVENTRES_CHANGE_STATE):
        return
    DBO_WARNING_MESSAGE("CNtlFSMPlayerController::NotifySobAnimPlayEventHandler")
    pAnimPlay = SNtlEventSobAnimPlay(pMsg.pData)
    API_GetSLPacketGenerator().SendBudokaiSocialAction(pAnimPlay.uiAnimId)

def SobSendAttackEndHandler(self, pMsg) -> "RwUInt32":
    m_pSyncMsgAttacKBegin.SetAttackBeginFlag(False)
    #	API_GetSLPacketGenerator()->SendCharAttackEnd(m_pSyncMsgAttacKBegin->GetAvatarControlId(), m_pActor->GetServerSyncAvatarType()); // disabled by daneos

    return NTL_FSM_EVENTRES_BLOCK

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetControllerId(SLCONTROLLER_PLAYER_SYNC)

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    return NTL_FSM_EVENTRES_PASS

def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None:
    pass  # TODO(snake): port the rest of this
    #DBO_WARNING_MESSAGE("CNtlFSMPlayerSyncController::NotifyUpdateChangeState");

def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    pass  # TODO(snake): port the rest of this


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetControllerId(SLCONTROLLER_SERVER)

        m_fRangeCheckTime = 0.0

def Update(self, fElapsed) -> None:
    pCharActAgent = CNtlFSMCharActAgent(m_pAgent)
    byServerState = pCharActAgent.GetServerState()

    # follow 처리.
    if byServerState == CHARSTATE_FOLLOWING:
        UpdateServerFollowState(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    return NTL_FSM_EVENTRES_PASS

def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None:
    pass  # TODO(snake): port the rest of this
    #DBO_WARNING_MESSAGE("CNtlFSMPlayerSyncController::NotifyUpdateChangeState");

def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateServerFollowState(self, fElapsed) -> None:
    uiCurrStateId = m_pAgent.GetCurrStateId()

    if uiCurrStateId == NTL_FSMSID_IDLE or uiCurrStateId == NTL_FSMSID_FIGHTING_POSE:
        m_fRangeCheckTime += fElapsed
        if m_fRangeCheckTime < 0.25:
            return

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()
        pTarSob = GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId)
        if pTarSob == None:
            return

        vPos = m_pActor.GetPosition()
        vTarPos = pTarSob.GetPosition()

        vSub: "RwV3d" = None
        RwV3dSubMacro(vSub, vTarPos, vPos)
        fLen = RwV3dLength(vSub)
        if fLen <= pCtrlStuff.fFollowRange:
            return

        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.Reset()
        pMoveStuff.byType = NTL_MOVETARGET_ACTOR
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN
        pMoveStuff.hFollowSerialId = pCtrlStuff.hTargetSerialId

        # 현재 위치가 육지인지 물속인지 파악한다.
        hStuff: "SWorldHeightStuff" = None
        if Logic_IsSwimmingActor(m_pActor, m_pActor.GetPosition(), hStuff):
            pMoveStuff.byForm = NTL_MOVEFORM_SWIMMING
        else:
            if m_pActor.IsAirMode():
                pMoveStuff.byForm = NTL_MOVEFORM_FLY
                pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY
            else:
                pMoveStuff.byForm = NTL_MOVEFORM_GROUND

        pMoveStuff.fFollowRange = pCtrlStuff.fFollowRange
        pMoveStuff.vCurrLoc = m_pActor.GetDirection()

        CNtlSLEventGenerator.SobStateTransition(m_pActor.GetSerialID(), NTL_FSMSID_FOLLOW)
        m_fRangeCheckTime = 0.0

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_pPetAI = NTL_NEW CNtlSummonPetAI
        m_pPetAI.Create(self)

        SetControllerId(SLCONTROLLER_SUMMON_PET)
        m_pSyncMsgAttacKBegin.SetAvatarControlId(1)

def __del__(self):
    if m_pPetAI:
        NTL_DELETE(m_pPetAI)

def Update(self, fElapsed) -> None:
    CNtlFSMPlayerController.Update(fElapsed)

    m_pPetAI.Update(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMSummonPetController::HandleEvents")

    if pMsg.Id == g_EventSobPetBeginAttack:
        pPetBeginAttack = SNtlEventSobPetBeginAttack( pMsg.pData )
        if m_pActor.CanAttack():
            m_pPetAI.UserCommandAttack(pPetBeginAttack.hDefenderSerialId)

        NTL_RETURN(NTL_FSM_EVENTRES_PASS)
    else:
        NTL_RETURN(CNtlFSMPlayerController.HandleEvents(pMsg))


def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None:
    # if(uiNextState == NTL_FSMSID_TELEPORT)
    # {
    # m_pPetAI->ChangeState(CNtlSummonPetAI::ESPS_IDLE);
    # }
    #DBO_WARNING_MESSAGE("CNtlFSMPlayerSyncController::NotifyUpdateChangeState");
    if uiNextState == NTL_FSMSID_TELEPORT or uiNextState == NTL_FSMSID_IDLE:
        m_pPetAI.ChangeState(CNtlSummonPetAI.ESPS_IDLE)

    CNtlFSMPlayerController.NotifyUpdateChangeState(uiOldState, uiNextState)
