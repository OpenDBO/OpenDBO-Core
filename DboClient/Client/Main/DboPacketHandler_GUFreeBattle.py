# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUFreeBattle.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUFreeBattle.cpp` (258 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUFreeBattle.cpp
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2007. 1. 16
# Abstract		: Free Battle 관련 패킷 핸들
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# shared
from TextAllTable import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlWorldConceptPVP import *  # noqa: F403 (it is fine)
from NtlWorldConceptFreePvpZone import *  # noqa: F403 (it is fine)

# client
from MsgBoxManager import *  # noqa: F403 (it is fine)
from CautionNotifyGui import *  # noqa: F403 (it is fine)


def PacketHandler_GSFreeBattleChallengeRes(pPacket) -> None:
    pResult = pPacket

    API_GetSLPacketLockManager().Unlock(GU_FREEBATTLE_CHALLENGE_RES)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_FREEBATTLE_CHALLENGE_RES"), True)

def PacketHandler_GSFreeBattleAcceptReq(pPacket) -> None:
    pAcceptReq = pPacket

    GetDboGlobal().SetAskedPCSerial(pAcceptReq.hChallenger)

    if Logic_CanAcceptOthersAsk() == False:
        GetDboGlobal().GetGamePacketGenerator().SendFreeBattleAcceptRes(ACCEPT_RES_TYPE_CANCEL)
        GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)
        return
    elif Logic_IsBlackList(pAcceptReq.hChallenger):  # 블랙리스트에 등록되어 있는 경우 거절
        GetDboGlobal().GetGamePacketGenerator().SendFreeBattleAcceptRes(ACCEPT_RES_TYPE_DENY)
        GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)
        return

    GetAlarmManager().FormattedAlarmMessage( "DST_FREEPVP_CHALLENGE", False, None, Logic_GetName( GetNtlSobManager().GetSobObject( pAcceptReq.hChallenger ) ) )


    #WCHAR wchBuffer[MAX_MSG_BOX_STRING_LEN];
    #const WCHAR *pString = GetDisplayStringManager()->GetString("DST_FREEPVP_CHALLENGE");

    #if(pString == NULL)
    #	return;

    #CNtlSob *pSobObj = GetNtlSobManager()->GetSobObject(pAcceptReq->hChallenger);
    #if(pSobObj == NULL)
    #	return;

    #const WCHAR *pName = Logic_GetName(pSobObj);
    #if(pName == NULL)
    #	return;

    #swprintf_s(wchBuffer, MAX_MSG_BOX_STRING_LEN, pString, pName);

    #CDboEventGenerator::MsgBoxShow( wchBuffer, MBW_FREEPVP_CHALLENGE, MBT_OKCANCEL );

def PacketHandler_GSFreeBattleCancelNfy(pPacket) -> None:
    pResult = pPacket

    GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_FREEBATTLE_CHALLENGE_RES"), True)
        #GetMsgBoxManager()->DeleteMsgBox( MBW_FREEPVP_CHALLENGE );			// TO DO

def PacketHandler_GSFreeBattleStartNfy(pPacket) -> None:
    pStartNfy = pPacket

    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, pStartNfy.vRefreeLoc.x, pStartNfy.vRefreeLoc.y, pStartNfy.vRefreeLoc.z)

    GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_FREEPVP)
    pWorldConceptPVP = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_FREEPVP)
    pWorldConceptPVP.SetFreePvPReferPos(vPos)
    pWorldConceptPVP.SetFreePvPTarget(pStartNfy.hTarget)

    pWorldConceptPVP.SetPvpName(pStartNfy.hTarget)

def PacketHandler_GSFreeBattleOutSideNfy(pPacket) -> None:
    GetAlarmManager().FormattedAlarmMessage( "DST_FREEPVP_OUTSIDE_STAGE", False, None, dFREEPVP_OUTSIDE_STAGE_LIMIT_TIME )

def PacketHandler_GSFreeBattleInSideNfy(pPacket) -> None:
    CDboEventGenerator.TimeFixedNotifyMessage(False, "DST_FREEPVP_OUTSIDE_STAGE", None)

def PacketHandler_GSFreeBattleEndNfy(pPacket) -> None:
    pEndNfy = pPacket

    if pEndNfy.byFreeBattleResult == FREEBATTLE_RESULT_WIN:
        GetAlarmManager().FormattedAlarmMessage( "DST_FREEPVP_WIN", False, None, Logic_GetName( GetNtlSLGlobal().GetSobAvatar() ) )
    elif pEndNfy.byFreeBattleResult == FREEBATTLE_RESULT_LOSE:
        GetAlarmManager().FormattedAlarmMessage( "DST_FREEPVP_LOSE", False, None, Logic_GetName( GetNtlSLGlobal().GetSobAvatar() ) )
    else:
        GetAlarmManager().AlarmMessage("DST_FREEPVP_DRAW")

    GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)

    GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_FREEPVP)

    CNtlSLEventGenerator.TSFreeBattle()

def PacketHandler_GSWorldFreePvpZoneEnteredNfy(pPacket) -> None:
    pNfy = pPacket

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar:
        pSob = GetNtlSobManager().GetSobObject(pNfy.hSubject)
        if pSob:
            pSobAttr = pSob.GetSobAttr()

            pAvatarPlayer = CNtlSobPlayerAttr(pAvatar.GetSobAttr())

            if pSob.GetSerialID() == pAvatar.GetSerialID():
                if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_FREEPVP_ZONE) == False:
                    GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_FREEPVP_ZONE)

                pWorldConcept = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_FREEPVP_ZONE)
                if pWorldConcept:
                    pSobPlayerAttr = CNtlSobPlayerAttr(pSobAttr)
                    pSobPlayerAttr.SetIsInFreePvpZone(True)

                    pWorldConcept.ChangeState(WORLD_STATE_IDLE)
                    pWorldConcept.UpdateNames()

                    GetAlarmManager().AlarmMessage("DST_PVP_ZONE_ENTER")
            elif pSob.GetClassID() == SLCLASS_PLAYER:
                pSobPlayerAttr = CNtlSobPlayerAttr(pSobAttr)
                if pSobPlayerAttr:
                    pSobPlayerAttr.SetIsInFreePvpZone(True)

                Logic_SetHeadNameColor(pSob)
            elif pSob.GetClassID() == SLCLASS_PET:
                pSobOwner = GetNtlSobManager().GetSobObject(pSob.GetOwnerID())
                if pSobOwner:
                    pSobPlayerAttr = CNtlSobPlayerAttr(pSobAttr)
                    if pSobPlayerAttr:
                        pSobPlayerAttr.SetIsInFreePvpZone(True)

                    Logic_SetHeadNameColor(pSobOwner)

                    #if ( *(_DWORD *)(v3 + 48) != v13[12] )
                    Logic_SetHeadNameColor(pSob)

def PacketHandler_GSWorldFreePvpZoneLeftNfy(pPacket) -> None:
    pNfy = pPacket

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar:
        pSob = GetNtlSobManager().GetSobObject(pNfy.hSubject)
        if pSob:
            pSobAttr = pSob.GetSobAttr()

            pAvatarPlayer = CNtlSobPlayerAttr(pAvatar.GetSobAttr())

            if pSob.GetSerialID() == pAvatar.GetSerialID():
                if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_FREEPVP_ZONE):
                    pSobPlayerAttr = CNtlSobPlayerAttr(pSobAttr)
                    pSobPlayerAttr.SetIsInFreePvpZone(False)

                    pWorldConcept = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_FREEPVP_ZONE)
                    if pWorldConcept:
                        pWorldConcept.UpdateNames()

                    GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_FREEPVP_ZONE)
                    GetAlarmManager().AlarmMessage("DST_PVP_ZONE_LEFT")
            elif pSob.GetClassID() == SLCLASS_PLAYER:
                pSobPlayerAttr = CNtlSobPlayerAttr(pSobAttr)
                if pSobPlayerAttr:
                    pSobPlayerAttr.SetIsInFreePvpZone(False)

                Logic_SetHeadNameColor(pSob)
            elif pSob.GetClassID() == SLCLASS_PET:
                pSobOwner = GetNtlSobManager().GetSobObject(pSob.GetOwnerID())
                if pSobOwner:
                    pSobPlayerAttr = CNtlSobPlayerAttr(pSobAttr)
                    if pSobPlayerAttr:
                        pSobPlayerAttr.SetIsInFreePvpZone(False)

                    Logic_SetHeadNameColor(pSobOwner)
                    Logic_SetHeadNameColor(pSob)
