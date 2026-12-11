# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler.cpp` (5495 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
* File : DboPackethandler.cpp
* Author : Hong sungbock
* Copyright : (주)NTL
* Date : 2007. 1. 16
* Abstract : 패킷 핸들러 모음
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*****************************************************************************/

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from NtlCharacterState import *  # noqa: F403 (it is fine)
from NtlPacketUtil import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)
from DirectionLinkTable import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlClientNet import *  # noqa: F403 (it is fine)
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobQuestItem import *  # noqa: F403 (it is fine)
from NtlSobQuestItemAttr import *  # noqa: F403 (it is fine)
from NtlSobWorldItem import *  # noqa: F403 (it is fine)
from NtlWorldConceptNPCCommu import *  # noqa: F403 (it is fine)
from NtlWorldconceptTrade import *  # noqa: F403 (it is fine)
from NtlWorldConceptDBC import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobStatusAnimSyncManager import *  # noqa: F403 (it is fine)
from NtlSobMascot import *  # noqa: F403 (it is fine)
from NtlSobMascotAttr import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSobWorldItemAttr import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)
from NtlSoundMoodManager import *  # noqa: F403 (it is fine)


# dbo
from IconMoveManager import *  # noqa: F403 (it is fine)
from PacketProc import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from DboTSCTAgency import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from MascotFusion import *  # noqa: F403 (it is fine)
from ChatBalloonManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

from GMPopupGui import *  # noqa: F403 (it is fine)
from GMQuickSlotGui import *  # noqa: F403 (it is fine)

# discord
# #ifdef USE_DISCORD  (preprocessor? i barely know her)
from Discord import *  # noqa: F403 (it is fine)
# #endif


def PacketHandler_GSObjectCreate(pPacket) -> None:
    pObjCreate = pPacket

    RwV3d vLoc, vDir

    if pObjCreate.sObjectInfo.objType == OBJTYPE_PC:
        CNtlMath.MathRwV3dAssign(vLoc, pObjCreate.sObjectInfo.pcState.sCharStateBase.vCurLoc.x, pObjCreate.sObjectInfo.pcState.sCharStateBase.vCurLoc.y, pObjCreate.sObjectInfo.pcState.sCharStateBase.vCurLoc.z)
        CNtlMath.MathRwV3dAssign(vDir, pObjCreate.sObjectInfo.pcState.sCharStateBase.vCurDir.x, pObjCreate.sObjectInfo.pcState.sCharStateBase.vCurDir.y, pObjCreate.sObjectInfo.pcState.sCharStateBase.vCurDir.z)

        pPcBrief = &(pObjCreate.sObjectInfo.pcBrief)
        pCharState = &(pObjCreate.sObjectInfo.pcState)

        CNtlSLEventGenerator.SobPlayerCreate(SLCLASS_PLAYER, pObjCreate.handle, vLoc, vDir, pPcBrief, pCharState)
    elif pObjCreate.sObjectInfo.objType == OBJTYPE_MOB:
        CNtlMath.MathRwV3dAssign(vLoc, pObjCreate.sObjectInfo.mobState.sCharStateBase.vCurLoc.x, pObjCreate.sObjectInfo.mobState.sCharStateBase.vCurLoc.y, pObjCreate.sObjectInfo.mobState.sCharStateBase.vCurLoc.z)
        CNtlMath.MathRwV3dAssign(vDir, pObjCreate.sObjectInfo.mobState.sCharStateBase.vCurDir.x, pObjCreate.sObjectInfo.mobState.sCharStateBase.vCurDir.y, pObjCreate.sObjectInfo.mobState.sCharStateBase.vCurDir.z)

        pMobBrief = &(pObjCreate.sObjectInfo.mobBrief)
        pCharState = &(pObjCreate.sObjectInfo.mobState)

        CNtlSLEventGenerator.SobMonsterCreate(SLCLASS_MONSTER, pObjCreate.handle, vLoc, vDir, pMobBrief, pCharState)
    elif pObjCreate.sObjectInfo.objType == OBJTYPE_NPC:
        CNtlMath.MathRwV3dAssign(vLoc, pObjCreate.sObjectInfo.npcState.sCharStateBase.vCurLoc.x, pObjCreate.sObjectInfo.npcState.sCharStateBase.vCurLoc.y, pObjCreate.sObjectInfo.npcState.sCharStateBase.vCurLoc.z)
        CNtlMath.MathRwV3dAssign(vDir, pObjCreate.sObjectInfo.npcState.sCharStateBase.vCurDir.x, pObjCreate.sObjectInfo.npcState.sCharStateBase.vCurDir.y, pObjCreate.sObjectInfo.npcState.sCharStateBase.vCurDir.z)

        pNpcBrief = &(pObjCreate.sObjectInfo.npcBrief)
        pCharState = &(pObjCreate.sObjectInfo.npcState)

        # dragon ball camera 연출.
        if GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT) and Logic_IsDragonBallNPC(pNpcBrief.tblidx):
            bScheduling = GetNtlResourceManager().IsLoadScheduling()

            GetNtlResourceManager().SetLoadScheduling(False)
            CNtlSLEventGenerator.SobNpcCreate(SLCLASS_NPC, pObjCreate.handle, vLoc, vDir, pNpcBrief, pCharState, False)
            GetNtlResourceManager().SetLoadScheduling(bScheduling)

            # 자신이 소환한 용신일때만 카메라 연출을 한다. (2007.9.10 by agebreak)
            pDBC = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT)
            if pDBC.IsMyDragon():
                # 여기다가... dragon ball camera를 연출한다.
                CNtlSLEventGenerator.CameraDB(pObjCreate.handle)
        else:
            CNtlSLEventGenerator.SobNpcCreate(SLCLASS_NPC, pObjCreate.handle, vLoc, vDir, pNpcBrief, pCharState, True)

            pNpc = API_GetTableContainer().GetNpcTable().FindData(pNpcBrief.tblidx)
            if pNpc:
                if pNpc.dwFunc_Bit_Flag & NPC_FUNC_FLAG_PORTAL:
                    CNtlSLEventGenerator.PortalAddReq(pObjCreate.handle)

    elif pObjCreate.sObjectInfo.objType == OBJTYPE_SUMMON_PET:
        CNtlMath.MathRwV3dAssign(vLoc, pObjCreate.sObjectInfo.summonPetState.sCharStateBase.vCurLoc.x, pObjCreate.sObjectInfo.summonPetState.sCharStateBase.vCurLoc.y, pObjCreate.sObjectInfo.summonPetState.sCharStateBase.vCurLoc.z)
        CNtlMath.MathRwV3dAssign(vDir, pObjCreate.sObjectInfo.summonPetState.sCharStateBase.vCurDir.x, pObjCreate.sObjectInfo.summonPetState.sCharStateBase.vCurDir.y, pObjCreate.sObjectInfo.summonPetState.sCharStateBase.vCurDir.z)

        pCharState = &(pObjCreate.sObjectInfo.summonPetState)

        # 이 부분 잠시 검토
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        if pSobAvatar.GetSerialID() == pObjCreate.sObjectInfo.summonPetBrief.hOwner:
            pSummonPetInfo = GetNtlSLGlobal().GetAvatarSummonPetInfo()

            uPetBrief: "UPetData" = None
            uPetBrief.pPetProfile = &(pSummonPetInfo.sCharPf)

            CNtlSLEventGenerator.SobPetCreate(SLCLASS_PET, pSummonPetInfo.uiSerialId, vLoc, vDir, True, uPetBrief, pCharState)
            CNtlSLEventGenerator.SobSummonPetSpawnSync(pSummonPetInfo.sCharPf.hOwner, pSummonPetInfo.uiSerialId)

            # 자신의 Pet인경우에만 Pet UI를 뛰운다.
            CDboEventGenerator.SummonPet(True, pSummonPetInfo.uiSerialId)
        else:
            uPetBrief: "UPetData" = None
            uPetBrief.pPetBrief = &(pObjCreate.sObjectInfo.summonPetBrief)

            CNtlSLEventGenerator.SobPetCreate(SLCLASS_PET, pObjCreate.handle, vLoc, vDir, False, uPetBrief, pCharState)
            CNtlSLEventGenerator.SobSummonPetSpawnSync(pObjCreate.sObjectInfo.summonPetBrief.hOwner, pObjCreate.handle)
    elif pObjCreate.sObjectInfo.objType == OBJTYPE_DROPITEM:
        CNtlMath.MathRwV3dAssign(vLoc, pObjCreate.sObjectInfo.itemState.vCurLoc.x, pObjCreate.sObjectInfo.itemState.vCurLoc.y, pObjCreate.sObjectInfo.itemState.vCurLoc.z)

        pBrief = void( pObjCreate.sObjectInfo.itemBrief )
        pState = void( pObjCreate.sObjectInfo.itemState )
        pOptionSet = void(pObjCreate.sObjectInfo.itemOptionSet)

        CNtlSLEventGenerator.SobWorldItemCreate( SLCLASS_WORLD_ITEM, pObjCreate.handle, vLoc, OBJTYPE_DROPITEM, pBrief, pState, pOptionSet)

        pItemTbldat = API_GetTableContainer().GetItemTable().FindData(pObjCreate.sObjectInfo.itemBrief.tblidx)

        if pObjCreate.sObjectInfo.itemBrief.tblidx == DBO_BLANK_DRAGON_BALL_IDX:
            Logic_PlayGUISound(GSD_SYSTEM_DROP_DBALL)
        elif pItemTbldat.byItem_Type == ITEM_TYPE_UPGRADE_STONE_WEAPON or pItemTbldat.byItem_Type == ITEM_TYPE_UPGRADE_STONE_ARMOR or pItemTbldat.byItem_Type == ITEM_TYPE_GREATER_UPGRADE_STONE_WEAPON or pItemTbldat.byItem_Type == ITEM_TYPE_GREATER_UPGRADE_STONE_ARMOR or pItemTbldat.byItem_Type == ITEM_TYPE_DOWNGRADE_STONE_WEAPON or pItemTbldat.byItem_Type == ITEM_TYPE_DOWNGRADE_STONE_ARMOR:
            Logic_PlayGUISound(GSD_SYSTEM_DROP_POWER)
    elif pObjCreate.sObjectInfo.objType == OBJTYPE_DROPMONEY:
        CNtlMath.MathRwV3dAssign(vLoc, pObjCreate.sObjectInfo.moneyState.vCurLoc.x, pObjCreate.sObjectInfo.moneyState.vCurLoc.y, pObjCreate.sObjectInfo.moneyState.vCurLoc.z)

        pBrief = void( pObjCreate.sObjectInfo.moneyBrief )
        pState = void( pObjCreate.sObjectInfo.moneyState )
        pOptionSet = None

        CNtlSLEventGenerator.SobWorldItemCreate( SLCLASS_WORLD_ITEM, pObjCreate.handle, vLoc, OBJTYPE_DROPMONEY, pBrief, pState, pOptionSet)
    # Dynamic Object
    elif pObjCreate.sObjectInfo.objType == OBJTYPE_DYNAMIC:
        CNtlMath.MathRwV3dAssign(vLoc, pObjCreate.sObjectInfo.dynamicObjState.vCurLoc.x, pObjCreate.sObjectInfo.dynamicObjState.vCurLoc.y, pObjCreate.sObjectInfo.dynamicObjState.vCurLoc.z)

        # Create
        CNtlSLEventGenerator.SobDynamicObject( pObjCreate.sObjectInfo.dynamicObjBrief.hOwner, SLCLASS_DYNAMIC_OBJECT, pObjCreate.handle, pObjCreate.sObjectInfo.dynamicObjBrief.byObjectType, pObjCreate.sObjectInfo.dynamicObjBrief.idObjectTblidx, vLoc, pObjCreate.sObjectInfo.dynamicObjState.byState )

def PacketHandler_GSObjectDestroy(pPacket) -> None:
    pObjDestroy = pPacket
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobObj = GetNtlSobManager().GetSobObject(pObjDestroy.handle)

    if Logic_GetAvatarTargetHandle() == pObjDestroy.handle:
        Logic_SobTarget(INVALID_SERIAL_ID, INVALID_BYTE)

    if pSobAvatar.GetSerialID() != pObjDestroy.handle:
        # 자기 Pet인 경우에만 UI 이벤트를 보낸다.
        if pSobObj and pSobObj.GetClassID() == SLCLASS_PET and pSobObj.GetOwnerID() == pSobAvatar.GetSerialID():
            CDboEventGenerator.SummonPet(False, pObjDestroy.handle)

        CDboEventGenerator.CharObjDelete(pObjDestroy.handle)
        CNtlSLEventGenerator.SobDelete(pObjDestroy.handle)


#/ Process result packet when assisting
def PacketHandler_GSCrossFireRes(pPacket) -> None:
    pPartyCrossfireRes = pPacket

    pTarSobObj = GetNtlSobManager().GetSobObject(pPartyCrossfireRes.hTarget)
    if not pTarSobObj:
        return

    # The server does not judge the target. The CLA should determine if it is an attackable target.
    if Logic_IsEnemyTargetFromAvatarActor(pPartyCrossfireRes.hTarget) and pTarSobObj.CanHurted() and not Logic_isEnemyTargetOcclusion(pPartyCrossfireRes.hTarget):
        Logic_SobTarget(pPartyCrossfireRes.hTarget, INVALID_BYTE)
        #	CNtlSLEventGenerator::SobAttackSelect(pPartyCrossfireRes->hTarget); // by daneos: I dont think this is required ?

def PacketHandler_GSCharTargetLostNfy(pPacket) -> None:
    pRes = pPacket

    CNtlSLEventGenerator.SobTargetUpdate(pRes.hSubject, False)

def PacketHandler_GSCharTargetChanged(pPacket) -> None:
    pRes = pPacket

    CNtlSLEventGenerator.SobTargetChanged(pRes.hObject, pRes.hTarget)

def PacketHandler_GSPetCharInfo(pPacket) -> None:
    pPetCharInfo = pPacket

    pSummonPetInfo = GetNtlSLGlobal().GetAvatarSummonPetInfo()

    pSummonPetInfo.uiSerialId = pPetCharInfo.handle
    memcpy(pSummonPetInfo.sCharPf, pPetCharInfo.sSummonPetProfile, len(sSUMMON_PET_PROFILE))

    memcpy(pSummonPetInfo.sCharState.sCharStateBase, pPetCharInfo.sCharState.sCharStateBase, len(sCHARSTATE_BASE))

    iDataLen = pPetCharInfo.wCharStateSize - len(sCHARSTATE_BASE)
    if iDataLen > 0:
        memcpy(pSummonPetInfo.sCharState.sCharStateDetail, pPetCharInfo.sCharState.sCharStateDetail, iDataLen)

def PacketHandler_GSPetCharSkillInfo(pPacket) -> None:
    pPetSkillInfo = pPacket

    pSummonPetSkillInfo = GetNtlSLGlobal().GetAvatarSummonPetSkillInfo()
    # by daneos.. temporary
    pSummonPetSkillInfo.bySkillCount = 0  # pPetSkillInfo->bySkillCount;
    #memcpy(&pSummonPetSkillInfo->aSkillInfo, &pPetSkillInfo->aSkillInfo, sizeof(sSKILL_INFO_PET) * pSummonPetSkillInfo->bySkillCount );

def PacketHandler_GSPetCharInfoEnd(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # RwV3d vLoc, vDir;
    #
    # SSummonPetInfo *pSummonPetInfo = GetNtlSLGlobal()->GetAvatarSummonPetInfo();
    #
    # sCHARSTATE *pCharState = &(pSummonPetInfo->sCharState);
    #
    # CNtlMath::MathRwV3dAssign(&vLoc, pCharState->sCharStateBase.vCurLoc.x, pCharState->sCharStateBase.vCurLoc.y, pCharState->sCharStateBase.vCurLoc.z);
    # CNtlMath::MathRwV3dAssign(&vDir, pCharState->sCharStateBase.vCurDir.x, pCharState->sCharStateBase.vCurDir.y, pCharState->sCharStateBase.vCurDir.z);
    #
    # UPetData uPetBrief;
    # uPetBrief.pPetProfile = &(pSummonPetInfo->sCharPf);
    #
    # CNtlSLEventGenerator::SobPetCreate(SLCLASS_PET, pSummonPetInfo->uiSerialId, vLoc, vDir, TRUE, uPetBrief, pCharState);
    # CNtlSLEventGenerator::SobSummonPetSpawnSync(pSummonPetInfo->sCharPf.hOwner, pSummonPetInfo->uiSerialId);

def PacketHandler_GSPetCharDesapwnedNfy(pPacket) -> None:
    pSummonPetInfo = GetNtlSLGlobal().GetAvatarSummonPetInfo()
    pSummonPetInfo.uiSerialId = INVALID_SERIAL_ID

def PacketHandler_GSCharTeleportRes(pPacket) -> None:
    pTeleport = pPacket
    if pTeleport.wResultCode == GAME_SUCCESS:
        edType = GetDialogManager().GetOpendNPCDIalog()
        if edType != DIALOG_UNKNOWN:
            CDboEventGenerator.DialogEvent(DIALOGEVENT_NPC_BYEBYE, DIALOG_UNKNOWN, edType)

        # teleport 전에 정보를 clear 한다.
        # 정보 clear
        Logic_SobTarget(INVALID_SERIAL_ID, INVALID_BYTE)
        #CBalloonManager::GetInstance()->RemoveAllBalloonData();
        GetNtlGameCameraManager().EnableUpdateData(False)
        CNtlSLEventGenerator.CameraControlDelete( CAMERA_CONTROL_NPC )
        GetNtlWorldConcept().DeleteGradeWorldPlayConcept(WORLD_CONCEPT_SECOND_GRADE)
        GetInputActionMap().Reset()
        if GetNtlDTCinematicManager().IsRunning():
            GetNtlDTCinematicManager().Clear()
        CNtlSLEventGenerator.SobRevivalNotify()

        # 새로운 서버로 옮겨야 하는가?
        if pTeleport.bIsToMoveAnotherServer:
            GetDboGlobal().GetGamePacketGenerator().SendServerChangeReq()
        else:
            # 새로운 정보 setting.

            pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

            memcpy(pAvatarInfo.sCharState.sCharStateBase.vCurLoc, pTeleport.vNewLoc, len(sVECTOR3))
            memcpy(pAvatarInfo.sCharState.sCharStateBase.vCurDir, pTeleport.vNewDir, len(sVECTOR3))

            GetDboGlobal().GetGamePacketGenerator().SendEnterWorld()

            if pAvatarInfo.sWorldInfo.worldID == pTeleport.sWorldInfo.worldID:
                vNewPos: "RwV3d" = None
                vNewPos.x = pTeleport.vNewLoc.x
                vNewPos.y = pTeleport.vNewLoc.y
                vNewPos.z = pTeleport.vNewLoc.z

                vPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
                vSub: "RwV3d" = None
                RwV3dSubMacro(vSub, vNewPos, vPos)
                vSub.y = 0.0

                fTeleportLen = RwV3dLength(vSub)
                if fTeleportLen < 100.0:
                    sHStuff: "SWorldHeightStuff" = None
                    Logic_GetWorldHeight(vNewPos, sHStuff)

                    vNewPos.y = sHStuff.fFinialHeight
                    GetNtlSLGlobal().GetSobAvatar().SetPosition(vNewPos)

                    API_GetSLPacketGenerator().SendLoadingCompleteNfy()
                    API_GetSLPacketGenerator().SendCharSpawnReady()
                else:
                    CNtlSLEventGenerator.WorldChange(False)
            else:
                GetSceneManager().SetVisiblePlanet(True)

def PacketHandler_GSCharRevivalRes(pPacket) -> None:
    pRescue = pPacket
    if pRescue.wResultCode == GAME_SUCCESS:
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_MAINWORLD_WITH_POPO")
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_MAINWORLD" )
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_TLQ" )
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_TMQ" )
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_PARTY_DUNGEON" )
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_DOJO" )
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_CCBD")
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRescue.wResultCode, "GU_CHAR_REVIVAL_RES"), True)

def PacketHandler_GSCharCrescentPopoRevivalRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CHAR_CRESCENT_POPO_REVIVAL_RES)

    pRescue = pPacket

    if pRescue.wResultCode == GAME_SUCCESS:
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_MAINWORLD_WITH_POPO")
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_MAINWORLD")
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_TLQ")
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_TMQ")
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_PARTY_DUNGEON")
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_DOJO")
        GetMsgBoxManager().DeleteMsgBox("DST_REGEN_PLAYER_CCBD")
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRescue.wResultCode, "GU_CHAR_CRESCENT_POPO_REVIVAL_RES"), True)


def PacketHandler_GSItemCreate(pPacket) -> None:
    pItemCreate = pPacket
    pItemData = &pItemCreate.sItemData

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobItemAdd(pSobAvatar.GetSerialID(), pItemCreate.handle, pItemData.itemNo, pItemData.sOptionSet, pItemData.byPlace, pItemData.byPosition, pItemData.byStackcount, pItemData.byRank, pItemData.byGrade, pItemData.byCurrentDurability, pItemData.byCurrentDurability, pItemData.bNeedToIdentify, pItemData.byBattleAttribute, pItemData.byRestrictState, pItemData.awchMaker, pItemData.byDurationType, pItemData.nUseStartTime, pItemData.nUseEndTime)

    if pItemCreate.bIsNew:
        if pItemData.byPlace >= CONTAINER_TYPE_BAG_FIRST and pItemData.byPlace <= CONTAINER_TYPE_BAG_LAST:
            CDboEventGenerator.ItemCreatedEffect( pItemCreate.handle, (pItemData.byPlace - CONTAINER_TYPE_BAG1), pItemData.byPosition )

        if pItemData.bNeedToIdentify:
            GetAlarmManager().AlarmMessage( "DST_NOTIFY_GET_UNIDENTIFIED_ITEM" )
        else:
            GetAlarmManager().FormattedAlarmMessage("DST_NOTIFY_GET_ITEM", False, None, pItemData.byStackcount, Logic_GetItemName(pItemData.itemNo))

def PacketHandler_GSItemReplace(pPacket) -> None:
    pItemReplace = pPacket
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    # 삭제해주기 전에 Table을 가지고 와서 확인해야 한다.
    pItemTblDat = Logic_GetItemDataFromSob( pItemReplace.hDeleteItem )

    # Gamble
    if pItemTblDat.byItem_Type == ITEM_TYPE_GAMBLE:
        # 연출 플래쉬의 이름
        acBuffer = [None] * DBO_MAX_LENGTH_ITEM_ICON_NAME + 1  # was CHAR[DBO_MAX_LENGTH_ITEM_ICON_NAME + 1]
        sprintf_s( acBuffer, DBO_MAX_LENGTH_ITEM_ICON_NAME + 1, "%s", pItemTblDat.szIcon_Name )
        pcNewExtension = ".swf"
        pExtensionPos = strstr( acBuffer, ".png" )
        if pExtensionPos == None:
            NTL_ASSERTFAIL( "PacketHandler_GSItemReplace - invalid icon extension name" << pItemTblDat.szIcon_Name )
            return

        # 확장자 .png -> .swf 변경
        memcpy( pExtensionPos, pcNewExtension, strlen(pcNewExtension) * len(CHAR) )

        # 파일 이름 앞에 인식자 TB_Boom_
        acBuffer2 = [None] * DBO_MAX_LENGTH_ITEM_ICON_NAME +1  # was CHAR[DBO_MAX_LENGTH_ITEM_ICON_NAME +1 ]
        sprintf_s( acBuffer2, DBO_MAX_LENGTH_ITEM_ICON_NAME+1, "TB_Boom_%s", acBuffer )

        # Delete item
        if pItemReplace.byDeleteItemPlace >= CONTAINER_TYPE_BANK1 and pItemReplace.byDeleteItemPlace <= CONTAINER_TYPE_BANK4:
            # 창고의 아이템을 지운다
            CNtlSLEventGenerator.SobWarehouseItemDelete(pSobAvatar.GetSerialID(), pItemReplace.hDeleteItem, pItemReplace.byDeleteItemPlace, pItemReplace.byDeleteItemPos)
        else:
            CNtlSLEventGenerator.SobItemDelete(pSobAvatar.GetSerialID(), pItemReplace.hDeleteItem, pItemReplace.byDeleteItemPlace, pItemReplace.byDeleteItemPos)

        # Create item
        pITEM_DATA = &pItemReplace.sCreateItemData
        CNtlSLEventGenerator.SobItemAdd(pSobAvatar.GetSerialID(), pItemReplace.hCreateItem, pITEM_DATA.itemNo, pITEM_DATA.sOptionSet, pItemReplace.byDeleteItemPlace, pITEM_DATA.byPosition, pITEM_DATA.byStackcount, pITEM_DATA.byRank, pITEM_DATA.byGrade, pITEM_DATA.byCurrentDurability, pITEM_DATA.byCurrentDurability, pITEM_DATA.bNeedToIdentify, pITEM_DATA.byBattleAttribute, pITEM_DATA.byRestrictState, pITEM_DATA.awchMaker, pITEM_DATA.byDurationType, pITEM_DATA.nUseStartTime, pITEM_DATA.nUseEndTime)

        # Gamble effect
        CDboEventGenerator.GambleUseEffect( (pItemReplace.byDeleteItemPlace - CONTAINER_TYPE_BAG1), (pItemReplace.byDeleteItemPos), pItemReplace.hCreateItem, acBuffer2 )
    # others
    else:
        # Delete item
        if pItemReplace.byDeleteItemPlace >= CONTAINER_TYPE_BANK1 and pItemReplace.byDeleteItemPlace <= CONTAINER_TYPE_BANK4:
            # 창고의 아이템을 지운다
            CNtlSLEventGenerator.SobWarehouseItemDelete(pSobAvatar.GetSerialID(), pItemReplace.hDeleteItem, pItemReplace.byDeleteItemPlace, pItemReplace.byDeleteItemPos)
        else:
            CNtlSLEventGenerator.SobItemDelete(pSobAvatar.GetSerialID(), pItemReplace.hDeleteItem, pItemReplace.byDeleteItemPlace, pItemReplace.byDeleteItemPos)

        # Create item
        pITEM_DATA = &pItemReplace.sCreateItemData
        CNtlSLEventGenerator.SobItemAdd(pSobAvatar.GetSerialID(), pItemReplace.hCreateItem, pITEM_DATA.itemNo, pITEM_DATA.sOptionSet, pItemReplace.byDeleteItemPlace, pITEM_DATA.byPosition, pITEM_DATA.byStackcount, pITEM_DATA.byRank, pITEM_DATA.byGrade, pITEM_DATA.byCurrentDurability, pITEM_DATA.byCurrentDurability, pITEM_DATA.bNeedToIdentify, pITEM_DATA.byBattleAttribute, pITEM_DATA.byRestrictState, pITEM_DATA.awchMaker, pITEM_DATA.byDurationType, pITEM_DATA.nUseStartTime, pITEM_DATA.nUseEndTime )

        if pItemReplace.bIsNew:
            if pItemReplace.byDeleteItemPlace >= CONTAINER_TYPE_BAG_FIRST and pItemReplace.byDeleteItemPlace <= CONTAINER_TYPE_BAG_LAST:
                CDboEventGenerator.ItemCreatedEffect( pItemReplace.hCreateItem, (pItemReplace.byDeleteItemPlace - CONTAINER_TYPE_BAG1), pItemReplace.byDeleteItemPos )

            if pITEM_DATA.bNeedToIdentify:
                GetAlarmManager().AlarmMessage( "DST_NOTIFY_GET_UNIDENTIFIED_ITEM" )
            else:
                GetAlarmManager().FormattedAlarmMessage("DST_NOTIFY_GET_ITEM", False, None, pITEM_DATA.byStackcount, Logic_GetItemName(pItemReplace.hCreateItem))

def PacketHandler_GSItemDelete(pPacket) -> None:
    pItemDelRes = pPacket

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pItemDelRes.bySrcPlace >= CONTAINER_TYPE_BANK1 and pItemDelRes.bySrcPlace <= CONTAINER_TYPE_BANK4:
        # 창고의 아이템을 지운다
        CNtlSLEventGenerator.SobWarehouseItemDelete(pSobAvatar.GetSerialID(), pItemDelRes.hSrcItem, pItemDelRes.bySrcPlace, pItemDelRes.bySrcPos)
    else:
        CNtlSLEventGenerator.SobItemDelete(pSobAvatar.GetSerialID(), pItemDelRes.hSrcItem, pItemDelRes.bySrcPlace, pItemDelRes.bySrcPos)

def PacketHandler_GSItemDeleteRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_ITEM_DELETE_RES )

    pItemDelRes = pPacket

    if pItemDelRes.wResultCode != GAME_SUCCESS:
        Logic_EnableIcon( True, pItemDelRes.byPlace, pItemDelRes.byPos )
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pItemDelRes.wResultCode, "").c_str())
        return

def PacketHandler_GSItemMoveRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_ITEM_MOVE_RES )

    pItemMoveRes = pPacket

    if pItemMoveRes.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pItemMoveRes.wResultCode, "").c_str())
        return

    GetIconMoveManager().IconMoveEnd()

    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemMoveRes.hSrcItem ) )
    if pItem:
        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
        pITEM_TBLDAT = pItemAttr.GetItemTbl()

        if pItemMoveRes.byDestPlace == CONTAINER_TYPE_EQUIP:
            CNtlSLEventGenerator.TSItemEquip( pITEM_TBLDAT.tblidx )

        Logic_PlayItemPutDownSound(pITEM_TBLDAT,pItemMoveRes.byDestPlace)
    else:
        DBO_FAIL("Not exist sob item of handle : " << pItemMoveRes.hSrcItem)


    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobAvatarItemMove(pSobAvatar.GetSerialID(), pItemMoveRes.hSrcItem, pItemMoveRes.bySrcPlace, pItemMoveRes.bySrcPos, pItemMoveRes.hDestItem, pItemMoveRes.byDestPlace, pItemMoveRes.byDestPos)

    GetInfoWndManager().ShowInfoWindow( False )

def PacketHandler_GSItemStackMoveRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_ITEM_MOVE_STACK_RES )

    pItemStackMoveRes = pPacket

    if pItemStackMoveRes.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pItemStackMoveRes.wResultCode, "").c_str())
        return

    GetIconMoveManager().IconMoveEnd()

    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemStackMoveRes.hSrcItem ) )
    if pItem:
        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
        pITEM_TBLDAT = pItemAttr.GetItemTbl()

        Logic_PlayItemPutDownSound(pITEM_TBLDAT, pItemStackMoveRes.byDestPlace)
    else:
        DBO_FAIL("Not exist sob item of handle : " << pItemStackMoveRes.hSrcItem)

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobAvatarItemStackMove(pSobAvatar.GetSerialID(), pItemStackMoveRes.hSrcItem, pItemStackMoveRes.bySrcPlace, pItemStackMoveRes.bySrcPos, pItemStackMoveRes.byStackCount1, pItemStackMoveRes.hDestItem, pItemStackMoveRes.byDestPlace, pItemStackMoveRes.byDestPos, pItemStackMoveRes.byStackCount2)

    GetInfoWndManager().ShowInfoWindow( False )

def PacketHandler_GSItemUpdate(pPacket) -> None:
    pItemUpdateRes = pPacket
    pItemData = &pItemUpdateRes.sItemData

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobItemUpdate(pSobAvatar.GetSerialID(), pItemUpdateRes.handle, pItemData.itemNo, pItemData.sOptionSet, pItemData.byPlace, pItemData.byPosition, pItemData.byStackcount, pItemData.byRank, pItemData.byGrade, pItemData.byCurrentDurability, pItemData.byCurrentDurability, pItemData.bNeedToIdentify, pItemData.byBattleAttribute, pItemData.byRestrictState, pItemData.awchMaker, pItemData.byDurationType, pItemData.nUseStartTime, pItemData.nUseEndTime )

def PacketHandler_GSItemRepair(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_ITEM_REPAIR_RES)

    pResult = pPacket
    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ITEM_REPAIR_RES"), True )
        return

    Logic_PlayGUISound(GSD_SYSTEM_ITEM_REPAIR)

    pITEM_TBLDAT = Logic_GetItemDataFromSob(pResult.hItem)
    if pITEM_TBLDAT:
        pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()
        strItemName = pItemTextTable.GetText(pITEM_TBLDAT.Name)

        GetAlarmManager().FormattedAlarmMessage("DST_REPAIR_ITEM", False, None, Logic_FormatZeni(pResult.dwSpendedZenny), strItemName.c_str())
    else:
        DBO_FAIL("Not exist item table of item handle : " << pResult.hItem)

    CDboEventGenerator.DialogEvent(DIALOGEVENT_REPAIR, DIALOG_UNKNOWN, DIALOG_NPCSHOP)

def PacketHandler_GSItemRepairAll(pPacket) -> None:
    # 서버로부터 응답을 받았다
    API_GetSLPacketLockManager().Unlock(GU_ITEM_EQUIP_REPAIR_RES)

    pResult = pPacket
    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ITEM_EQUIP_REPAIR_RES"), True )
        return

    # %d 제니를 지불하고 모든 아이템을 수리하였습니다
    GetAlarmManager().FormattedAlarmMessage("DST_REPAIR_ALL_ITEM", False, None, Logic_FormatZeni(pResult.dwSpendedZenny))

    CDboEventGenerator.DialogEvent(DIALOGEVENT_REPAIR_ALL, DIALOG_UNKNOWN, DIALOG_NPCSHOP)

def PacketHandler_GSItemUseRes(pPacket) -> None:
    pItemUseRes = pPacket

    API_GetSLPacketLockManager().Unlock(GU_ITEM_USE_RES)

    if pItemUseRes.wResultCode != GAME_SUCCESS:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        CNtlSLEventGenerator.SysMsg(pSobAvatar.GetSerialID(), Logic_GetResultCodeString(pItemUseRes.wResultCode, "GU_ITEM_USE_RES").c_str())

        # It informs that the use of the item has failed.
        CNtlSLEventGenerator.SobItemUseResFailed(pSobAvatar.GetSerialID())

        return

    # If you succeeded in using items
    pItemData = sITEM_TBLDAT(API_GetTableContainer().GetItemTable().FindData(pItemUseRes.tblidxItem))
    if pItemData:
        if pItemData.byItem_Type == ITEM_TYPE_CAPSULE:
            CDboEventGenerator.CapsuleLockItem( True, PLACE_BAG, pItemUseRes.byPos, Logic_ConvertContainerTypeToBagIdx(pItemUseRes.byPlace))

    Logic_PlayGUISound(GSD_SYSTEM_ITEM_SPEND)


def PacketHandler_GSItemCancel(pPacket) -> None:
    pItemCancel = pPacket

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pItemCancel.handle == pSobAvatar.GetSerialID():
        CNtlSLEventGenerator.SysMsg(pSobAvatar.GetSerialID(), Logic_GetResultCodeString(pItemCancel.wResultCode, "").c_str())

    CNtlSLEventGenerator.SobItemCancel(pItemCancel.handle)

def PacketHandler_GSItemCastingDelayed(pPacket) -> None:
    pItemCastingDelayed = pPacket

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pItemCastingDelayed.handle) )

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pSkillStuff = pBeData.GetSkillStuff()
    pSkillStuff.fCurrCastingTime = (pItemCastingDelayed.dwCastingTime - pItemCastingDelayed.dwCastingTimeRemaining)/1000.
    pSkillStuff.fMaxCastingTime = pItemCastingDelayed.dwCastingTime/1000.0

def PacketHandler_GSItemAction(pPacket) -> None:
    pItemAction = pPacket
    if pItemAction.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(pItemAction.handle, Logic_GetResultCodeString(pItemAction.wResultCode, "").c_str())
        return

    pItemTable = API_GetTableContainer().GetItemTable()
    pItemTblData = sITEM_TBLDAT( pItemTable.FindData(pItemAction.itemTblidx) )

    pUseItemTbl = API_GetTableContainer().GetUseItemTable()
    pUseItemTblData = sUSE_ITEM_TBLDAT( pUseItemTbl.FindData(pItemTblData.Use_Item_Tblidx) )
    NTL_ASSERT(pUseItemTblData, "PacketHandler_GSItemAction => use item table data not found" << "(" << pItemTblData.Use_Item_Tblidx << ")")

    CNtlSLEventGenerator.SobItemUseAction( pItemAction.handle, pItemTblData.Use_Item_Tblidx, pItemAction.bySkillResultCount, pItemAction.aSkillResult )

    pSobObj = GetNtlSobManager().GetSobObject(pItemAction.handle)
    if pSobObj == None:
        return

    if pUseItemTblData.wAction_Animation_Index == INVALID_ANIMATIONID:
        if strlen(pUseItemTblData.szAction_Effect) > 0:
            vOffset: "RwV3d" = None
            fHeight = pUseItemTblData.byActionEffectPosition/(RwReal)100
            CNtlMath.MathRwV3dAssign(vOffset, 0.0, fHeight, 0.0)
            pSobObj.GetSobProxy().CreatePLChildEffect(pUseItemTblData.szAction_Effect, vOffset)
        DBO_WARNING_MESSAGE("pUseItemTblData->wAction_Animation_Index.. Idx: " << pItemTblData.tblidx)
        # I will process it later.
        #
        # CSystemEffectTable *pSystemEffTbl = pGameTbl->GetSystemEffectTbl();
        #
        # sSYSTEM_EFFECT_TBLDAT *pSystemEffTblData = reinterpret_cast<sSYSTEM_EFFECT_TBLDAT*>( pUseItemTblData->->FindData(pEffAffected->effectTblidx) );
        # NTL_ASSERT( pSystemEffTblData, "PacketHandler_GSEffectAffected => find not system effect table id ( " << pEffAffected->effectTblidx << ")" );
        #
        # RwBool bHealing = FALSE;
        # RwUInt8 byEffectType = pSystemEffTblData->byActive_Effect_Type;
        # if(byEffectType == SKILL_ACTIVE_TYPE_DH || byEffectType == SKILL_ACTIVE_TYPE_HOT)
        # {
        # bHealing = TRUE;
        # }
        #
        # CNtlSobProxy *pSobProxy = pSobObj->GetSobProxy();
        # NTL_ASSERT(pSobProxy, "PacketHandler_GSEffectAffected => sob proxy instance is null" << "sob class id( " << pSobObj->GetClassID() << " )" );
        # RwV3d vPos = pSobObj->GetPosition();
        # pSobProxy->CreatePLDamageBox(vPos, (RwUInt32)pEffAffected->fActualArgument, bHealing);
        #
        # if(pSystemEffTblData->strKeep_Effect_Name.size() > 0)
        # {
        # vPos.y += pSobProxy->GetPLEntityHeight() * (RwReal)pSystemEffTblData->byTarget_Effect_Position / 100.0f;
        # pSobProxy->CreatePLChildEffect(pSystemEffTblData->strKeep_Effect_Name.c_str(), vPos);
        # }
    else:
        if pItemAction.bySkillResultCount > 0:
            pTarSobObj = GetNtlSobManager().GetSobObject(pItemAction.aSkillResult[0].hTarget)
            if pTarSobObj:
                vPos = pSobObj.GetPosition()
                vTarPos = pTarSobObj.GetPosition()

                vDir: "RwV3d" = None
                RwV3dSubMacro(vDir, vTarPos, vPos)
                RwV3dNormalize(vDir, vDir)

                pSobObj.SetDirection(vDir)

        pSobObj.GetSobProxy().SetBaseAnimation(pUseItemTblData.wAction_Animation_Index, False)

    # Quest Item Use Event occurrence
    CNtlSLEventGenerator.TSItemUse( pItemAction )

def PacketHandler_GSItemDurDown(pPacket) -> None:
    pItemDurDown = pPacket

    CNtlSLEventGenerator.SobEquipItemDurDown( pItemDurDown.byDur )

def PacketHandler_GSItemDurUpdate(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.SobEquipItemDurUpdate( pResult.hItemHandle, pResult.byDur )

def PacketHandler_GSItemStackUpdate(pPacket) -> None:
    pResult = pPacket

    pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pResult.hItemHandle ) )
    NTL_ASSERT( pSobItem, "PacketHanler_GSItemUseRes : Item must be present" )

    Logic_SetItemStack( pSobItem, pResult.byStack )

    if pResult.bIsNew:
        byBagIndex = pSobItem.GetParentItemSlotIdx()
        if byBagIndex >= 0 and byBagIndex < NTL_MAX_BAGSLOT_COUNT:
            CDboEventGenerator.ItemCreatedEffect( pResult.hItemHandle, byBagIndex, pSobItem.GetItemSlotIdx() )

def PacketHandler_GSItemUpgradeRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_ITEM_UPGRADE_RES )

    pUpgrade = pPacket

    if pUpgrade.wResultCode == GAME_SUCCESS:
        bDestroyItem = False

        if pUpgrade.wResultMessageCode == ITEM_UPGRADE_RESULT_DESTROY:
            bDestroyItem = True

        CDboEventGenerator.ItemUpgradeResult(pUpgrade.wResultCode, pUpgrade.byItemGrade, pUpgrade.wResultMessageCode, pUpgrade.byStoneStack, pUpgrade.byCoreStack)
        CNtlSLEventGenerator.SobItemUpgrade( pUpgrade.byItemGrade, pUpgrade.byItemPlace, pUpgrade.byItemPos, pUpgrade.byStonePlace, pUpgrade.byStonePos, pUpgrade.byStoneStack, pUpgrade.byCorePlace, pUpgrade.byCorePos, pUpgrade.byCoreStack, bDestroyItem )

        # When Item upgrade succeeds, it sends event to TS
        if pUpgrade.wResultMessageCode == ITEM_UPGRADE_RESULT_SUCCESS:
            CNtlSLEventGenerator.TSItemUpgrade()
    else:
        CDboEventGenerator.ItemUpgradeResult(pUpgrade.wResultCode, pUpgrade.byItemGrade, pUpgrade.wResultMessageCode, pUpgrade.byStoneStack, pUpgrade.byCoreStack)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pUpgrade.wResultCode, "GU_ITEM_UPGRADE_RES"), True )

# tw: every container is sorted on its own, merged stacks are deleted first and then every item takes its new slot
def PacketHandler_GSInventorySortRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_INVENTORY_SORT_RES )

    pRes = pPacket

    if pRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRes.wResultCode, "GU_INVENTORY_SORT_RES"), True )
        return

    hAvatar = Logic_GetAvatarHandle()
    bBank = pRes.byInventoryType == 2

    for i in range(0, pRes.byContainerCount and i < NTL_MAX_SORT_CONTAINER):
        rContainer = pRes.aContainer[i]

        for j in range(0, rContainer.byDelCount and j < NTL_MAX_BAG_ITEM_SLOT):
            if bBank:
                CNtlSLEventGenerator.SobWarehouseItemDelete(hAvatar, rContainer.delItem[j].hItem, rContainer.byPlace, rContainer.delItem[j].byPos)
            else:
                CNtlSLEventGenerator.SobItemDelete(hAvatar, rContainer.delItem[j].hItem, rContainer.byPlace, rContainer.delItem[j].byPos)

        for j in range(0, rContainer.byMoveCount and j < NTL_MAX_BAG_ITEM_SLOT):
            CNtlSLEventGenerator.SobItemSort(hAvatar, rContainer.moveItem[j].hItem, rContainer.byPlace, rContainer.moveItem[j].byPos, rContainer.moveItem[j].byStack, j + 1 == rContainer.byMoveCount)

    awcBuffer = [None] * 256  # was WCHAR[256]
    swprintf_s(awcBuffer, 256, GetDisplayStringManager().GetString("DST_INVENTORY_SORT_SUCCESS"), GetDisplayStringManager().GetString(bBank ? "DST_WAREHOUSE_NAME" : "DST_MAINMENU_INVEN"))

    GetAlarmManager().AlarmMessage(awcBuffer, CAlarmManager.ALARM_ACTION_NOTIFY | CAlarmManager.ALARM_TYPE_CHAT_WARN)

# tw: a coupon always succeeds, the item gets the coupon grade for a limited time and is bound
def PacketHandler_GSItemUpgradeByCouponRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_ITEM_UPGRADE_BY_COUPON_RES )

    pRes = pPacket

    if pRes.wResultCode != GAME_SUCCESS:
        CDboEventGenerator.ItemUpgradeResult(pRes.wResultCode, 0, ITEM_UPGRADE_RESULT_FAIL, 0, 0)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRes.wResultCode, "GU_ITEM_UPGRADE_BY_COUPON_RES"), True )
        return

    if pRes.byItemPlace >= CONTAINER_TYPE_BAG_FIRST and pRes.byItemPlace <= CONTAINER_TYPE_BAG_LAST:
        pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
        pBagItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pInventory.GetBagItem(pRes.byItemPlace - CONTAINER_TYPE_BAG1)))
        pItem = pBagItem ? pBagItem.GetChildItem(pRes.byItemPos) : None

        if pItem:
            pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
            pItemAttr.SetDurationType(pRes.byDurationType)
            pItemAttr.SetStartTime(pRes.nUseStartTime)
            pItemAttr.SetEndTime(pRes.nUseEndTime)

    CNtlSLEventGenerator.SobItemRestrictUpdate(pRes.byItemPlace, pRes.byItemPos, pRes.byRestrictState)

    CDboEventGenerator.ItemUpgradeResult(pRes.wResultCode, pRes.byGrade, ITEM_UPGRADE_RESULT_SUCCESS, pRes.byCouponStack, 0)
    CNtlSLEventGenerator.SobItemUpgrade(pRes.byGrade, pRes.byItemPlace, pRes.byItemPos, pRes.byCouponPlace, pRes.byCouponPos, pRes.byCouponStack, CONTAINER_TYPE_NONE, INVALID_BYTE, 0, False)

def Packethandler_GSItemUpgradeAllNfy(pPacket) -> None:
    pUpgrade = pPacket

    CNtlSLEventGenerator.SobEquipItemUpgradeAll( NTL_ITEM_UPGRADE_EQUIP_COUNT, pUpgrade.abyGrade )

def PacketHandler_GSItemChangeOptionRes(pPacket) -> None:
    pRes = pPacket

    if pRes.wResultCode == GAME_SUCCESS:
        CDboEventGenerator.ItemChangeOptionResult((void*)&pRes.sItemOptionSet, pRes.byKitRemainStack)

        CNtlSLEventGenerator.SobItemChangeOptionSet((void*)&pRes.sItemOptionSet, pRes.byItemPlace, pRes.byItemPos, pRes.byKitPlace, pRes.byKitPos, pRes.byKitRemainStack)
    else:
        CDboEventGenerator.ItemChangeOptionResult(None, pRes.byKitRemainStack)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRes.wResultCode, "GU_ITEM_CHANGE_OPTION_RES"), True)

def Packethandler_GSItemChangeBattleAttributeRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_ITEM_CHANGE_BATTLE_ATTRIBUTE_RES)

    pUpgrade = pPacket

    if pUpgrade.wResultCode == GAME_SUCCESS:
        CDboEventGenerator.ItemChangeBattleAttributeResult(pUpgrade.wResultCode, pUpgrade.byBattleAttribute)

        CNtlSLEventGenerator.SobItemChangeBattleAttribute(pUpgrade.byBattleAttribute, pUpgrade.byItemPlace, pUpgrade.byItemPos)
    else:
        CDboEventGenerator.ItemChangeBattleAttributeResult(pUpgrade.wResultCode)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pUpgrade.wResultCode, "GU_ITEM_UPGRADE_RES"), True)

def Packethandler_QuickTeleportLoadRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_QUICK_TELEPORT_LOAD_RES)

    pRes = pPacket

    if pRes.wResultCode == GAME_SUCCESS:
        # event
        CDboEventGenerator.EventQuickTeleportLoad(pRes.byCount, pRes.asData)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRes.wResultCode, "GU_QUICK_TELEPORT_LOAD_RES"), True)

def Packethandler_QuickTeleportUpdateRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_QUICK_TELEPORT_UPDATE_RES)

    pRes = pPacket

    if pRes.wResultCode == GAME_SUCCESS:
        # event
        CDboEventGenerator.EventQuickTeleportUpdate(pRes.aData)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRes.wResultCode, "GU_QUICK_TELEPORT_UPDATE_RES"), True)

def Packethandler_QuickTeleportDelRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_QUICK_TELEPORT_DEL_RES)

    pRes = pPacket

    if pRes.wResultCode == GAME_SUCCESS:
        # event
        CDboEventGenerator.EventQuickTeleportDelete(pRes.bySlot)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRes.wResultCode, "GU_QUICK_TELEPORT_DEL_RES"), True)

def Packethandler_QuickTeleportUseRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_QUICK_TELEPORT_USE_RES)

    pRes = pPacket

    if pRes.wResultCode == GAME_SUCCESS:
        # event
        CDboEventGenerator.EventQuickTeleportMove(pRes.bySlot)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRes.wResultCode, "GU_QUICK_TELEPORT_USE_RES"), True)

def PacketHandler_GSItemLuckyDrop(pPacket) -> None:
    pLuckyDrop = pPacket
    pSobObj = GetNtlSobManager().GetSobObject(pLuckyDrop.hMobhandle)
    if pSobObj:
        vPos = pSobObj.GetPosition()
        pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_LUCKY_DROP)
        if pPLEntity:
            pPLEntity.SetPosition(vPos)

        Logic_PlayGUISound(GSD_SYSTEM_DROP_LUCKY)

def PacketHandler_GSItemSealRes(pPacket) -> None:
    pResult = pPacket

    API_GetSLPacketLockManager().Unlock(GU_ITEM_SEAL_RES)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ITEM_SEAL_RES"), True)
        return

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    pBagItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pInventory.GetBagItem(pResult.bySealPlace - CONTAINER_TYPE_BAG1)))  # convert item place to bag slot
    NTL_ASSERT(pBagItem, "PacketHandler_GSItemSealRes Bag is must present")

    pItem = pBagItem.GetChildItem(pResult.bySealPos)
    NTL_ASSERT(pItem, "PacketHandler_GSItemSealRes Item must present")

    Logic_SetItemStack(pItem, pResult.bySealStack)

    CNtlSLEventGenerator.SobItemRestrictUpdate(pResult.byItemPlace, pResult.byItemPos, pResult.byRestrictState)

def PacketHandler_GSItemSealExtractRes(pPacket) -> None:
    pResult = pPacket

    API_GetSLPacketLockManager().Unlock(GU_ITEM_SEAL_EXTRACT_RES)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ITEM_SEAL_EXTRACT_RES"), True)
        return

    CNtlSLEventGenerator.SobItemRestrictUpdate(pResult.byItemPlace, pResult.byItemPos, pResult.byRestrictState)

def PacketHandler_GSPartySelectStateNfy(pPacket) -> None:
    pResult = pPacket

    # event
    CNtlSLEventGenerator.EventPartySelectState(pResult.hTarget, pResult.bySelectState)

def PacketHandler_GSPartySelectStateRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PARTY_SELECT_STATE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_SELECT_STATE_RES"))
        return

    # event
    CNtlSLEventGenerator.EventPartySelectState(Logic_GetAvatarHandle(), pResult.bySelectState)

def PacketHandler_GSPartySelectStateInitNfy(pPacket) -> None:
    pResult = pPacket

    # event
    CNtlSLEventGenerator.EventPartySelectStateInit(pResult.bySelectState, pResult.dwParam, pResult.bLastStage)


def PacketHandler_GSUltimateDungeonEnterRes(pPacket) -> None:
    pResult = pPacket

    API_GetSLPacketLockManager().Unlock(GU_ULTIMATE_DUNGEON_ENTER_RES)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ULTIMATE_DUNGEON_ENTER_RES"), True)
        return

    # Event
    CNtlSLEventGenerator.SLUDEnterRes()

def PacketHandler_GSBattleDungeonEnterRes(pPacket) -> None:
    pResult = pPacket

    API_GetSLPacketLockManager().Unlock(GU_BATTLE_DUNGEON_ENTER_RES)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BATTLE_DUNGEON_ENTER_RES"), True)
        return

def PacketHandler_GSBattleDungeonLeaveRes(pPacket) -> None:
    pResult = pPacket

    API_GetSLPacketLockManager().Unlock(GU_BATTLE_DUNGEON_LEAVE_RES)

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BATTLE_DUNGEON_LEAVE_RES"), True)
        return

def PacketHandler_GSBattleDungeonStateUpdateNfy(pPacket) -> None:
    pResult = pPacket

    # Event
    CNtlSLEventGenerator.EventBattleDungeonStateUpdate(pResult.byStage, pResult.titleTblidx, pResult.subTitleTblidx, pResult.dwLimitTime)

def PacketHandler_GSBattleDungeonStageClearNfy(pPacket) -> None:
    pResult = pPacket

    # Event
    CNtlSLEventGenerator.EventBattleDungeonStageClear()

def PacketHandler_GSBattleDungeonLimitTimeStartNfy(pPacket) -> None:
    pResult = pPacket

    # Event
    CNtlSLEventGenerator.EventBattleDungeonLimitTime(pResult.dwLimitTime, True)

def PacketHandler_GSBattleDungeonLimitTimeEndNfy(pPacket) -> None:
    pResult = pPacket

    # Event
    CNtlSLEventGenerator.EventBattleDungeonLimitTime(0, False)

def PacketHandler_GSBattleDungeonFailNfy(pPacket) -> None:
    pResult = pPacket

    # Event
    CNtlSLEventGenerator.EventBattleDungeonFail()

def PacketHandler_GSBattleDungeonRewardFinishNfy(pPacket) -> None:
    pResult = pPacket

    # Event
    CNtlSLEventGenerator.EventBattleDungeonRewardFinish()

def PacketHandler_GSQuestItemCreate(pPacket) -> None:
    pCreate = pPacket

    CNtlSLEventGenerator.SobQuestItemAdd( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pCreate.qItemTblidx, pCreate.byPos, pCreate.byCurCount )

    # 메세지 출력
    wstrName: "str" = None
    pQuestItemTextTable = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()
    pQuestItemData = sQUESTITEM_TBLDAT( API_GetTableContainer().GetQuestItemTable().FindData( pCreate.qItemTblidx ) )
    pQuestItemTextTable.GetText( pQuestItemData.ItemName, wstrName )
    GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_GET_QUEST_ITEM", False, None, wstrName.c_str(), pCreate.byCurCount)

    Logic_PlayGUISound(GSD_QUEST_ITEM_GET)

def PacketHandler_GSQuestItemUpdateNfy(pPacket) -> None:
    pUpdate = pPacket

    # 메세지 출력
    wstrName: "str" = None
    pQuestItemTextTable = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()
    pQuestItemAttr = CNtlSobQuestItemAttr( GetNtlSLGlobal().GetSobAvatar().GetQuestInventory().GetQuestItemFromIdx( pUpdate.byPos ).GetSobAttr() )
    if pQuestItemAttr.GetStackNum() < pUpdate.byCurCount:
        pQuestItemTextTable.GetText( pQuestItemAttr.GetQuestItemTbl().ItemName, wstrName )
        GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_GET_QUEST_ITEM", False, None, wstrName.c_str(), pUpdate.byCurCount, pQuestItemAttr.GetStackNum())

    CNtlSLEventGenerator.SobQuestItemUpdate( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pUpdate.byPos, pUpdate.byCurCount )

def PacketHandler_GSQuestItemMoveRes(pPacket) -> None:
    pMove = pPacket

    API_GetSLPacketLockManager().Unlock( GU_QUEST_ITEM_MOVE_RES )

    if pMove.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), Logic_GetResultCodeString(pMove.wResultCode, "").c_str())
        return

    GetIconMoveManager().IconMoveEnd()

    pSobQuestItem = CNtlSobQuestItem(pMove)

    if pSobQuestItem:
        pSobQuestItemAttr = CNtlSobQuestItemAttr(pSobQuestItem.GetSobAttr())
        pQuestItemTbl = pSobQuestItemAttr.GetQuestItemTbl()
    else:
        DBO_FAIL("Not exist sob Quest item of handle : " << pMove.dwSrcTblidx )

    CNtlSLEventGenerator.SobAvatarQuestItemMove( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pMove.bySrcPos, pMove.dwSrcTblidx, pMove.byDestPos, pMove.dwDestTblidx )

    GetInfoWndManager().ShowInfoWindow( False )

def PacketHandler_GSQuestItemDeleteRes(pPacket) -> None:
    pDelete = pPacket

    API_GetSLPacketLockManager().Unlock( GU_QUEST_ITEM_DELETE_RES )

    if pDelete.wResultCode != GAME_SUCCESS:
        CDboEventGenerator.EnableItemIcon( True, PLACE_QUESTBAG, pDelete.byDeletePos )
        CNtlSLEventGenerator.SysMsg( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), Logic_GetResultCodeString(pDelete.wResultCode, "").c_str())

def PacketHandler_GSQuestItemDeleteNfy(pPacket) -> None:
    pDelete = pPacket

    CNtlSLEventGenerator.SobQuestItemDelete( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pDelete.byDeletePos )


def PacketHandler_GSWorldItemPickRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_ITEM_PICK_RES )

    pWorldItemPickRes = pPacket

    if pWorldItemPickRes.wResultCode == GAME_SUCCESS:
        if pWorldItemPickRes.bByPartyHunting:
            return

        Logic_PlayGUISound(GSD_SYSTEM_ITEM_GET)

        CNtlSLEventGenerator.TSItemGet( pWorldItemPickRes.itemTblidx )
        Logic_SendTutorialCondition(ETL_CONDITION_TYPE_LOOT_ITEM)
    else:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pWorldItemPickRes.wResultCode, "").c_str())

def PacketHandler_GSWorldZennyPickRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_ZENNY_PICK_RES )

    pWorldZennyPickRes = pPacket

    if pWorldZennyPickRes.wResultCode == GAME_SUCCESS:
        if pWorldZennyPickRes.bSharedInParty:
            # Gets Jenny by party distribution (%S out of %s)
            # This message comes from the party, not GAIN, when you get it at the party.

            if pWorldZennyPickRes.dwBonusZenny > 0:
                GetAlarmManager().FormattedAlarmMessage("DST_PARTY_GET_ZENNY_AND_BONUS", False, None, Logic_FormatZeni(pWorldZennyPickRes.dwOriginalZenny), Logic_FormatZeni(pWorldZennyPickRes.dwAcquisitionZenny), Logic_FormatZeni(pWorldZennyPickRes.dwBonusZenny))
            else:
                GetAlarmManager().FormattedAlarmMessage("DST_PARTY_GET_ZENNY", False, None, Logic_FormatZeni(pWorldZennyPickRes.dwOriginalZenny), Logic_FormatZeni(pWorldZennyPickRes.dwZenny))
        else:
            if pWorldZennyPickRes.dwBonusZenny > 0:  # PC bonus Zeni acquisition
                GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_GET_ZENNY_AND_BONUS", False, None, Logic_FormatZeni(pWorldZennyPickRes.dwAcquisitionZenny), Logic_FormatZeni(pWorldZennyPickRes.dwBonusZenny) )
            else:  # Generic Zeni acquisition
                GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_GET_ZENNY", False, None, Logic_FormatZeni(pWorldZennyPickRes.dwZenny) )
    else:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pWorldZennyPickRes.wResultCode, "").c_str())

def PacketHandler_GSCharDestMove(pPacket) -> None:
    pDestMove = pPacket

    #// Dest location counter는 반드시 1 이상이어야 한다
    #if ( 0 == pDestMove->byDestLocCount )
    #{
    #	DBO_FAIL( "A dest location counter must be one more." );
    #	return;
    #}

    #// Dest location counter는 반드시 DBO_MAX_NEXT_DEST_LOC_COUNT 보다 작거나 같아야 한다
    #if ( pDestMove->byDestLocCount > DBO_MAX_NEXT_DEST_LOC_COUNT )
    #{
    #	DBO_FAIL( "A dest location counter must be less equal than DBO_MAX_NEXT_DEST_LOC_COUNT." );
    #	return;
    #}

    #if ( !Logic_IsBus( pDestMove->handle ) )
    #{
    #	RwV3d vCurrLoc;
    #	NtlLocationDecompress(&pDestMove->vCurLoc, &vCurrLoc.x, &vCurrLoc.y, &vCurrLoc.z);

    #	RwV3d* pNodeList = new RwV3d[ pDestMove->byDestLocCount ];

    #	if ( NULL == pNodeList )
    #	{
    #		DBO_FAIL( "Creating dest location nodes is failed." );
    #		return;
    #	}

    #	for ( int i = 0; i < (int)pDestMove->byDestLocCount; ++i )
    #	{
    #		NtlLocationDecompress(&pDestMove->avDestLoc[i], &pNodeList[i].x, &pNodeList[i].y, &pNodeList[i].z);
    #	}

    #	CNtlSLEventGenerator::SobDestMove( pDestMove->handle, pDestMove->byMoveFlag, vCurrLoc, pNodeList[0], 0, pDestMove->byDestLocCount, pNodeList );

    #	if ( pNodeList )
    #	{
    #		delete [] pNodeList;
    #	}
    #}
    #else
    #{
    #	RwV3d vCurrLoc, vDest;

    #	NtlLocationDecompress(&pDestMove->vCurLoc, &vCurrLoc.x, &vCurrLoc.y, &vCurrLoc.z);
    #	NtlLocationDecompress(&pDestMove->avDestLoc[0], &vDest.x, &vDest.y, &vDest.z);

    #	if ( pDestMove->bHaveSecondDestLoc )
    #	{
    #		RwV3d vSecondDest;

    #		NtlLocationDecompress(&pDestMove->vSecondDestLoc, &vSecondDest.x, &vSecondDest.y, &vSecondDest.z);

    #		CNtlSLEventGenerator::SobSecondDestMove( pDestMove->handle, pDestMove->byMoveFlag, vCurrLoc, vDest, vSecondDest, 0 );
    #	}
    #	else
    #	{
    #		CNtlSLEventGenerator::SobSecondDestMove( pDestMove->handle, pDestMove->byMoveFlag, vCurrLoc, vDest, vDest, 0 );
    #	}
    #}

def PacketHandler_GSCharMove(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    # sGU_CHAR_MOVE *pMove = (sGU_CHAR_MOVE*)pPacket;
    #
    # RwV3d vLoc, vDir;
    #
    # NtlLocationDecompress(&pMove->vCurLoc, &vLoc.x, &vLoc.y, &vLoc.z);
    # NtlDirectionDecompress(&pMove->vCurDir, &vDir.x, &vDir.y, &vDir.z);
    #
    # if(pMove->byMoveDirection == NTL_MOVE_NONE)
    # CNtlSLEventGenerator::SobMoveStop(pMove->handle, vLoc, vDir, 0);
    # else
    # CNtlSLEventGenerator::SobMove(pMove->handle, pMove->byMoveDirection, pMove->byMoveFlag, vLoc, vDir, 0);

def PacketHandler_GSCharMoveSync(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    # sGU_CHAR_MOVE_SYNC* pMoveSync = (sGU_CHAR_MOVE_SYNC*)pPacket;
    # RwV3d vLoc, vDir;
    # SVector2RwV3d(vLoc, pMoveSync->vCurLoc);
    # SVector2RwV3d(vDir, pMoveSync->vCurDir);
    #
    # CNtlSLEventGenerator::SobMoveSync(pMoveSync->handle, vLoc, vDir, pMoveSync->dwTimeStamp);

# tw: the server relays the flying player's periodic UG_CHAR_AIR_MOVE_SYNC, the air move behavior
# of the other clients puts the player back on that position
def PacketHandler_GSCharAirMoveSync(pPacket) -> None:
    pMoveSync = pPacket

    RwV3d vLoc, vDir
    NtlLocationDecompress(pMoveSync.vCurLoc, vLoc.x, vLoc.y, vLoc.z)
    NtlDirectionDecompress(pMoveSync.vCurDir, vDir.x, vDir.y, vDir.z)

    CNtlSLEventGenerator.SobMoveSync(pMoveSync.handle, vLoc, vDir, 0)

# tw: another player reported that an object blocks its move, the ground move of the other
# clients holds the character there and keeps it moving at the reported rate
def PacketHandler_GSCharMoveCollision(pPacket) -> None:
    pCollision = pPacket

    RwV3d vLoc, vDir
    NtlLocationDecompress(pCollision.vCurLoc, vLoc.x, vLoc.y, vLoc.z)
    NtlDirectionDecompress(pCollision.vCurDir, vDir.x, vDir.y, vDir.z)

    # the tw client takes the forced direction from the heading as well
    vDirForced = vDir

    CNtlSLEventGenerator.SobMoveCollision(pCollision.handle, vLoc, vDir, vDirForced, pCollision.fForcedSpeed)

def PacketHandler_GSCharMoveCollisionEnd(pPacket) -> None:
    pCollisionEnd = pPacket

    vLoc: "RwV3d" = None
    NtlLocationDecompress(pCollisionEnd.vCurLoc, vLoc.x, vLoc.y, vLoc.z)

    CNtlSLEventGenerator.SobMoveCollisionEnd(pCollisionEnd.handle, vLoc)

def PacketHandler_GSCharFollowMove(pPacket) -> None:
    pFollowMove = pPacket

    pSobObj = GetNtlSobManager().GetSobObject(pFollowMove.handle)
    if pSobObj == None:
        return

    if pSobObj.GetFlags() & SLFLAG_SERVER_SENDER:
        return


    vLoc: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vLoc, 0.0, 0.0, 0.0)

    CNtlSLEventGenerator.SobFollowMove(pFollowMove.handle, pFollowMove.hTarget, pFollowMove.byMoveFlag, vLoc, pFollowMove.fDistance, pFollowMove.byMovementReason, pFollowMove.dwTimeStamp)

def PacketHandler_GSCharChangeHeading(pPacket) -> None:
    pChangeHeading = pPacket
    pSobObj = GetNtlSobManager().GetSobObject(pChangeHeading.handle)
    NTL_ASSERT(pSobObj, "CGamePacketHandler::CharChangeHeading => handle( " << pChangeHeading.handle << " ) is invalid" )
    if not pSobObj:
        return

    vDir: "RwV3d" = None

    NtlDirectionDecompress(pChangeHeading.vNewHeading, vDir.x, vDir.y, vDir.z)

    pSobObj.SetDirection(vDir)

    # tw: a moving character turns its own prediction as well, else the next frame turns it back
    CNtlSLEventGenerator.SobChangeHeading(pChangeHeading.handle, vDir)

def PacketHandler_GSCharDirectionFloat(pPacket) -> None:
    pFloat = pPacket

    CNtlSLEventGenerator.SobDirectionFloat(pFloat.hSubject, pFloat.byMoveDirection)

def PacketHandler_GSCharNonBattleMovePatternSync(pPacket) -> None:
    pUnitIdxNfy = pPacket

    Logic_GetMovePatternSync(pUnitIdxNfy.hBotHandle, pUnitIdxNfy.unitIdx)

    CNtlSLEventGenerator.SobMovePatternSync(pUnitIdxNfy.hBotHandle, pUnitIdxNfy.unitIdx)

def PacketHandler_GSCharFightingMode(pPacket) -> None:
    pFightingMode = pPacket
    CNtlSLEventGenerator.SobFightingMode(pFightingMode.handle, pFightingMode.bFightMode)

def PacketHandler_GSCharActionAttack(pPacket) -> None:
    pActAttack = pPacket

    CNtlSLEventGenerator.SobAttack(pActAttack.hSubject, pActAttack.hSubject, pActAttack.hTarget, pActAttack.bChainAttack, pActAttack.byAttackResult, pActAttack.byAttackSequence, pActAttack.byBlockedAction, pActAttack.attackResultValue, 0, pActAttack.fReflectedDamage, pActAttack.lpEpRecovered, pActAttack.dwLpEpEventId)

    CNtlSLEventGenerator.SobAttacked(pActAttack.hTarget, pActAttack.hSubject)

def PacketHandler_GSCharSpecialAttack(pPacket) -> None:
    pAttack = pPacket

    CNtlSLEventGenerator.SobSpecialAttack(pAttack.hAttacker, pAttack.hAttacker, pAttack.hTarget, pAttack.byAttackType, pAttack.bySourceType, pAttack.sourceTblidx, pAttack.byAttackResult, pAttack.attackResultValue)

    CNtlSLEventGenerator.SobAttacked(pAttack.hTarget, pAttack.hAttacker)

def PacketHandler_GSCharBlockingCoolTimeNfy(pPacket) -> None:
    pBlockingNft = pPacket

    CNtlSLEventGenerator.BlockingNfy(False, pBlockingNft.dwCoolTimeRemaining)

def PacketHandler_GSCharGuardCrush(pPacket) -> None:
    pGuardCrush = pPacket
    CNtlSLEventGenerator.SobGuardCrush(pGuardCrush.hSubject)


def PacketHandler_GSCharJump(pPacket) -> None:
    pJump = pPacket

    RwV3d vDir,vJumpDir

    NtlDirectionDecompress(pJump.vCurrentHeading, vDir.x, vDir.y, vDir.z)
    NtlDirectionDecompress(pJump.vJumpDir, vJumpDir.x, vJumpDir.y, vJumpDir.z)

    CNtlSLEventGenerator.SobJump(pJump.handle, pJump.byMoveDirection, vDir, vJumpDir)

def PacketHandler_GSCharJumpDirection(pPacket) -> None:
    pJumpDirection = pPacket

    vJumpDir: "RwV3d" = None

    NtlDirectionDecompress(pJumpDirection.vJumpDir, vJumpDir.x, vJumpDir.y, vJumpDir.z)

    CNtlSLEventGenerator.SobJumpDirection(pJumpDirection.handle, vJumpDir, 0)

def PacketHandler_GSCharJumpEnd(pPacket) -> None:
    pJumpEnd = pPacket

    CNtlSLEventGenerator.SobJumpEnd(pJumpEnd.handle)

def PacketHandler_GSCharSitDown(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    # sGU_CHAR_SITDOWN *pSitDown = (sGU_CHAR_SITDOWN*)pPacket;
    # CNtlSLEventGenerator::SobSit(pSitDown->handle, TRUE);

def PacketHandler_GSCharStandUp(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    # sGU_CHAR_STANDUP *pStandUp = (sGU_CHAR_STANDUP*)pPacket;
    # CNtlSLEventGenerator::SobSit(pStandUp->handle, FALSE);

def PacketHandler_GSCharSkillRes(pPacket) -> None:
    Logic_SetSkillReqFlag(False)

    pSkillRes = pPacket

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSkillRes.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(pSobAvatar.GetSerialID(), Logic_GetResultCodeString(pSkillRes.wResultCode, "").c_str())
        CNtlSLEventGenerator.SobSkillCancel(pSobAvatar.GetSerialID(), pSkillRes.wResultCode)

def PacketHandler_GSCharSkillCancel(pPacket) -> None:
    pSkillCancel = pPacket

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSkillCancel.handle == pSobAvatar.GetSerialID():
        pass  # TODO(snake): port the rest of this
        #		CNtlSLEventGenerator::SysMsg(pSobAvatar->GetSerialID(),pSkillCancel->wResultCode);

    CNtlSLEventGenerator.SobSkillCancel(pSkillCancel.handle, pSkillCancel.wResultCode)

def PacketHandler_GSCharSkillAffectingCancel(pPacket) -> None:
    pSkillAffectingCancel = pPacket

    CNtlSLEventGenerator.SobSkillAffectingCancel(pSkillAffectingCancel.hSubject)

def PacketHandler_GSCharSkillCastingDelayed(pPacket) -> None:
    pSkillCastingDelayed = pPacket

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pSkillCastingDelayed.handle) )

    if pActor == None:
        return

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pSkillStuff = pBeData.GetSkillStuff()
    pSkillStuff.fCurrCastingTime = (pSkillCastingDelayed.dwCastingTime - pSkillCastingDelayed.dwCastingTimeRemaining)/1000.
    pSkillStuff.fMaxCastingTime = pSkillCastingDelayed.dwCastingTime/1000.0

def PacketHandler_GSCharSkillTargetListReq(pPacket) -> None:
    pSkillTargetListReq = pPacket

    API_GetSLPacketGenerator().SendCharSkillTargetList(pSkillTargetListReq.byAvatarType)

def PacketHandler_GSCharSkillAction(pPacket) -> None:
    pSkillAction = pPacket

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    NTL_ASSERT(pSobAvatar, "Not exist avatar instance")

    # failure
    if pSkillAction.wResultCode != GAME_SUCCESS:
        if pSobAvatar.GetSerialID() == pSkillAction.handle:
            CNtlSLEventGenerator.SysMsg(pSobAvatar.GetSerialID(), Logic_GetResultCodeString(pSkillAction.wResultCode, "GU_CHAR_ACTION_SKILL").c_str())

        CNtlSLEventGenerator.SobSkillCancel(pSkillAction.handle, pSkillAction.wResultCode)
    else:  # success
        stateId = Logic_GetActorStateId(pSobAvatar)

        # not sure why this faint/die part is required
        if stateId == NTL_FSMSID_HTB_SANDBAG:
            CNtlSLEventGenerator.SobSkillCancel(pSkillAction.handle, pSkillAction.wResultCode)
            return

        vFinalLoc: "RwV3d" = None
        NtlLocationDecompress(pSkillAction.vFinalLoc, vFinalLoc.x, vFinalLoc.y, vFinalLoc.z)

        CNtlSLEventGenerator.SobSkillAction(pSkillAction.handle, pSkillAction.wResultCode, pSkillAction.hAppointedTarget, pSkillAction.skillId, pSkillAction.byRpBonusType, pSkillAction.bySkillResultCount, pSkillAction.aSkillResult, pSkillAction.dwLpEpEventId, vFinalLoc)

        CNtlSLEventGenerator.SobSkillActioned(pSkillAction.hAppointedTarget, pSkillAction.handle)

        # tw: the results again for the user, the arm stretch reads where the server put the pulled target
        CNtlSLEventGenerator.SobSkillResult(pSkillAction.handle, pSkillAction.bySkillResultCount, pSkillAction.aSkillResult)

        pSkillTbl = API_GetTableContainer().GetSkillTable()
        pSkillTblData = sSKILL_TBLDAT(pSkillTbl.FindData(pSkillAction.skillId))

        pSkillText = API_GetTableContainer().GetTextAllTable().GetSkillTbl()
        wstrSkillName = pSkillText.GetText(pSkillTblData.Skill_Name)

        if Logic_GetAvatarHandle() == pSkillAction.handle:
            buf = [ 0, ]
            swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_ACTION_ATTACKER"), wstrSkillName.c_str())

            CNtlSLEventGenerator.SobSkillInfoText(buf, INFOCOLOR_1, CHAT_TYPE_SYSTEM)
        elif Logic_GetAvatarTargetHandle() == pSkillAction.handle:
            pTarget = GetNtlSobManager().GetSobObject(pSkillAction.handle)
            if not pTarget:
                return

            buf = [ 0, ]
            swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_ACTION_DEFENDER"), Logic_GetName(pTarget), wstrSkillName.c_str())

            CNtlSLEventGenerator.SobSkillInfoText(buf, INFOCOLOR_5, CHAT_TYPE_SYSTEM)

def PacketHandler_GSCharSkillNotifyExp(pPacket) -> None:
    pSkillExp = pPacket
    Logic_SetSkillExp(pSkillExp.bySlotIndex, pSkillExp.wSkillExp)

def Packethandler_GSCharSkillLearnedNfy(pPacket) -> None:
    pSkillLearnedNfy = pPacket

    Logic_PlayGUISound(GSD_SYSTEM_SKILL_LEARN)

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobSkillAdd(pSobAvatar.GetSerialID(), pSkillLearnedNfy.skillIndex, pSkillLearnedNfy.skillId)

    GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_LEARN_SKILL", False, None, Logic_GetSkillName( pSkillLearnedNfy.skillId ) )

def PacketHandler_GSCharSkillLearnRes(pPacket) -> None:
    pSkillLearnRes = pPacket

    API_GetSLPacketLockManager().Unlock( GU_SKILL_LEARN_RES )

    if pSkillLearnRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pSkillLearnRes.wResultCode, "GU_SKILL_LEARN_RES"))
        return

def PacketHandler_GSCharSkillLearnByItemRes(pPacket) -> None:
    pSkillLearnRes = pPacket

    API_GetSLPacketLockManager().Unlock(GU_SKILL_LEARN_BY_ITEM_RES)

    if pSkillLearnRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pSkillLearnRes.wResultCode, "GU_SKILL_LEARN_BY_ITEM_RES"))
        return

def PacketHandler_GSCharSkillUpgradeRes(pPacket) -> None:
    pSkillUpgradeRes = pPacket

    API_GetSLPacketLockManager().Unlock( GU_SKILL_UPGRADE_RES )

    if pSkillUpgradeRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pSkillUpgradeRes.wResultCode, "GU_SKILL_UPGRADE_RES"))
        return

    Logic_PlayGUISound(GSD_SYSTEM_SKILL_LEARN)

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobSkillUpgrade(pSobAvatar.GetSerialID(), pSkillUpgradeRes.skillIndex, pSkillUpgradeRes.skillId)

    GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_LEARN_SKILL", False, None, Logic_GetSkillName( pSkillUpgradeRes.skillId ) )

def PacketHandler_GSCharSkillCoolTimeStartNfy(pPacket) -> None:
    pSkillCoolTimeStartNfy = pPacket

    pSkillContainer = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer()
    pSobSkill = pSkillContainer.GetSkillFromTableId( pSkillCoolTimeStartNfy.skillTblidx )
    NTL_ASSERT( pSobSkill, "PacketHandler_GSCharSkillCoolTimeStartNfy : Invalid Skill table id" )
    if pSobSkill:
        pSkillIcon = CNtlSobSkillIcon( pSobSkill.GetIcon() )
        pSkillIcon.SetSkillIconState( CNtlSobSkillIcon.ICON_STATE_COOLING, pSkillCoolTimeStartNfy.byRpBonus)

def PacketHandler_GSCharSkillSetPassiveEffect(pPacket) -> None:
    pPassiveEffect = pPacket

    CNtlSLEventGenerator.SobSkillSetPassiveEffect( pPassiveEffect.skillTblidx, pPassiveEffect.skillIndex, pPassiveEffect.sUpdatedSkillData )

def PacketHandler_GSCharUpdateSP(pPacket) -> None:
    pUpdateSP = pPacket

    Logic_SetSp( pUpdateSP.dwSpPoint )

def PacketHandler_GSSkillInitRes(pPacket) -> None:
    pSkillInitRes = pPacket

    API_GetSLPacketLockManager().Unlock( GU_SKILL_INIT_RES )

    if pSkillInitRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pSkillInitRes.wResultCode, "GU_SKILL_INIT_RES"), True )
        return

def PacketHandler_GSSkillInitNfy(pPacket) -> None:
    pSkillInitRes = pPacket

    CNtlSLEventGenerator.SobSkillInit()

def PacketHandler_GSSkillResetPlusRes(pPacket) -> None:
    pRes = pPacket

    API_GetSLPacketLockManager().Unlock(GU_SKILL_RESET_PLUS_RES)

    if pRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRes.wResultCode, "GU_SKILL_RESET_PLUS_RES"), True)
        return

def PacketHandler_GSResetSkillOneRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_SKILL_ONE_RESET_RES)

    pResult = pPacket

    if pResult.wResultCode == GAME_SUCCESS:
        GetAlarmManager().AlarmMessage("DST_INIT_SKILL_ONE_POINT_SUCCESS")

        Logic_PlayGUISound(GSD_SYSTEM_SKILL_RESETONE)

        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        CNtlSLEventGenerator.SobSkillResetOne(pSobAvatar.GetSerialID(), pResult.preSkillTblidx, pResult.resetSkillTblidx, pResult.skillIndex)
    elif pResult.wResultCode == GAME_SKILL_RESET_BUDOKAI_REGISTERED:
        GetAlarmManager().AlarmMessage("DST_SKILL_RESET_CONFIRM_MESSAGE_PVP_ERR")
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GAME_FAIL"), True)

def PacketHandler_GSCharRenameRes(pPacket) -> None:
    pRes = pPacket

    API_GetSLPacketLockManager().Unlock(GU_CHARACTER_RENAME_RES)

    if pRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pRes.wResultCode, "GU_CHARACTER_RENAME_RES"), True)
        return

def PacketHandler_GUSkillRpBonusSettingRes(pPacket) -> None:
    pResult = pPacket

    API_GetSLPacketLockManager().Unlock( GU_SKILL_RP_BONUS_SETTING_RES )

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SKILL_RP_BONUS_SETTING_RES"), True )
        return

    # 설정이 적용되었다.
    CNtlSLEventGenerator.RpBonusSetupRes( pResult.skillId, pResult.skillIndex, pResult.byRpBonusType, pResult.bIsRpBonusAuto )
    GetAlarmManager().AlarmMessage( "DST_SKILL_ABILITY_ACCEPT" )

def PacketHandler_GSCharHTBLearnRes(pPacket) -> None:
    pHTBLearnRes = pPacket

    if pHTBLearnRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pHTBLearnRes.wResultCode, "GU_HTB_LEARN_RES"), True )
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobHTBSkillAdd( pSobAvatar.GetSerialID(), pHTBLearnRes.bySkillSlot, pHTBLearnRes.skillId )
    GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_LEARN_SKILL", False, None, Logic_GetHTBName( pHTBLearnRes.skillId ) )

def PacketHandler_GSCharHTBStartRes(pPacket) -> None:
    pHTBStart = pPacket

    if pHTBStart.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), Logic_GetResultCodeString(pHTBStart.wResultCode, "").c_str())

def PacketHandler_GSCharSocialAction(pPacket) -> None:
    pSocialAction = pPacket

    CNtlSLEventGenerator.SobSocialAction( pSocialAction.hSubject, pSocialAction.socialActionId )

def PacketHandler_GSBuffRegisted(pPacket) -> None:
    pBuffReg = pPacket

    CNtlSLEventGenerator.SobBuffAdd(pBuffReg.hHandle, pBuffReg.buffInfo.buffIndex, pBuffReg.buffInfo.bySourceType, pBuffReg.buffInfo.sourceTblidx, pBuffReg.buffInfo.dwTimeRemaining, pBuffReg.buffInfo.dwInitialDuration, pBuffReg.buffInfo.aBuffParameter)

    # Fake Buff의 처리
    if pBuffReg.hHandle != Logic_GetAvatarHandle():
        CNtlSLEventGenerator.SobFakeBuffAdd(pBuffReg.hHandle, pBuffReg.buffInfo.buffIndex, pBuffReg.buffInfo.bySourceType, pBuffReg.buffInfo.sourceTblidx, pBuffReg.buffInfo.dwTimeRemaining, pBuffReg.buffInfo.dwInitialDuration, pBuffReg.buffInfo.aBuffParameter)
    elif pBuffReg.bNeedToDisplayMessage:
        if pBuffReg.buffInfo.bySourceType == DBO_OBJECT_SOURCE_SKILL:
            GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_GET_BUFF", False, None, Logic_GetSkillName( pBuffReg.buffInfo.sourceTblidx) )
        elif pBuffReg.buffInfo.bySourceType == DBO_OBJECT_SOURCE_ITEM:
            GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_GET_BUFF", False, None, Logic_GetItemName( pBuffReg.buffInfo.sourceTblidx) )


def PacketHandler_GSBuffDropped(pPacket) -> None:
    pBuffDrop = pPacket

    CNtlSLEventGenerator.SobBuffDrop(pBuffDrop.hHandle, pBuffDrop.buffIndex, pBuffDrop.bySourceType)

    # Fake Buff의 처리
    if pBuffDrop.hHandle != Logic_GetAvatarHandle():
        CNtlSLEventGenerator.SobFakeBuffDrop(pBuffDrop.hHandle, pBuffDrop.buffIndex, pBuffDrop.bySourceType)

def PacketHandler_GSBuffRefreshAll(pPacket) -> None:
    pBuffRefreshAll = pPacket

    CNtlSLEventGenerator.SobBuffRefreshAll( pBuffRefreshAll.hHandle, pBuffRefreshAll.byCount, pBuffRefreshAll.aBuffInfo )

    # Fake Buff의 처리
    if pBuffRefreshAll.hHandle != Logic_GetAvatarHandle():
        CNtlSLEventGenerator.SobFakeBuffRefreshAll(pBuffRefreshAll.hHandle, pBuffRefreshAll.byCount, pBuffRefreshAll.aBuffInfo)

def PacketHandler_GSBuffDropRes(pPacket) -> None:
    pBuffDropRes = pPacket

    if pBuffDropRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pBuffDropRes.wResultCode, "GU_BUFF_DROP_RES"), True )

def PacketHandler_GSBuffActivate(pPacket) -> None:
    pRes = pPacket

    CNtlSLEventGenerator.SobBuffActivate(pRes.handle, pRes.sBuffInfo)

    if pRes.handle != Logic_GetAvatarHandle():
        CNtlSLEventGenerator.SobFakeBuffActivate(pRes.handle, pRes.sBuffInfo)
        return

    # tell the avatar an item buff (auto pot) was switched on/off
    if pRes.sBuffInfo.bySourceType != DBO_OBJECT_SOURCE_ITEM:
        return

    pwcItemName = Logic_GetItemName(pRes.sBuffInfo.sourceTblidx)
    if pwcItemName == None or pwcItemName[0] == L'\0':
        return

    awcBuffer = [None] * 256  # was WCHAR[256]
    swprintf_s(awcBuffer, 256, GetDisplayStringManager().GetString(pRes.sBuffInfo.bActive ? "DST_BUFF_ACTIVATE_BUFF_MSG" : "DST_BUFF_DEACTIVATE_BUFF_MSG"), pwcItemName)

    GetAlarmManager().AlarmMessage(awcBuffer, CAlarmManager.ALARM_ACTION_NOTIFY | CAlarmManager.ALARM_TYPE_CHAT_WARN)

def PacketHandler_GSCharUpdateLp(pPacket) -> None:
    pUpdateLp = pPacket

    pParty = CNtlParty(GetNtlSLGlobal().GetSobAvatar().GetParty())
    if pParty.IsMember(pUpdateLp.handle):
        # 나의 파티원이라면 업데이트
        CNtlSLEventGenerator.PartyUpdate(PMT_LP, pUpdateLp.handle, pUpdateLp.curLp, pUpdateLp.maxLp)

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pUpdateLp.handle) )
    if pActor == None:
        return

    # LP Sync
    pAnimSyncManager = GetNtlSobManager().GetAnimSyncManager()

    if pAnimSyncManager.IsExistTarget(pActor.GetSerialID()):
        pAnimSyncManager.SetFinialServerSyncUnit(pActor.GetSerialID(), pUpdateLp.dwLpEpEventId, pUpdateLp.curLp, pUpdateLp.maxLp)
    else:
        Logic_SetLp(pActor, pUpdateLp.curLp, pUpdateLp.maxLp)

    #	Logic_SetLp(pActor, pUpdateLp->wCurLP, pUpdateLp->wMaxLP);

def PacketHandler_GSCharUpdateEp(pPacket) -> None:
    pUpdateEp = pPacket

    pParty = CNtlParty(GetNtlSLGlobal().GetSobAvatar().GetParty())
    if pParty.IsMember(pUpdateEp.handle):
        # 나의 파티원이라면 업데이트
        CNtlSLEventGenerator.PartyUpdate(PMT_EP, pUpdateEp.handle, pUpdateEp.wCurEP, pUpdateEp.wMaxEP)

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pUpdateEp.handle) )

    if pActor == None:
        # avooo : 멀리 떨어져 있는 파티의 EP 업데이트도 오기에 주석처리 했습니다.
        #NTL_ASSERTFAIL( "PacketHandler_GSCharUpdateRp => invalid handle (" << pUpdateEp->handle << ")" );
        return
    Logic_SetEp(pActor, pUpdateEp.wCurEP, pUpdateEp.wMaxEP)

def PacketHandler_GSCharUpdateLpEp(pPacket) -> None:
    pUpdateLpEp = pPacket

    pParty = CNtlParty(GetNtlSLGlobal().GetSobAvatar().GetParty())
    if pParty.IsMember(pUpdateLpEp.handle):
        # 나의 파티원이라면 업데이트
        CNtlSLEventGenerator.PartyUpdate(PMT_LP, pUpdateLpEp.handle, pUpdateLpEp.curLp, pUpdateLpEp.maxLp)
        CNtlSLEventGenerator.PartyUpdate(PMT_EP, pUpdateLpEp.handle, pUpdateLpEp.wCurEP, pUpdateLpEp.wMaxEP)

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pUpdateLpEp.handle) )
    if pActor == None:
        return

    # LP Sync
    pAnimSyncManager = GetNtlSobManager().GetAnimSyncManager()

    if pAnimSyncManager.IsExistTarget(pActor.GetSerialID()):
        pAnimSyncManager.SetFinialServerSyncUnit(pActor.GetSerialID(), pUpdateLpEp.dwLpEpEventId, pUpdateLpEp.curLp, pUpdateLpEp.maxLp)
    else:
        Logic_SetLp(pActor, pUpdateLpEp.curLp, pUpdateLpEp.maxLp)

    #	Logic_SetLp(pActor, pUpdateLpEp->wCurLP, pUpdateLpEp->wMaxLP); //why is this out?? by daneos question
    Logic_SetEp(pActor, pUpdateLpEp.wCurEP, pUpdateLpEp.wMaxEP)

def PacketHandler_GSCharRefreshLpEp(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    #sGU_CHAR_REFRESH_LP_EP *pRefreshLpEp = (sGU_CHAR_REFRESH_LP_EP*)pPacket;

    #CNtlParty* pParty = reinterpret_cast<CNtlParty*>(GetNtlSLGlobal()->GetSobAvatar()->GetParty());
    #if( pParty->IsMember(pRefreshLpEp->hSubject) )
    #{
    #	// 나의 파티원이라면 업데이트
    #	CNtlSLEventGenerator::PartyUpdate(PMT_LP, pRefreshLpEp->hSubject, pRefreshLpEp->wCurLp, pRefreshLpEp->wMaxLp);
    #	CNtlSLEventGenerator::PartyUpdate(PMT_EP, pRefreshLpEp->hSubject, pRefreshLpEp->wCurEp, pRefreshLpEp->wMaxEp);
    #}

    #CNtlSobActor *pActor = reinterpret_cast<CNtlSobActor*>( GetNtlSobManager()->GetSobObject(pRefreshLpEp->hSubject) );
    #if(pActor == NULL)
    #	return;
    #
    #CNtlSobStatusAnimSyncManager *pAnimSyncManager = GetNtlSobManager()->GetAnimSyncManager();

    #if(pAnimSyncManager->IsExistTarget(pActor->GetSerialID()))
    #{
    #	pAnimSyncManager->SetFinialServerSyncUnit(pActor->GetSerialID(), INVALID_SYNCEVENT_ID, pRefreshLpEp->wCurLp, pRefreshLpEp->wMaxLp);
    #}
    #else
    #{
    #	Logic_SetLp(pActor, pRefreshLpEp->wCurLp, pRefreshLpEp->wMaxLp);
    #}

    #Logic_SetEp(pActor, pRefreshLpEp->wCurEp, pRefreshLpEp->wMaxEp);

def PacketHandler_GSCharUpdateRp(pPacket) -> None:
    pUpdateRp = pPacket

    CDboEventGenerator.UpdateRP( Logic_GetAvatarHandle(), pUpdateRp.wCurRP, pUpdateRp.wMaxRP )
    Logic_SetRp(Logic_GetAvatarActor(), pUpdateRp.wCurRP, pUpdateRp.wMaxRP)


def PacketHandler_GSCharUpdateRpBall(pPacket) -> None:
    pData = pPacket

    CDboEventGenerator.UpdateRPStock(Logic_GetAvatarHandle(), pData.byCurRPBall, GetNtlSLGlobal().GetAvatarInfo().byMaxRpStock, pData.bDropByTime)
    Logic_SetRpStock(Logic_GetAvatarActor(), pData.byCurRPBall)

def PacketHandler_GSCharUpdateRpBallMax(pPacket) -> None:
    pData = pPacket

    uiRpStock = GetNtlSLGlobal().GetAvatarInfo().sCharPf.byCurRPBall
    CDboEventGenerator.UpdateRPStock(Logic_GetAvatarHandle(), uiRpStock, pData.byMaxRPBall)

    Logic_SetRpStockMax(Logic_GetAvatarActor(), pData.byMaxRPBall)

def PacketHandler_GSCharUpdateExp(pPacket) -> None:
    pUpdateExp = pPacket
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pUpdateExp.handle) )
    if pActor == None:
        NTL_ASSERTFAIL( "PacketHandler_GSCharUpdateExp => invalid handle (" << pUpdateExp.handle << ")" )
        return

    Logic_SetExp(pActor, pUpdateExp.dwCurExp)
    CDboEventGenerator.UpdateExp( pUpdateExp.dwIncreasedExp, pUpdateExp.dwAcquisitionExp, pUpdateExp.dwBonusExp )

def PacketHandler_GSCharUpdateLevel(pPacket) -> None:
    pUpdateLevel = pPacket
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pUpdateLevel.handle) )

    if pActor == None:
        NTL_ASSERTFAIL( "PacketHandler_GSCharUpdateLevel => invalid handle (" << pUpdateLevel.handle << ")" )
        return

    if pUpdateLevel.byPrevLevel != pUpdateLevel.byCurLevel:
        # Notify
        if pActor.GetSerialID() == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_LEVEL_UP", False, None, pUpdateLevel.byPrevLevel, pUpdateLevel.byCurLevel )

            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC
            tSoundParam.pcFileName = GSD_JINGLE_LEVEL_UP
            GetSoundManager().Play(tSoundParam)

        pSobProxy = pActor.GetSobProxy()
        vOffset: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vOffset, 0.0, 0.0, 0.0)
        pSobProxy.CreatePLChildEffect(NTL_VID_LEVEL_UP, vOffset)

        # the mascot cheers for its owner
        if pActor.GetClassID() == SLCLASS_PLAYER or pActor.GetClassID() == SLCLASS_AVATAR:
            CNtlSobPlayer(pActor).PlayMascotAction(SOC_HAPPY)

        # discord
        # #ifdef USE_DISCORD
        if Logic_GetAvatarHandle() == pUpdateLevel.handle:
            GetDiscordManager().UpdateLevel(pUpdateLevel.byCurLevel)
        # #endif

    Logic_SetLevel(pActor, pUpdateLevel.byCurLevel)
    Logic_SetMaxExp(pActor, pUpdateLevel.dwMaxExpInThisLevel)

def PacketHandler_GSCharUpdateSpeed(pPacket) -> None:
    pUpdateSpeed = pPacket
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pUpdateSpeed.handle) )
    if pActor == None:
        return

    Logic_SetSpeed(pActor, pUpdateSpeed.fLastWalkingSpeed, pUpdateSpeed.fLastRunningSpeed)

def PacketHandler_GSCharUpdateAnimSpeed(pPacket) -> None:
    pUpdateAnimSpeed = pPacket
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pUpdateAnimSpeed.handle) )
    if pActor == None:
        return

    if pUpdateAnimSpeed.wAttackSpeedRate > 0:
        Logic_SetAttackAnimSpeed(pActor, (RwReal)1000/pUpdateAnimSpeed.wAttackSpeedRate)

def PacketHandler_GSCharUpdateItemEquip(pPacket) -> None:
    pUpdateItemEquip = pPacket

    pSobPlayer = CNtlSobPlayer( GetNtlSobManager().GetSobObject(pUpdateItemEquip.handle) )
    pInventory = pSobPlayer.GetEquipInventory()

    pInventory.SetEquipTableId(pUpdateItemEquip.byPos, pUpdateItemEquip.sItemBrief.tblidx)

    CNtlSLEventGenerator.SobEquipModelChange(pUpdateItemEquip.handle, pUpdateItemEquip.byPos, pUpdateItemEquip.sItemBrief.tblidx, pUpdateItemEquip.sItemBrief.byGrade, pUpdateItemEquip.sItemBrief.byBattleAttribute)

def PacketHandler_GSCharUpdateTargetInfo(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    # by daneos
    # sGU_UPDATE_TARGET_INFO *pUpdateTargteInfo = (sGU_UPDATE_TARGET_INFO*)pPacket;
    # CNtlSobActor *pActor = reinterpret_cast<CNtlSobActor*>( GetNtlSobManager()->GetSobObject(pUpdateTargteInfo->handle) );
    # if(pActor == NULL)
    # {
    # NTL_ASSERTFAIL( "PacketHandler_GSCharUpdateTargetInfo => invalid handle (" << pUpdateTargteInfo->handle << ")" );
    # return;
    # }

    #/*

    #CNtlSobStatusAnimSyncManager *pAnimSyncManager = GetNtlSobManager()->GetAnimSyncManager();

    #if(pAnimSyncManager->IsExistTarget(pActor->GetSerialID()))
    #{
    #	pAnimSyncManager->SetFinialServerSyncUnit(pActor->GetSerialID(), INVALID_SYNCEVENT_ID, pRefreshLpEp->wCurLp, pRefreshLpEp->wMaxLp);
    #}
    #else
    #{
    #	Logic_SetLp(pActor, pUpdateTargteInfo->wCurLP, pUpdateTargteInfo->wMaxLP);
    #}
    #*/

    #Logic_SetLp(pActor, pUpdateTargteInfo->wCurLP, pUpdateTargteInfo->wMaxLP);

def PacketHandler_GSCharUpdateState(pPacket) -> None:
    pUpdateState = pPacket

    pActor = CNtlSobActor(GetNtlSobManager().GetSobObject(pUpdateState.handle))
    if pActor:
        v3DirTemp: "RwV3d" = None
        v3DirTemp.x = pUpdateState.sCharState.sCharStateBase.vCurDir.x
        v3DirTemp.y = pUpdateState.sCharState.sCharStateBase.vCurDir.y
        v3DirTemp.z = pUpdateState.sCharState.sCharStateBase.vCurDir.z
        DBO_ASSERT(-INVALID_FLOAT < v3DirTemp.x, "min dirX : " << v3DirTemp.x << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)
        DBO_ASSERT(-INVALID_FLOAT < v3DirTemp.y, "min dirX : " << v3DirTemp.y << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)
        DBO_ASSERT(-INVALID_FLOAT < v3DirTemp.z, "min dirX : " << v3DirTemp.z << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)

        DBO_ASSERT(INVALID_FLOAT > v3DirTemp.x, "max dirX : " << v3DirTemp.x << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)
        DBO_ASSERT(INVALID_FLOAT > v3DirTemp.y, "max dirX : " << v3DirTemp.y << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)
        DBO_ASSERT(INVALID_FLOAT > v3DirTemp.z, "max dirX : " << v3DirTemp.z << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)


        v3PosTemp: "RwV3d" = None
        v3PosTemp.x = pUpdateState.sCharState.sCharStateBase.vCurLoc.x
        v3PosTemp.y = pUpdateState.sCharState.sCharStateBase.vCurLoc.y
        v3PosTemp.z = pUpdateState.sCharState.sCharStateBase.vCurLoc.z
        DBO_ASSERT(-INVALID_FLOAT < v3PosTemp.x, "min posX : " << v3PosTemp.x << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)
        DBO_ASSERT(-INVALID_FLOAT < v3PosTemp.y, "min posX : " << v3PosTemp.y << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)
        DBO_ASSERT(-INVALID_FLOAT < v3PosTemp.z, "min posX : " << v3PosTemp.z << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)

        DBO_ASSERT(INVALID_FLOAT > v3PosTemp.x, "max posX : " << v3PosTemp.x << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)
        DBO_ASSERT(INVALID_FLOAT > v3PosTemp.y, "max posX : " << v3PosTemp.y << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)
        DBO_ASSERT(INVALID_FLOAT > v3PosTemp.z, "max posX : " << v3PosTemp.z << "State : " << pUpdateState.sCharState.sCharStateBase.byStateID)

        if GetSceneManager().GetAvailablePos(v3PosTemp) == False:
            DBO_FAIL("unavailable avatar position. x : " << v3PosTemp.x << " y : " << v3PosTemp.y << " z : " << v3PosTemp.z)

            return

        if pUpdateState.sCharState.sCharStateBase.byStateID == CHARSTATE_FAINTING:
            uiClassId = pActor.GetClassID()
            if not (uiClassId == SLCLASS_PLAYER or uiClassId == SLCLASS_AVATAR):
                if Logic_GetAvatarTargetHandle() == pUpdateState.handle:
                    Logic_SobTarget(INVALID_SERIAL_ID, INVALID_BYTE)

        classid = pActor.GetClassID()
        #	if (classid == SLCLASS_PLAYER || classid == SLCLASS_AVATAR)
        #		DBO_WARNING_MESSAGE("Class: " << classid << " receive state update to: " << (int)pUpdateState->sCharState.sCharStateBase.byStateID);

        CNtlSLEventGenerator.SobServerUpdateState(pUpdateState.handle, pUpdateState.sCharState)

def PacketHandler_GSCharUpdateCondition(pPacket) -> None:
    pUpdateCondition = pPacket

    CNtlSLEventGenerator.SobServerUpdateCondition(pUpdateCondition.handle, pUpdateCondition.qwConditionFlag)

def PacketHandler_GSCharUpdateAspect(pPacket) -> None:
    pUpdateAspect = pPacket

    CNtlSLEventGenerator.SobServerUpdateAspect(pUpdateAspect.handle, pUpdateAspect.aspectState)

def PacketHandler_GSCharUpdateZenny(pPacket) -> None:
    pUpdateState = pPacket

    if pUpdateState.bIsNew:
        uiZenny = pUpdateState.dwZenny - Logic_GetZenny()
        CDboEventGenerator.ZennyLootingEffect( uiZenny )

        if pUpdateState.byChangeType != ZENNY_CHANGE_TYPE_PICK and pUpdateState.byChangeType != ZENNY_CHANGE_TYPE_PARTY_PICK:
            GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_GET_ZENNY", False, None, Logic_FormatZeni(uiZenny) )

    match pUpdateState.byChangeType:
        case ZENNY_CHANGE_TYPE_MAIL_SEND:
            GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.MAIL_BOX, 0 )
        break
        case ZENNY_CHANGE_TYPE_PARTY_ITEM_INVEST:
            GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.PARTY_INVEN, 0 )
        break
        case ZENNY_CHANGE_TYPE_TRADE:
            GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.USER_TRADE, 0 )
        break
        case ZENNY_CHANGE_TYPE_PARTY_VICTIM_ADD:
            GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.PARTY_CHARM, 0 )
        break

    Logic_SetZenny(pUpdateState.dwZenny)

def PacketHandler_GSCharUpdateMudosaPoint(pPacket) -> None:
    pUpdateState = pPacket

    Logic_SetMudosaPoint( pUpdateState.dwMudosaPoint )

def PacketHandler_GSAvatarAttrUpdate(pPacket) -> None:
    if GetNtlSobManager() == None:
        return

    pAttrUpdate = pPacket

    pSobObj = GetNtlSobManager().GetSobObject(pAttrUpdate.hHandle)
    if pSobObj:
        Logic_SetStatus(pSobObj, pAttrUpdate.byAttributeTotalCount, pAttrUpdate.abyFlexibleField, pAttrUpdate.byBattle_Attribute_Ofence, pAttrUpdate.byBattle_Attribute_Defence)

def PacketHandler_GUCharUpdateHonor(pPacket) -> None:
    pUpdateHonor = pPacket

    pActor = GetNtlSLGlobal().GetSobAvatar()

    Logic_SetReputation(pActor, pUpdateHonor.dwReputation)


def PacketHandler_GSItemIdentificationRes(pPacket) -> None:
    # 미확인 아이템 감정 결과
    pResult = pPacket

    API_GetSLPacketLockManager().Unlock( GU_ITEM_IDENTIFY_RES )

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ITEM_IDENTIFY_RES"), True )
        return

    # 아이템 Update와 함께 Effect
    pItemData = &pResult.sItemData
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobItemUpdate(pSobAvatar.GetSerialID(), pResult.hItemHandle, pItemData.itemNo, pItemData.sOptionSet, pItemData.byPlace, pItemData.byPosition, pItemData.byStackcount, pItemData.byRank, pItemData.byGrade, pItemData.byCurrentDurability, pItemData.byCurrentDurability, pItemData.bNeedToIdentify, pItemData.byBattleAttribute, pItemData.byRestrictState, pItemData.awchMaker, pItemData.byDurationType, pItemData.nUseStartTime, pItemData.nUseEndTime)
    CDboEventGenerator.ItemIdentifyEffect( True, pResult.hItemHandle )

    # 아이템 감정 퀘스트
    CNtlSLEventGenerator.TSItemIdentity()

def PacketHandler_GSScouterEquipCheckRes(pPacket) -> None:
    # PC 장비 보기
    pResult = pPacket

    if pResult and pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SCOUTER_EQUIP_CHECK_RES"), True )
        return

    CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_PC_INFO_VIEW, pResult.hTarget, pResult.byItemCount, pResult.aItemProfile)


def PacketHandler_GSConvertClass(pPacket) -> None:
    pConvertClass = pPacket

    if pConvertClass.hTarget == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
        pSobAvatarAttr = CNtlSobAvatarAttr( GetNtlSLGlobal().GetSobAvatar().GetSobAttr() )
        GetAlarmManager().FormattedAlarmMessage( "DST_NOTIFY_CHANGE_CLASS", False, None, Logic_GetClassName( pSobAvatarAttr.GetClass() ), Logic_GetClassName( pConvertClass.byClass ) )

    CNtlSLEventGenerator.SobConvertClass(pConvertClass.hTarget, pConvertClass.byClass)

def PacketHandler_GSCharBindRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CHAR_BIND_RES"), True )
        return

    GetAlarmManager().AlarmMessage( "DST_BIND_SUCCESS" )

    CNtlSLEventGenerator.BindEvent(pResult.byBindType, pResult.bindWorldId, pResult.bindObjectTblidx)

    CNtlSLEventGenerator.TSBindStone()

def PacketHandler_GSCharStateWrong(pPacket) -> None:

    # #ifdef NDEBUG

    if g_bDispServerMsg:
        pStateWrong = pPacket

        chBuffer = [None] * 1024  # was RwChar[1024]
        sprintf_s(chBuffer, 1024, "opcode(%s - 현 상태에서 처리할 수 없는 event), handle(%d) => send opcode(%s), server current state(%s)", NtlGetPacketName(pStateWrong.wOpCode), pStateWrong.handle, NtlGetPacketName(pStateWrong.wPrevOPCode), NtlGetCharStateString(pStateWrong.byStateID) )

        wMsg = [None] * 1024  # was WCHAR[1024]
        memset(wMsg, 0, len(WCHAR) * (1024))
        .MultiByteToWideChar(GetACP(), 0, chBuffer, -1, wMsg, 1024)
        nLen = wcslen(wMsg)
        CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, L"", nLen, wMsg )

    # #else

    pStateWrong = pPacket

    chBuffer = [None] * 1024  # was RwChar[1024]
    sprintf_s(chBuffer, 1024, "opcode(%s - 현 상태에서 처리할 수 없는 event), handle(%d) => send opcode(%s), server current state(%s)", NtlGetPacketName(pStateWrong.wOpCode), pStateWrong.handle, NtlGetPacketName(pStateWrong.wPrevOPCode), NtlGetCharStateString(pStateWrong.byStateID) )

    wMsg = [None] * 1024  # was WCHAR[1024]
    memset(wMsg, 0, len(WCHAR) * (1024))
    .MultiByteToWideChar(GetACP(), 0, chBuffer, -1, wMsg, 1024)
    nLen = wcslen(wMsg)
    CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, L"", nLen, wMsg )

    # #endif

def PacketHandler_GSEffectAffected(pPacket) -> None:
    pEffAffected = pPacket

    pSobObj = GetNtlSobManager().GetSobObject(pEffAffected.handle)
    if pSobObj == None:
        return

    pSystemEffTbl = API_GetTableContainer().GetSystemEffectTable()
    pSystemEffTblData = sSYSTEM_EFFECT_TBLDAT( pSystemEffTbl.FindData(pEffAffected.effectTblidx) )
    NTL_ASSERT( pSystemEffTblData, "PacketHandler_GSEffectAffected => find not system effect table id ( " << pEffAffected.effectTblidx << ")" )

    bHealing = False
    byEffectType = pSystemEffTblData.byActive_Effect_Type
    if byEffectType == SKILL_ACTIVE_TYPE_DH or byEffectType == SKILL_ACTIVE_TYPE_HOT:
        bHealing = True

    pSobProxy = pSobObj.GetSobProxy()
    NTL_ASSERT(pSobProxy, "PacketHandler_GSEffectAffected => sob proxy instance is null" << "sob class id( " << pSobObj.GetClassID() << " )" )
    vPos = pSobObj.GetPosition()
    pSobProxy.CreatePLDamageBox(vPos, pEffAffected.fActualArgument1, bHealing)


    if not bHealing:
        pSkillTbl = API_GetTableContainer().GetSkillTable()
        pSkillTblData = sSKILL_TBLDAT(pSkillTbl.FindData(pEffAffected.sourceTblidx))
        NTL_ASSERT(pSkillTblData, "PacketHandler_GSEffectAffected => find not skill table id ( " << pEffAffected.effectTblidx << ")")

        pSkillText = API_GetTableContainer().GetTextAllTable().GetSkillTbl()
        wstrSkillName = pSkillText.GetText(pSkillTblData.Skill_Name)

        # sub_6209D0(*(_DWORD *)(v37 + 8));
        # sub_404DA0((int)&v177, v36, v48);
        # v190 = 0;
        # v49 = (_DWORD *)sub_46C1B0();
        # v50 = sub_470EC0(v49, *(_DWORD *)(a1 + 6));
        # if (!v50)
        # {
        # v190 = -1;
        # sub_404E10(&v177);
        # return;
        # }

        if pSkillTblData.byBuff_Group != 7:  # TO DO : not sure if buff_group..  *(_BYTE *)(v37 + 103)
            if Logic_GetAvatarHandle() == pEffAffected.handle:
                pass  # TODO(snake): port the rest of this

            elif Logic_GetAvatarTargetHandle() == pEffAffected.handle:
                pass  # TODO(snake): port the rest of this


        if pSystemEffTblData.effectCode == ACTIVE_LP_STEAL_OVER_TIME:
            buf = [ 0, ]

            if Logic_GetAvatarHandle() == pEffAffected.handle:
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_LP_ABSORBED_ATTACKER"), Logic_GetAvatarName(), wstrSkillName.c_str(), pEffAffected.fActualArgument1)
                Logic_SkillInfoText(buf, INFOCOLOR_5, CHAT_TYPE_COMBAT)
            elif Logic_GetAvatarTargetHandle() == pEffAffected.handle:
                pTarget = GetNtlSobManager().GetSobObject(pEffAffected.handle)
                if pTarget:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_LP_ABSORBED_DEFENDER"), Logic_GetName(pTarget), wstrSkillName.c_str(), pEffAffected.fActualArgument1)
                    Logic_SkillInfoText(buf, INFOCOLOR_3, CHAT_TYPE_COMBAT)
        elif pSystemEffTblData.effectCode == ACTIVE_EP_STEAL_OVER_TIME:
            buf = [ 0, ]

            if Logic_GetAvatarHandle() == pEffAffected.handle:
                swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_EP_ABSORBED_ATTACKER"), Logic_GetAvatarName(), wstrSkillName.c_str(), pEffAffected.fActualArgument1)
                Logic_SkillInfoText(buf, INFOCOLOR_5, CHAT_TYPE_COMBAT)
            elif Logic_GetAvatarTargetHandle() == pEffAffected.handle:
                pTarget = GetNtlSobManager().GetSobObject(pEffAffected.handle)
                if pTarget:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_EP_ABSORBED_DEFENDER"), Logic_GetName(pTarget), wstrSkillName.c_str(), pEffAffected.fActualArgument1)
                    Logic_SkillInfoText(buf, INFOCOLOR_3, CHAT_TYPE_COMBAT)
    else:
        if pEffAffected.bySourceType == DBO_OBJECT_SOURCE_SKILL:
            buf = [ 0, ]

            pSkillTbl = API_GetTableContainer().GetSkillTable()
            pSkillTblData = sSKILL_TBLDAT(pSkillTbl.FindData(pEffAffected.sourceTblidx))
            NTL_ASSERT(pSkillTblData, "PacketHandler_GSEffectAffected => find not skill table id ( " << pEffAffected.effectTblidx << ")")

            pSkillText = API_GetTableContainer().GetTextAllTable().GetSkillTbl()
            wstrSkillName = pSkillText.GetText(pSkillTblData.Skill_Name)

            if pSystemEffTblData.effectCode == ACTIVE_HEAL_OVER_TIME:
                if Logic_GetAvatarHandle() == pEffAffected.handle:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_LP"), Logic_GetAvatarName(), wstrSkillName.c_str(), pEffAffected.fActualArgument1)
                    Logic_SkillInfoText(buf, INFOCOLOR_3, CHAT_TYPE_SYSTEM)
                elif Logic_GetAvatarTargetHandle() == pEffAffected.handle:
                    pTarget = GetNtlSobManager().GetSobObject(pEffAffected.handle)
                    if pTarget:
                        swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_LP"), Logic_GetName(pTarget), wstrSkillName.c_str(), pEffAffected.fActualArgument1)
                        Logic_SkillInfoText(buf, INFOCOLOR_5, CHAT_TYPE_SYSTEM)
            elif pSystemEffTblData.effectCode == ACTIVE_EP_OVER_TIME:
                if Logic_GetAvatarHandle() == pEffAffected.handle:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_EP"), Logic_GetAvatarName(), wstrSkillName.c_str(), pEffAffected.fActualArgument1)
                    Logic_SkillInfoText(buf, INFOCOLOR_3, CHAT_TYPE_SYSTEM)
                elif Logic_GetAvatarTargetHandle() == pEffAffected.handle:
                    pTarget = GetNtlSobManager().GetSobObject(pEffAffected.handle)
                    if pTarget:
                        swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_SKILL_EP"), Logic_GetName(pTarget), wstrSkillName.c_str(), pEffAffected.fActualArgument1)
                        Logic_SkillInfoText(buf, INFOCOLOR_5, CHAT_TYPE_SYSTEM)


        elif pEffAffected.bySourceType == DBO_OBJECT_SOURCE_ITEM:
            buf = [ 0, ]

            pItemTbl = API_GetTableContainer().GetItemTable()
            pItemTblData = sITEM_TBLDAT(pItemTbl.FindData(pEffAffected.sourceTblidx))
            NTL_ASSERT(pItemTblData, "PacketHandler_GSEffectAffected => find not item table id ( " << pEffAffected.effectTblidx << ")")

            # if (!*(_DWORD *)(pItemTblData + 268))
            # goto LABEL_138;

            pItemText = API_GetTableContainer().GetTextAllTable().GetItemTbl()
            wstrItemName = pItemText.GetText(pItemTblData.Name)

            if pSystemEffTblData.effectCode == ACTIVE_HEAL_OVER_TIME:
                if Logic_GetAvatarHandle() == pEffAffected.handle:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ITME_LP"), wstrItemName.c_str(), pEffAffected.fActualArgument1)
                    Logic_SkillInfoText(buf, INFOCOLOR_3, CHAT_TYPE_SYSTEM)
                elif Logic_GetAvatarTargetHandle() == pEffAffected.handle:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ITME_LP"), wstrItemName.c_str(), pEffAffected.fActualArgument1)
                    Logic_SkillInfoText(buf, INFOCOLOR_5, CHAT_TYPE_SYSTEM)
            elif pSystemEffTblData.effectCode == ACTIVE_EP_OVER_TIME:
                if Logic_GetAvatarHandle() == pEffAffected.handle:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ITME_EP"), wstrItemName.c_str(), pEffAffected.fActualArgument1)
                    Logic_SkillInfoText(buf, INFOCOLOR_3, CHAT_TYPE_SYSTEM)
                elif Logic_GetAvatarTargetHandle() == pEffAffected.handle:
                    swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ITME_EP"), wstrItemName.c_str(), pEffAffected.fActualArgument1)
                    Logic_SkillInfoText(buf, INFOCOLOR_5, CHAT_TYPE_SYSTEM)


    pSystemEffectText = API_GetTableContainer().GetTextAllTable().GetSystemEffectTbl()
    if pSystemEffTblData.Keep_Effect_Name != INVALID_TBLIDX:
        wstrKeepEffectName = pSystemEffectText.GetText( pSystemEffTblData.Keep_Effect_Name )

        if wstrKeepEffectName.size() > 0:
            vPos.y += pSobProxy.GetPLEntityHeight() * pSystemEffTblData.byTarget_Effect_Position * 0.01

            chBuffer = [0,]
            .WideCharToMultiByte(GetACP(), 0, wstrKeepEffectName.c_str(), -1, chBuffer, 1024, None, None)

            pSobProxy.CreatePLChildEffect(chBuffer, vPos)

    # 원기 흡수를 위한 처리
    if pSystemEffTblData.effectCode == ACTIVE_LP_STEAL_OVER_TIME or pSystemEffTblData.effectCode == ACTIVE_EP_STEAL_OVER_TIME:
        pSobCaster = GetNtlSobManager().GetSobObject(pEffAffected.hCaster)
        if pSobCaster:
            pSobCasterActor = CNtlSobActor(pSobCaster)
            if pSobCasterActor:
                stateId = Logic_GetActorStateId(pSobCasterActor)

                # not sure why this faint/die part is required
                if stateId == NTL_FSMSID_FAINTING or stateId == NTL_FSMSID_DIE:
                    if pEffAffected.fActualArgument2 > 0.0:
                        pSobCasterActor.GetSobProxy().CreatePLDamageBox(pSobCasterActor.GetPosition(), pEffAffected.fActualArgument2, True)
                else:
                    pSobCaster.GetSobProxy().CreatePLDamageBox(pSobCaster.GetPosition(), pEffAffected.fActualArgument2, True)

def PacketHandler_GSAutoRecoverNfy(pPacket) -> None:
    pRes = pPacket

    pSobObj = GetNtlSobManager().GetSobObject(pRes.hHandle)
    if pSobObj == None:
        return

    pItemTable = API_GetTableContainer().GetItemTable()
    pItemTbl = sITEM_TBLDAT(pItemTable.FindData(pRes.tblidx))
    NTL_ASSERT(pItemTbl, "PacketHandler_GSAutoRecoverNfy => item table is null (" << pRes.tblidx << ")")

    pUseItemTable = sUSE_ITEM_TBLDAT(API_GetTableContainer().GetUseItemTable().FindData(pItemTbl.Use_Item_Tblidx))

    pSystemEffTbl = API_GetTableContainer().GetSystemEffectTable()
    pSystemEffTblData = sSYSTEM_EFFECT_TBLDAT(pSystemEffTbl.FindData(pUseItemTable.aSystem_Effect[0]))
    NTL_ASSERT(pSystemEffTblData, "PacketHandler_GSEffectAffected => find not system effect table id ( " << pUseItemTable.aSystem_Effect[0] << ")")


    pItemText = API_GetTableContainer().GetTextAllTable().GetItemTbl()
    wstrItemName = pItemText.GetText(pItemTbl.Name)

    pSobProxy = pSobObj.GetSobProxy()
    NTL_ASSERT(pSobProxy, "PacketHandler_GSAutoRecoverNfy => sob proxy instance is null" << "sob class id( " << pSobObj.GetClassID() << " )")

    vPos = pSobObj.GetPosition()

    buf = [ 0, ]

    if pSystemEffTblData.effectCode == ACTIVE_LP_AUTO_RECOVER:
        pSobProxy.CreatePLDamageBox(vPos, pRes.recoverValue, True)

        if Logic_GetAvatarHandle() == pRes.hHandle:
            swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ITME_LP"), wstrItemName.c_str(), pRes.recoverValue)
            Logic_SkillInfoText(buf, INFOCOLOR_3, CHAT_TYPE_SYSTEM)
        elif Logic_GetAvatarTargetHandle() == pRes.hHandle:
            swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ITME_LP"), wstrItemName.c_str(), pRes.recoverValue)
            Logic_SkillInfoText(buf, INFOCOLOR_5, CHAT_TYPE_SYSTEM)
    elif pSystemEffTblData.effectCode == ACTIVE_EP_AUTO_RECOVER:
        pSobProxy.CreatePLDamageBox(vPos, pRes.recoverValue, True)

        if Logic_GetAvatarHandle() == pRes.hHandle:
            swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ITME_EP"), wstrItemName.c_str(), pRes.recoverValue)
            Logic_SkillInfoText(buf, INFOCOLOR_3, CHAT_TYPE_SYSTEM)
        elif Logic_GetAvatarTargetHandle() == pRes.hHandle:
            swprintf_s(buf, GetDisplayStringManager().GetString("DST_SYSTEMMSG_ITME_EP"), wstrItemName.c_str(), pRes.recoverValue)
            Logic_SkillInfoText(buf, INFOCOLOR_5, CHAT_TYPE_SYSTEM)

    pSystemEffectText = API_GetTableContainer().GetTextAllTable().GetSystemEffectTbl()
    if pSystemEffTblData.Keep_Effect_Name != INVALID_TBLIDX:
        wstrKeepEffectName = pSystemEffectText.GetText(pSystemEffTblData.Keep_Effect_Name)

        if wstrKeepEffectName.size() > 0:
            vPos.y += pSobProxy.GetPLEntityHeight() * pSystemEffTblData.byTarget_Effect_Position * 0.01

            chBuffer = [ 0, ]
            .WideCharToMultiByte(GetACP(), 0, wstrKeepEffectName.c_str(), -1, chBuffer, 1024, None, None)

            pSobProxy.CreatePLChildEffect(chBuffer, vPos)

    # only do stuff if avatar (start cool-down etc)
    if Logic_GetAvatarHandle() == pRes.hHandle:
        CNtlSLEventGenerator.SobBuffAutoRecover(pRes.hHandle, pRes.buffIndex, pRes.dwRemainTime, pRes.dwRemainValue)

def PacketHandler_DisplayNotice(pPacket) -> None:
    pDisplayText = pPacket

    pBuffer = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
    memset(pBuffer, 0, len(pBuffer))
    memcpy(pBuffer, pDisplayText.awchMessage, len(WCHAR)*pDisplayText.wMessageLengthInUnicode)

    if pDisplayText.byDisplayType == SERVER_TEXT_SYSTEM:
        wstrMessage = pBuffer
        # gui::RemoveLineFeed( wstrMessage );
        CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, L"", wstrMessage.size(), wstrMessage.c_str() )
    elif pDisplayText.byDisplayType == SERVER_TEXT_NOTICE:
        CDboEventGenerator.NotifyMessage( SDboEventNotify.PUBLIC, pBuffer )
    elif pDisplayText.byDisplayType == SERVER_TEXT_SYSNOTICE:
        wstrMessage = pBuffer
        CDboEventGenerator.NotifyMessage( SDboEventNotify.PUBLIC, pBuffer )

        gui.RemoveLineFeed( wstrMessage )
        CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, L"", wstrMessage.size(), wstrMessage.c_str() )
    elif pDisplayText.byDisplayType == SERVER_TEXT_EMERGENCY:
        wstrMessage = pBuffer
        CNtlSLEventGenerator.BroadMsgNfy_Emergency( wstrMessage )

    elif pDisplayText.byDisplayType == SERVER_TEXT_CAUTION:
        CDboEventGenerator.NotifyMessage(SDboEventNotify.ACTION, pBuffer)
    elif pDisplayText.byDisplayType == SERVER_TEXT_TERRITORY:
        CDboEventGenerator.NotifyMessage(SDboEventNotify.TERRITORY, pBuffer)
    elif pDisplayText.byDisplayType == SERVER_TEXT_RESULTCODE:
        CDboEventGenerator.NotifyMessage(SDboEventNotify.RESULTCODE, pBuffer)

    elif pDisplayText.byDisplayType != SERVER_TEXT_UNKNOWN:
        DBO_WARNING_MESSAGE( "DisplayNotice Type is Wrong " << pDisplayText.byDisplayType)

def PacketHandler_GameCommonMsgNfy(pPacket) -> None:
    pResult = pPacket
    GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_GAME_COMMON_MSG_NFY"), True )

def PacketHandler_GSNPCShopStartRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_SHOP_START_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_OPEN_FAIL_NPC_DIALOG, PLACE_NONE, DIALOG_NPCSHOP)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_START_RES"), True )
        return

    pWorldConceptController = CNtlWorldConceptNPCCOMMU( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_NPC_COMMU) )
    pWorldConceptController.ChangeState(WORLD_NPC_SHOP)

    CDboEventGenerator.ShopEvent(pResult.byType, pResult.handle)

def PacketHandler_GSNPCShopBuyRes(pPacket) -> None:
    # 서버로부터 응답을 받았다
    API_GetSLPacketLockManager().Unlock(GU_SHOP_BUY_RES)

    pResult = pPacket
    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_BUY_RES"), True )
        return

    CDboEventGenerator.ShopEvent(TRM_BUY_SUCCESS, pResult.handle)

def PacketHandler_GSNPCShopSellRes(pPacket) -> None:
    # 서버로부터 응답을 받았다
    API_GetSLPacketLockManager().Unlock(GU_SHOP_SELL_RES)

    pResult = pPacket
    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_SELL_RES"), True )
        return

    CDboEventGenerator.ShopEvent(TRM_SELL_SUCCESS, 0)

def PacketHandler_GSNPCShopEndRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_SHOP_END_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_END_RES"), True )
        return

    # 상점을 닫는다
    CDboEventGenerator.ShopEvent(TRM_CLOSE, 0)

def PacketHandler_GSNPCEventShopStartRes(pPacket) -> None:
    # 이벤트 상점 시작
    API_GetSLPacketLockManager().Unlock( GU_SHOP_EVENTITEM_START_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_OPEN_FAIL_NPC_DIALOG, PLACE_NONE, DIALOG_NPCSHOP)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_EVENTITEM_START_RES"), True )
        return

    pWorldConceptController = CNtlWorldConceptNPCCOMMU( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_NPC_COMMU) )
    pWorldConceptController.ChangeState(WORLD_NPC_SHOP)

    CDboEventGenerator.ShopEvent(TRM_NPCSHOP_OPEN, pResult.handle)

def PacketHandler_GSNPCEventShopBuyRes(pPacket) -> None:
    # 이벤트 상점에서 구입을 했다
    API_GetSLPacketLockManager().Unlock(GU_SHOP_EVENTITEM_BUY_RES)

    pResult = pPacket
    if pResult and pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_EVENTITEM_BUY_RES"), True )
        return

    CDboEventGenerator.ShopEvent(TRM_BUY_SUCCESS, pResult.handle)

def PacketHandler_GSNPCEventShopEndRes(pPacket) -> None:
    # 이벤트 상점 종료
    API_GetSLPacketLockManager().Unlock( GU_SHOP_EVENTITEM_END_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_EVENTITEM_END_RES"), True )
        return

    # 상점을 닫는다
    CDboEventGenerator.ShopEvent(TRM_CLOSE, 0)

def PacketHandler_GSNPCShopItemIdentifyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_SHOP_ITEM_IDENTIFY_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_ITEM_IDENTIFY_RES"), True )
        return

    # Pos 슬롯 위치

    pItemData = &pResult.sItemData
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    hItem = Logic_GetItemHandleFromContainerPos( pResult.byPlace, pResult.byPos )

    CNtlSLEventGenerator.SobItemUpdate(pSobAvatar.GetSerialID(), hItem, pItemData.itemNo, pItemData.sOptionSet, pItemData.byPlace, pItemData.byPosition, pItemData.byStackcount, pItemData.byRank, pItemData.byGrade, pItemData.byCurrentDurability, pItemData.byCurrentDurability, pItemData.bNeedToIdentify, pItemData.byBattleAttribute, pItemData.byRestrictState, pItemData.awchMaker, pItemData.byDurationType, pItemData.nUseStartTime, pItemData.nUseEndTime)
    CDboEventGenerator.ItemIdentifyEffect( True, hItem )

    # 아이템 감정 퀘스트
    CNtlSLEventGenerator.TSItemIdentity()

def PacketHandler_GSItemDisassembleRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_ITEM_DISASSEMBLE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ITEM_DISASSEMBLE_RES"), True)
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    CNtlSLEventGenerator.SobItemDelete(pSobAvatar.GetSerialID(), pResult.hDeleteItem, pResult.byDeleteItemPlace, pResult.byDeleteItemPos)

    # tw: the smithy disassemble tab shows the received materials
    CDboEventGenerator.ItemDisassembleResult(pResult.ahResultItem)

def PacketHandler_GSItemSocketInsertBeadRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_ITEM_SOCKET_INSERT_BEAD_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS and pResult.wResultCode == GAME_ITEM_INSERT_BEAD_FAIL_AND_DEL:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ITEM_SOCKET_INSERT_BEAD_RES"), True)
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    CNtlSLEventGenerator.ItemSocketInsertBead(pSobAvatar.GetSerialID(), pResult.wResultCode == GAME_SUCCESS, pResult.byItemPlace, pResult.byItemPos, pResult.byRestrictState, pResult.byDurationType, pResult.nUseStartTime, pResult.nUseEndTime, pResult.sItemRandomOption, pResult.byBeadPlace, pResult.byBeadPos, pResult.byBeadRemainStack)

def PacketHandler_GSItemSocketDestroyBeadRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_ITEM_SOCKET_DESTROY_BEAD_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ITEM_SOCKET_DESTROY_BEAD_RES"), True)
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    CNtlSLEventGenerator.ItemSocketDestroyBead(pSobAvatar.GetSerialID(), pResult.byItemPlace, pResult.byItemPos, pResult.byRestrictState, pResult.byDurationType)

    GetAlarmManager().AlarmMessage("DST_ITEM_BEAD_DESTROY_SUCCESS")

def PacketHandler_GSItemExchangeRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_ITEM_EXCHANGE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_ITEM_EXCHANGE_RES"), True)
        return

def PacketHandler_GSScouterIndicatorRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_MEASURE_ERROR, pResult.hTarget, pResult.dwRetValue)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SCOUTER_INDICATOR_RES"), True )
        return

    CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_MEASURE_MEASURE_RESULT, pResult.hTarget, pResult.dwRetValue, pResult.wPhysicalOffence, pResult.wPhysicalDefence, pResult.wEnergyOffence, pResult.wEnergyDefence, pResult.wAttackRate, pResult.wDodgeRate)

def PacketHandler_GUTSConfirmStepRes(pPacket) -> None:
    pResult = pPacket

    if TS_TYPE_QUEST_CS == pResult.byTsType:
        GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_Avatar_TS_Confirm_Step( pResult.wResultCode, pResult.tId, pResult.tcCurId, pResult.tcNextId )
    elif TS_TYPE_PC_TRIGGER_CS == pResult.byTsType:
        GetNtlSLGlobal().GetSobAvatar().GetPCTriggerAgency().GU_Avatar_TS_Confirm_Step( pResult.wResultCode, pResult.tId, pResult.tcCurId, pResult.tcNextId )
    else:
        NTL_ASSERT( False, "The trigger system type miss match" )

def PacketHandler_GUTSUpdateSyncNfy(pPacket) -> None:
    pass  # TODO(snake): port the rest of this

def PacketHandler_GUTSSToCEvtStartNfy(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_Avatar_TS_SToC_Event_Start_NFY( pResult.tId, pResult.tcId, pResult.taId )

def PacketHandler_GUTSSToCEvtEndNfy(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_Avatar_TS_SToC_Event_End_NFY( pResult.tId, pResult.tcId, pResult.taId )

def PacketHandler_GUTSSToCEvtUpdateNfy(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_Avatar_TS_SToC_Event_Update_NFY( pResult.tId, pResult.tcId, pResult.taId, pResult.bySvrEvtType, pResult.bySlot, pResult.uEvtData )

def PacketHandler_GUQuestGiveUpRes(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_Avatar_TS_GiveUp_Quest( pResult.wResultCode, pResult.tId )

def PacketHandler_GUTSUpdateState(pPacket) -> None:
    pResult = pPacket

    match pResult.byTsType:
        case TS_TYPE_QUEST_CS:
            GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_TS_Update_State( pResult.tId, pResult.byType, pResult.wTSState, pResult.dwParam )
        break
        case TS_TYPE_PC_TRIGGER_CS:
            GetNtlSLGlobal().GetSobAvatar().GetPCTriggerAgency().GU_TS_Update_State( pResult.tId, pResult.byType, pResult.wTSState, pResult.dwParam )
        break
        case _:
            CNtlTSLog.Log( "Not supported trigger system type. Info[%d,%d]. [%s]", pResult.tId, pResult.byTsType, TS_CODE_TRACE() )
        break

def PacketHandler_GUQuestShareNfy(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_Quest_Share_Nfy( pResult.wResultCode, pResult.hActor, pResult.tId )

def PacketHandler_GUTSUpdateEventNfy(pPacket) -> None:
    pResult = pPacket

    match pResult.byTsType:
        case TS_TYPE_QUEST_CS:
            GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_TS_Update_Event_Nfy( pResult.teid )
        break
        case TS_TYPE_PC_TRIGGER_CS:
            GetNtlSLGlobal().GetSobAvatar().GetPCTriggerAgency().GU_TS_Update_Event_Nfy( pResult.teid )
        break
        case _:
            CNtlTSLog.Log( "Not supported trigger system type at TS Update Event. Info[%d]. [%s]", pResult.byTsType, TS_CODE_TRACE() )
        break

def PacketHandler_GUQuestResetNfy(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_TS_RemoveTMQQuest( pResult.startResetQID, pResult.endResetQID )

def PacketHandler_GUTSExcuteTrigger(pPacket) -> None:
    pResult = pPacket

    match pResult.byTsType:
        case TS_TYPE_QUEST_CS:
            GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_TS_Excute_Trigger( pResult.tId )
        break
        case TS_TYPE_PC_TRIGGER_CS:
            case _:
                CNtlTSLog.Log( "Not supported trigger system type at TS Update Event. Info[%d]. [%s]", pResult.byTsType, TS_CODE_TRACE() )
        break

def PacketHandler_GUTSExcuteTriggerObjectRes(pPacket) -> None:
    pResult = pPacket

    if RESULT_SUCCESS == pResult.wResultCode:
        pSobTObj = CNtlSobActor( GetNtlSobManager().GetSobObject( pResult.hTriggerObject ) )
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

        if pSobTObj and pSobAvatar and Logic_IsOperationTriggerActor( pSobTObj ):
            pBeData = CNtlBeCharData( pSobAvatar.GetBehaviorData() )
            pCtrlStuff = pBeData.GetCtrlStuff()

            pCtrlStuff.hTargetSerialId = pSobTObj.GetSerialID()
            pCtrlStuff.uExtra.sOperate.hTargetSerialId = pSobTObj.GetSerialID()
            pCtrlStuff.uExtra.sOperate.uiOperateTime = 0
            pCtrlStuff.uExtra.sOperate.uiTblId = Logic_GetDirectIdTriggerActor( pSobTObj )

            CNtlSLEventGenerator.SobStateTransition( pSobAvatar.GetSerialID(), NTL_FSMSID_TRIGGER_OPERATE )

def PacketHandler_GUTSTriggerObjectDialogNfy(pPacket) -> None:
    pResult = pPacket

    pSobTObj = CNtlSobTriggerObject(GetNtlSobManager().GetSobObject( pResult.hTriggerObject ) )
    pSobTObjAttr = CNtlSobTriggerObjectAttr(pSobTObj.GetSobAttr() )

    if pSobTObj and pSobTObjAttr:
        eObjConvType: "eOBJCONV_TYPE" = None
        if 0xff == pResult.byDialogType:
            eObjConvType = eOBJCONV_TYPE_INVALID
        else:
            eObjConvType = pResult.byDialogType

        sTS_KEY sKey; sKey.Init()
        sKey.byTSType = TS_TYPE_OBJECT_TRIGGER_S

        CNtlSLEventGenerator.QuestObjDialog_Req( sKey, eObjConvType, Logic_GetActiveWorldTableId(), pSobTObjAttr.GetTriggerObjectTbl().tblidx, pResult.textTblidx )

def PacketHandler_GUTSPCDialogNfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.TSPCDialog_Nfy( pResult.textTblidx )

def PacketHandler_GUQuestObjectVisitRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())

def PacketHandler_GUSkipContainer(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.TSSkipContainer(pResult.tId, pResult.tcId)

def PacketHandler_GUQuestForceCompletion(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetSobAvatar().GetQuestAgency().GU_Qeust_Force_Completion( pResult.questId )

def PacketHandler_GSTradeStartNfy(pPacket) -> None:
    # 거래 요청을 받은 사람에게 거래 시작을 알린다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetMsgBoxManager().DeleteMsgBox( "DST_TRADE_ACCEPT_TRADE" )
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_START_NFY"), True )
        return

    GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)
    GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_TRADE)

    pTradeConcept = CNtlWorldConceptTrade( GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_SECOND_GRADE) )
    NTL_ASSERT(pTradeConcept, "PacketHandler_GSTradeStartNfy, Not exist Trade world concept")
    pTradeConcept.SetOtherPCHandle(pResult.hTarget)

    CDboEventGenerator.UserTrade(USERTRADE_START, pResult.hTarget, pResult.handle, pResult.byEmptyInven)

def PacketHandler_GSTradeStartRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_TRADE_START_RES )

    # 거래 요청을 한 사람에게 시작을 알린다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_START_RES"), True )
        return

    GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)
    GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_TRADE)

    pTradeConcept = CNtlWorldConceptTrade( GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_SECOND_GRADE) )
    NTL_ASSERT(pTradeConcept, "PacketHandler_GSTradeStartNfy, Not exist Trade world concept")
    pTradeConcept.SetOtherPCHandle(pResult.hTarget)

    CDboEventGenerator.UserTrade(USERTRADE_START, pResult.hTarget, pResult.handle, pResult.byEmptyInven)

def PacketHandler_GSTradeOKReq(pPacket) -> None:
    # 다른 사람으로부터 거래를 신청받는다
    pResult = pPacket

    pSobPlayer = CNtlSobPlayer(GetNtlSobManager().GetSobObject(pResult.handle))
    pSobPlayerAttr = CNtlSobPlayerAttr(pSobPlayer.GetSobAttr())

    if Logic_CanAcceptOthersAsk() == False:
        GetDboGlobal().GetGamePacketGenerator().SendTradeOkReq(pResult.handle, ACCEPT_RES_TYPE_CANCEL)
        GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)
        return
    elif Logic_IsBlackList(pResult.handle):  # 블랙리스트에 등록되어 있는 경우 거절
        GetDboGlobal().GetGamePacketGenerator().SendTradeOkReq(pResult.handle, ACCEPT_RES_TYPE_DENY)
        GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)
        return

    # 질문을 한 PC의 핸들 저장
    GetDboGlobal().SetAskedPCSerial(pResult.handle)

    #memset((char*)awcPacketMessageBuffer, 0, sizeof(WCHAR) * dPACKET_MEESAGE_LENGTH);
    #swprintf_s(awcPacketMessageBuffer, dPACKET_MEESAGE_LENGTH, GetDisplayStringManager()->GetString("DST_TRADE_ACCEPT_TRADE"), pSobPlayerAttr->GetName() );

    # %s님의 거래 요청에 응하시겠습니까?
    #CDboEventGenerator::MsgBoxShow(awcPacketMessageBuffer, MBW_USER_TRADE_REQ, MBTF_OK | MBTF_CANCEL);
    GetAlarmManager().FormattedAlarmMessage( "DST_TRADE_ACCEPT_TRADE", False, None, pSobPlayerAttr.GetName() )

def PacketHandler_GSTradeAddNfy(pPacket) -> None:
    # 다른 사람이 아이템을 등록한다
    pResult = pPacket

    CDboEventGenerator.UserTrade(USERTRADE_ADD_ITEM_NOTIFY, INVALID_SERIAL_ID, pResult.hItem, pResult.byCount, (void*)&pResult.sItem)

def PacketHandler_GSTradeAddRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_TRADE_ADD_RES )

    # 자신이 아이템을 등록한다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_ADD_RES"), True )
        return

    GetIconMoveManager().IconMoveEnd()

    CDboEventGenerator.UserTrade(USERTRADE_ADD_ITEM, INVALID_SERIAL_ID, pResult.hItem, pResult.byCount)

def PacketHandler_GSTradeDelNfy(pPacket) -> None:
    # 다른 사람이 아이템을 등록해제한다
    pResult = pPacket

    CDboEventGenerator.UserTrade(USERTRADE_DEL_ITEM_NOTIFY, INVALID_SERIAL_ID, pResult.hItem)

def PacketHandler_GSTradeDelRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_TRADE_DEL_RES )

    # 내가 아이템을 등록해제한다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_DEL_RES"), True )
        return

    CDboEventGenerator.UserTrade(USERTRADE_DEL_ITEM, INVALID_SERIAL_ID, pResult.hItem)

def PacketHandler_GSTradeModifyNfy(pPacket) -> None:
    # 다른 사람이 아이템 갯수를 변경하였다
    pResult = pPacket

    CDboEventGenerator.UserTrade(USERTRADE_UPDATE_ITEM_NOTIFY, INVALID_SERIAL_ID, pResult.hItem, pResult.byCount)

def PacketHandler_GSTradeModifyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_TRADE_MODIFY_RES )

    # 내가 아이템을 아이템 갯수를 변경하였다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_MODIFY_RES"), True )
        return

    CDboEventGenerator.UserTrade(USERTRADE_UPDATE_ITEM, INVALID_SERIAL_ID, pResult.hItem, pResult.byCount)

def PacketHandler_GSTradeZennyUpdateNfy(pPacket) -> None:
    # 다른 사람이 제니를 변경하였다
    pResult = pPacket

    CDboEventGenerator.UserTrade(USERTRADE_UPDATE_ZENNY_NOTIFY, INVALID_SERIAL_ID, pResult.dwZenny)

def PacketHandler_GSTradeZennyUpdateRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_TRADE_ZENNY_UPDATE_RES )

    # 내가 제니를 변경하였다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_ZENNY_UPDATE_RES"), True )
        return

    GetIconMoveManager().IconMoveEnd()

    CDboEventGenerator.UserTrade(USERTRADE_UPDATE_ZENNY, INVALID_SERIAL_ID, pResult.dwZenny)

def PacketHandler_GSTradeEndNfy(pPacket) -> None:
    # 상대방이 거래 준비를 끝났다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_END_NFY"), True )
        return

    GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)

    CDboEventGenerator.UserTrade(USERTRADE_REDAY_NOTIFY, INVALID_SERIAL_ID, INVALID_SERIAL_ID, 0, (VOID*)&pResult.bIsSet)

def PacketHandler_GSTradeEndRes(pPacket) -> None:
    # 내가 거래 준비가 끝났다
    API_GetSLPacketLockManager().Unlock( GU_TRADE_END_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_END_RES"), True )
        return

    GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)

    CDboEventGenerator.UserTrade(USERTRADE_REDAY, INVALID_SERIAL_ID, INVALID_SERIAL_ID, 0, (VOID*)&pResult.bIsSet)

def PacketHandler_GSTradeCancelNfy(pPacket) -> None:
    # 서버에서 다양한 이유로 GU_TRADE_START_RES의 응답 대신 GU_TRADE_CANCEL_NFY로 종료될 수 있다
    API_GetSLPacketLockManager().Unlock( GU_TRADE_START_RES )

    # 상대방이 거래를 종료하였다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        # 종료되는 이유를 설명하고 남은 로직을 계속 진행한다
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_START_RES"), True )

    GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)

    # 상대방이 거래를 종료하였습니다
    GetAlarmManager().AlarmMessage("DST_TRADE_OTHER_CANCLE_TRADE")

    if GetDialogManager().IsOpenDialog(DIALOG_TRADECART):
        CDboEventGenerator.UserTrade(USERTRADE_END)

def PacketHandler_GSTradeCancelRes(pPacket) -> None:
    # 내가 거래를 종료하였다

    # 서버에서 다양한 이유로 GU_TRADE_START_RES의 응답 대신 GU_TRADE_CANCEL_RES로 종료될 수 있다
    API_GetSLPacketLockManager().Unlock( GU_TRADE_START_RES )
    API_GetSLPacketLockManager().Unlock( GU_TRADE_CANCEL_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        # 종료되는 이유를 설명하고 남은 로직을 계속 진행한다
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_CANCEL_RES"), True )

    GetDboGlobal().SetAskedPCSerial(INVALID_SERIAL_ID)

    if GetDialogManager().IsOpenDialog(DIALOG_TRADECART):
        CDboEventGenerator.UserTrade(USERTRADE_END)

def PacketHandler_GSTradeDeclineRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_TRADE_DENY_RES )

    # 내가 거래 신청을 받지 않도록 요청하였다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TRADE_DENY_RES"), True )
        return

    if pResult.bIsDeny:
        # 거래 신청을 받지 않는다
        CDboEventGenerator.UserTrade(USERTRADE_DECLINE, INVALID_SERIAL_ID)
    else:
        # 거래 신청을 받는다
        CDboEventGenerator.UserTrade(USERTRADE_ACCEPT, INVALID_SERIAL_ID)

def PacketHandler_GUTutorial_Hint_Update_Res(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_TUTORIAL_HINT_UPDATE_RES"), True )
        return

    CNtlSLEventGenerator.HelpHintEvent(pResult.dwTutorialHint)

def PacketHandler_GUTeleCast_Message_Beg_Nfy(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    #sGU_TELECAST_MESSAGE_BEG_NFY* pResult = (sGU_TELECAST_MESSAGE_BEG_NFY*)pPacket;
    # CNtlSLEventGenerator::SLTeleCastMessageBeg_Nfy(pResult->npcTblidx,
    # pResult->byTelecastType,
    # pResult->speechTblidx,
    # pResult->dwDisplayTime);

def PacketHandler_GUTeleCast_Message_End_Nfy(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    # sGU_TELECAST_MESSAGE_END_NFY* pResult = (sGU_TELECAST_MESSAGE_END_NFY*)pPacket;
    # CNtlSLEventGenerator::SLTeleCastMessageEnd_Nfy();

def PacketHandler_GUBroad_Message_Beg_Nfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.BroadMsgNfy_TSBeg( pResult.byUIDirType, pResult.byUIShowHideTypel, pResult.byUIBalloonShapeType, pResult.byUISpeechDirType, pResult.byOwnerCondition, pResult.byOwnerType, pResult.uiOwnerTblIdx, pResult.uiQuestTextTblidx, pResult.fDisplayTime )


def PacketHandler_GUBroad_Message_End_Nfy(pPacket) -> None:
    CNtlSLEventGenerator.BroadMsgNfy_TSEnd()

def PacketHandler_GUMini_Narration(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.BroadMsgNfy_MiniNarration( pResult.uiNarrtionTblidx )

def PacketHandler_GU_Progess_message_Nfy(pPacket) -> None:
    pResult = pPacket

    # byProgressType, byMessageValue, byMessageType 순서로 받은 인자를
    # 2번째 3번째 값을 바꾸어서 적용한다
    CDboEventGenerator.FlashNotify(pResult.byProgressType, pResult.byMessageValue, pResult.byMessageType)

def PacketHandler_GU_Direction_Indicate_Nfy(pPacket) -> None:
    pResult = pPacket

    vLoc: "RwV3d" = None

    if pResult.bIndicate:
        vLoc.x = pResult.vLoc.x
        vLoc.y = pResult.vLoc.y
        vLoc.z = pResult.vLoc.z
    else:
        vLoc.x = 0.
        vLoc.y = 0.
        vLoc.z = 0.

    CNtlSLEventGenerator.SLDirection_Nfy(pResult.bIndicate, vLoc)

def PacketHandler_GSTObjectUpdateState(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.TObjectUpdateState( pResult.handle, pResult.tobjectBrief.objectID, pResult.tobjectState.byState, pResult.tobjectState.bySubStateFlag, pResult.tobjectState.dwStateTime )

def PacketHandler_GSCharDialog(pPacket) -> None:
    pResult = pPacket

    CDboEventGenerator.ServerCharDialog( pResult.hSubject, pResult.byDialogType, pResult.textTblidx, pResult.bIsRefSpeechTable, pResult.wTextLen, pResult.awchText )

def PacketHandler_GSCharDirectPlay(pPacket) -> None:
    pDirectPlay = pPacket

    if pDirectPlay.byPlayMode == DIRECTION_CINEMATIC:
        pLinkTbl = API_GetTableContainer().GetDirectionLinkTable()
        if pLinkTbl == None:
            return

        pLinkTblData = sDIRECTION_LINK_TBLDAT( pLinkTbl.FindData(pDirectPlay.directTblidx) )
        if pLinkTblData == None:
            return

        strFunc = pLinkTblData.szFunctionName
        strFunc += "()"
        DBO_WARNING_MESSAGE("Start directplay: " << strFunc.c_str())
        pLuaState = GetLuaState()
        pLuaState.RunString(strFunc.c_str())

        if pDirectPlay.bCanSkip:
            GetNtlDTCinematicManager().SetCanSkip(True)
    elif pDirectPlay.byPlayMode == DIRECTION_FLASH:
        # tw: the direction link names the flash, e.g. the dwc start, clear and fail notify
        pLinkTbl = API_GetTableContainer().GetDirectionLinkTable()
        if pLinkTbl == None:
            return

        pLinkTblData = sDIRECTION_LINK_TBLDAT(pLinkTbl.FindData(pDirectPlay.directTblidx))
        if pLinkTblData == None or pLinkTblData.byType != DIRECTION_LINK_TYPE_FLASH:
            return

        strFile = pLinkTblData.szFunctionName
        strFile += ".swf"
        CDboEventGenerator.FlashNotifyString(strFile.c_str(), None, False)

def PacketHandler_GSCharDirectPlayCancelNfy(pPacket) -> None:
    pNfy = pPacket

    # Event
    CNtlPLEventGenerator.EventDirectPlayCancel(pNfy.hPc)

def PacketHandler_GSCharDirectPlayEnd(pPacket) -> None:
    GetNtlDTCinematicManager().Clear()

def PacketHandler_GUDBCCheckRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_DRAGONBALL_CHECK_RES)

    pResult = pPacket

    CNtlSLEventGenerator.DBCCheck_Res(pResult.wResultCode, pResult.hObject)

def PacketHandler_GUDBCRewardRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_DRAGONBALL_REWARD_RES)

    pResult = pPacket

    CNtlSLEventGenerator.DBCReward_Res(pResult.wResultCode, pResult.hObject)

def PacketHandler_GUDBCCollectNfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.DBCCollect_Nfy(pResult.wResultCode, pResult.hObject)

def PacketHandler_GUDBCSchedule(pPacket) -> None:
    pResult = pPacket

    sDBCScheduleInfo: "SNtlEventDBCSchedule_Info" = None
    sDBCScheduleInfo.bIsAlive = pResult.bIsAlive
    sDBCScheduleInfo.byEventType = pResult.byEventType
    sDBCScheduleInfo.nStartTime = pResult.nStartTime
    sDBCScheduleInfo.nEndTime = pResult.nEndTime
    sDBCScheduleInfo.dwMainTerm = pResult.dwMainTerm
    sDBCScheduleInfo.dwSubTerm = pResult.dwSubTerm
    sDBCScheduleInfo.byTermType = pResult.byTermType

    GetDboGlobal().SetDBCScheduleInfo(sDBCScheduleInfo)

    CNtlSLEventGenerator.DBCSchedule_Info(pResult.bIsAlive, pResult.byEventType, pResult.nStartTime, pResult.nEndTime, pResult.dwMainTerm, pResult.dwSubTerm, pResult.byTermType)

def PacketHandler_TimeQuestEnterRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_TIMEQUEST_ENTER_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "GU_TIMEQUEST_ENTER_RES").c_str())
        return

    # Event


def PacketHandler_GUAuctionHouseListRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_TENKAICHIDAISIJYOU_LIST_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "GU_TENKAICHIDAISIJYOU_LIST_RES").c_str())
        return

    CNtlSLEventGenerator.AuctionHouseListRes(pResult.uiPage, pResult.uiMaxPage, pResult.byListNum, pResult.byPage)

def PacketHandler_GUAuctionHouseData(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.AuctionHouseListData(pResult.sData)

def PacketHandler_GUAuctionHouseSellRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_TENKAICHIDAISIJYOU_SELL_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "GU_TENKAICHIDAISIJYOU_SELL_RES").c_str())
        return

    CNtlSLEventGenerator.AuctionHouseSellRes(pResult.byPlace, pResult.byPosition, pResult.byCount)

def PacketHandler_GUAuctionHouseSellCancelRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_TENKAICHIDAISIJYOU_SELL_CANCEL_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "GU_TENKAICHIDAISIJYOU_SELL_CANCEL_RES").c_str())
        return

    CNtlSLEventGenerator.AuctionHouseSellCancelRes(pResult.nItem)

def PacketHandler_GUAuctionHouseBuyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_TENKAICHIDAISIJYOU_BUY_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "GU_TENKAICHIDAISIJYOU_BUY_RES").c_str())
        return

    # set zeni
    Logic_SetZenny(pResult.dwMoney)

    # Event
    CNtlSLEventGenerator.AuctionHouseBuyRes(pResult.nItem)

def PacketHandler_GUCharAwayRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CHAR_AWAY_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.CharAway(pResult.bIsAway)

def PacketHandler_GUCharMailInfo(pPacket) -> None:
    pResult = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pAvatarInfo.byMailCount = pResult.byMailCount
    pAvatarInfo.byUnreadMailCountNormal = pResult.byNormalCount
    pAvatarInfo.byUnreadMailCountManager = pResult.byManagerCount

# ActionMap
def PacketHandler_GUCharKeyInfo(pPacket) -> None:
    pData = pPacket

    CNtlSLEventGenerator.ActionMapLoadInfo( pData.byCount, pData.asData )

def PacketHandler_GUCharKeyUpdateRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        CNtlSLEventGenerator.ActionMapUpdateRes( False )

    CNtlSLEventGenerator.ActionMapUpdateRes( True )


def PacketHandler_GUPortalInfoRes(pPacket) -> None:
    # receive portal info
    pResult = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    memset(pAvatarInfo.aPortalID, INVALID_BYTE, len(pAvatarInfo.aPortalID))

    for i in range(0, pResult.byCount):
        pAvatarInfo.aPortalID[i] = pResult.aPortalID[i]

    #CNtlSLEventGenerator::PortalInfoRes(pResult->byCount, pResult->aPortalID)

def PacketHandler_GUPortalAddRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PORTAL_ADD_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PORTAL_ADD_RES"), True)
        return

    # Event
    CNtlSLEventGenerator.PortalAddRes(pResult.PortalID)

def PacketHandler_GUPortalRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PORTAL_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PORTAL_RES"), True)
        return

    # Event
    CNtlSLEventGenerator.PortalRes(pResult.byPoint)

def PacketHandler_GUBotCautionNfy(pPacket) -> None:
    pData = pPacket

    CNtlSLEventGenerator.BotCaution_Nfy(pData.hBot)

def PacketHandler_GUBotHelpMeNfy(pPacket) -> None:
    pData = pPacket

    CNtlSLEventGenerator.BotHelpMe_Nfy(pData.hBot, pData.bIsRequester)

def PacketHandler_GSTutorial_PlayQuitRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_TUTORIAL_PLAY_QUIT_RES )

    pTutorialPlayQuitRes = pPacket

    if pTutorialPlayQuitRes.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pTutorialPlayQuitRes.wResultCode, "GU_TUTORIAL_PLAY_QUIT_RES"), True )

def PacketHandler_GURideOnBusRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_RIDE_ON_BUS_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    pNPC_TBLDAT = Logic_GetNPCDataFromSob(pResult.hTarget)
    if pNPC_TBLDAT:
        GetAlarmManager().FormattedAlarmMessage("DST_BUS_SUCCESS_GET_ON", False, None, pNPC_TBLDAT.amerchant_Tblidx[0] )

    # NOTE: 성공후에는 스테이트 변환이 날라오기 때문에, 실제 처리는 스테이트에서 한다.

def PacketHandler_GURideOffBusRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_RIDE_OFF_BUS_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    # NOTE: 성공후에는 스테이트 변환이 날라오기 때문에, 실제 처리는 스테이트에서 한다.

def PacketHandler_GUAfterEffectRemainTimeNfy(pPacket) -> None:
    pData = pPacket
    CNtlSLEventGenerator.SobAfterEffectRemainTimeNfy(pData.dwTimeRemaining)

def PacketHandler_GUTransformCancelRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return
    else:
        state: "sASPECTSTATE" = None
        state.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID
        CNtlSLEventGenerator.SobTransform(GetNtlSLGlobal().GetSobAvatar().GetSerialID(), state)

def PacketHandler_GUSkillConfuseTragetNfy(pPacket) -> None:
    pData = pPacket
    CNtlSLEventGenerator.SobCondConfused(True, pData.hSubject, pData.hTarget)

def PacketHandler_GUSkillTerrorCourseChangeNfy(pPacket) -> None:
    pData = pPacket
    CNtlSLEventGenerator.SobCondTerror(True, pData.hSubject, pData.hAttacker)

def PacketHandler_GUCharRankBattleScore(pPacket) -> None:
    pData = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pAvatarInfo.sRankBattleScoreInfo.wMaxStraightWin = pData.sScoreInfo.wMaxStraightWin
    pAvatarInfo.sRankBattleScoreInfo.wStraightWin = pData.sScoreInfo.wStraightWin
    pAvatarInfo.sRankBattleScoreInfo.wMaxStraightKOWin = pData.sScoreInfo.wMaxStraightKOWin
    pAvatarInfo.sRankBattleScoreInfo.wStraightKOWin = pData.sScoreInfo.wStraightKOWin
    pAvatarInfo.sRankBattleScoreInfo.dwWin = pData.sScoreInfo.dwWin
    pAvatarInfo.sRankBattleScoreInfo.dwDraw = pData.sScoreInfo.dwDraw
    pAvatarInfo.sRankBattleScoreInfo.dwLose = pData.sScoreInfo.dwLose
    pAvatarInfo.sRankBattleScoreInfo.fPoint = pData.sScoreInfo.fPoint

def PacketHandler_GUWaguCoinInfo(pPacket) -> None:
    pData = pPacket

    Logic_SetWaguCoin(pData.wWaguWaguCoin)

def PacketHandler_GUEventCoinInfo(pPacket) -> None:
    pData = pPacket

    Logic_SetEventCoin(pData.wEventCoin)


def PacketHandler_GUDisconnectNfy(pPacket) -> None:
    pResult = pPacket

    GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_DISCONNECTED_NFY"), True )

    pConnectData = GetDboGlobal().GetConnectData()
    pConnectData.sGameCon.bBanishment = True

def PacketHandler_GUDiceRollRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_DICE_ROLL_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_DICE_ROLL_RES"), True )
        return

    CDboEventGenerator.DiceResult(Logic_GetAvatarHandle(), DICE_WORKD_ID_ACTION, pResult.wDiceResult)

def PacketHandler_GUDiceRolledNfy(pPacket) -> None:
    pResult = pPacket
    CDboEventGenerator.DiceResult(pResult.hSubject, DICE_WORKD_ID_ACTION, pResult.wDiceResult)

def PacketHandler_GUShopGambleBuyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_SHOP_GAMBLE_BUY_RES )

    pResult = pPacket

    CDboEventGenerator.ShopGambleBuyRes( pResult.wResultCode, pResult.handle, pResult.hItem )

    CNtlSLEventGenerator.TSSlotMachine()

def PacketHandler_GUTeleportProposalNfy(pPacket) -> None:
    pNotify = pPacket

    # 구조체를 한번에 날린다.
    data: "SDboEventTeleportProposalNfy" = None
    data.byTeleportType = pNotify.byTeleportType
    data.byInfoIndex = pNotify.byInfoIndex
    data.wWaitTime = pNotify.wWaitTime
    data.worldTblidx = pNotify.worldTblidx

    data.dwReserve = pNotify.dwReserve
    data.byBudokaiMatchDepth = pNotify.byBudokaiMatchDepth

    NTL_SAFE_WCSCPY(data.wszSummonnerName, pNotify.wszSummonnerName)

    CDboEventGenerator.TeleportProposalNfy( data )

def PacketHandler_GUTeleportConfirmRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_TELEPORT_CONFIRM_RES)

    pResult = pPacket

    data: "SDboEventTeleportConfirmRes" = None
    data.wResultCode = pResult.wResultCode
    data.byTeleportIndex = pResult.byTeleportIndex
    data.bTeleport = pResult.bTeleport
    data.bClearInterface = pResult.bClearInterface

    # ResultCode 검사 등 모든 것을 TeleportProposalManager에서 받아서 처리한다.

    CDboEventGenerator.TeleportConfirmRes( data )

def PacketHandler_NickNameChangedNfy(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    # sGU_CHAR_NICKNAME_CHANGED_NFY* pResult = (sGU_CHAR_NICKNAME_CHANGED_NFY*)pPacket;
    #
    # CNtlSLEventGenerator::ChangeNickName( pResult->hSubject, pResult->nicknameTblidx );

def PacketHandler_SystemDisplayResultCode(pPacket) -> None:
    pResult = pPacket

    szText = GetDisplayStringManager().GetString(Logic_GetResultCodeString(pResult.wResultCode, "GU_SYSTEM_DISPLAY_RESULTCODE"), CDisplayStringManager.SERVER_SYNC_RESULT_MSG )
    if None == szText:
        return

    wstrMessage = szText

    nMsgLen = wstrMessage.size()
    nMsgLen = (nMsgLen < NTL_MAX_LENGTH_OF_CHAT_MESSAGE ? nMsgLen : NTL_MAX_LENGTH_OF_CHAT_MESSAGE)

    pBuffer = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
    memset( pBuffer, 0, len( pBuffer ) )
    memcpy( pBuffer, szText, len( WCHAR ) * nMsgLen )

    if pResult.byDisplayType == SERVER_TEXT_SYSTEM:
        gui.RemoveLineFeed( wstrMessage )
        CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, L"", wstrMessage.size(), wstrMessage.c_str() )
    elif pResult.byDisplayType == SERVER_TEXT_NOTICE:
        CDboEventGenerator.NotifyMessage( SDboEventNotify.PUBLIC, pBuffer )
    elif pResult.byDisplayType == SERVER_TEXT_SYSNOTICE:
        gui.RemoveLineFeed( wstrMessage )
        CDboEventGenerator.SayMessage( CHAT_TYPE_SYSTEM, L"", wstrMessage.size(), wstrMessage.c_str() )

        CDboEventGenerator.NotifyMessage( SDboEventNotify.PUBLIC, pBuffer )
    elif pResult.byDisplayType == SERVER_TEXT_EMERGENCY:
        CNtlSLEventGenerator.BroadMsgNfy_Emergency( wstrMessage )
    elif pResult.byDisplayType == SERVER_TEXT_UNKNOWN:
        pass  # TODO(snake): port the rest of this
        #CNtlSLEventGenerator::BroadMsgNfy_Emergency(wstrMessage);// TODO
    else:
        NTL_ASSERTFAIL( "DisplayNotice Type is Wrong" )

def PacketHandler_GSCharPushedNfy(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    # sGU_CHAR_PUSHED_NFY* pData = (sGU_CHAR_PUSHED_NFY*)pPacket;
    # RwV3d vDestLoc;
    # vDestLoc.x = pData->vDestLoc.x;
    # vDestLoc.y = pData->vDestLoc.y;
    # vDestLoc.z = pData->vDestLoc.z;
    #
    # CNtlSLEventGenerator::SobPushingNfy(pData->hSubject, pData->byAttackResult, pData->wAttackResultValue, vDestLoc);

def PacketHandler_GUHTBLastStepChangedNfy(pPacket) -> None:
    pHTBRPBall = pPacket

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pHTBRPBall.hSubject) )

    if pActor == None:
        return

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pHTBStuff = pBeData.GetHTBStuff()

    pHTBStuff.byStepCount = pHTBRPBall.byLastStep

def PacketHandler_GSHTBRPBallResultDecidedNfy(pPacket) -> None:
    pHTBRPBall = pPacket

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    hAvatarSerialId = pSobAvatar.GetSerialID()

    bWin = False
    bAttacker = False
    iAttackPoint = pHTBRPBall.bySubjectRpBallUsed
    iDefenderPoint = pHTBRPBall.byTargetRpBallUsed

    # 공격자 인가?
    if hAvatarSerialId == pHTBRPBall.hAttacker:
        bAttacker = True

    if hAvatarSerialId == pHTBRPBall.hWinner:
        bWin = True

    if not pHTBRPBall.bHasSubjectRpBallUsed:
        iAttackPoint = -1

    if not pHTBRPBall.bHasTargetRpBallUsed:
        iDefenderPoint = -1

    CNtlSLEventGenerator.HTBRPResult(iAttackPoint, iDefenderPoint, bWin, bAttacker)

def PacketHandler_GURPIncreaseStartNfy(pPacket) -> None:
    CDboEventGenerator.RPCharge( True, False )

def PacketHandler_GURPDecreaseStartNfy(pPacket) -> None:
    CDboEventGenerator.RPCharge( False, False )

def PacketHandler_GURPIncreaseStopNfy(pPacket) -> None:
    CDboEventGenerator.RPCharge( True, True )

def PacketHandler_GUCharIsBattleCombating(pPacket) -> None:
    pRes = pPacket

    CDboEventGenerator.BattleCombatMode(pRes.bIsBattle)

def PacketHandler_GUDynamicObjectUpdateState(pPacket) -> None:
    pState = pPacket

    CNtlSLEventGenerator.DynamicObjectUpdateState( pState.handle, pState.dynamicObjBrief, pState.dynamicObjState )

def PacketHandler_GUGMBudokaiServerEnterRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_GM_BUDOKAI_SERVER_ENTER_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_GM_BUDOKAI_SERVER_ENTER_RES"), True )
        return

def PacketHandler_GUGMBudokaiServerLeaveRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_GM_BUDOKAI_SERVER_LEAVE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_GM_BUDOKAI_SERVER_LEAVE_RES"), True )
        return

def PacketHandler_GUGMBudokaiMatchProgressInfoReq(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_GM_MATCH_PROGRESS_INFO_RES)
    CDboEventGenerator.ObserverMenu(OBSERVER_TENKAICHI_MATCH_DATA_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_GM_MATCH_PROGRESS_INFO_RES"), True )
        return

    pGMQuickSlot = GetDialogManager().GetDialog(DIALOG_GM_QUICKSLOT)
    if pGMQuickSlot:
        pGMPopupGui = pGMQuickSlot.GetPopupGui()
        if pGMPopupGui:
            pGMPopupGui.SetBudokaiInfo(pResult.byMatchType, pResult.byMatchWorldType, pResult.byMatchDepth, pResult.byStateCount, pResult.aStateList)

    CDboEventGenerator.ObserverMenu(OBSERVER_TENKAICHI_MATCH_DATA, INVALID_SERIAL_ID, pResult.byMatchType)

def PacketHandler_GUGMBudokaiMatchArenaEnterReq(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_GM_MATCH_ARENA_ENTER_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_GM_MATCH_ARENA_ENTER_RES"), True )
        return

def PacketHandler_GUGMBudokaiMatchArenaLeaveReq(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_BUDOKAI_GM_MATCH_ARENA_LEAVE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BUDOKAI_GM_MATCH_ARENA_LEAVE_RES"), True )
        return

def PacketHandler_GUMonsterTransformedNfy(pPacket) -> None:
    pData = pPacket

    CNtlSLEventGenerator.SobMobTransform(pData.hSubject, pData.newTblidx)

def PacketHandler_GSChildAdultSwitchedNfy(pPacket) -> None:
    pData = pPacket

    CNtlSLEventGenerator.SobChangeAdult(pData.hSubject, pData.bIsAdult)

    if pData.hSubject == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
        if pData.bIsAdult:
            GetAlarmManager().AlarmMessage( "DST_CHAR_GROWN_UP" )
        else:
            GetAlarmManager().AlarmMessage("DST_CHAR_GROWN_DOWN")

def PacketHandler_GSChangeClassAuthorityChangedNfy(pPacket) -> None:
    pData = pPacket

    pAvatarAttr = CNtlSobAvatarAttr( GetNtlSLGlobal().GetSobAvatar().GetSobAttr() )
    if pAvatarAttr:
        pAvatarAttr.m_bCanChangeClass = pData.bCanChangeClass

    CNtlSLEventGenerator.ChangeClassAuthorityChanged( pData.bCanChangeClass )

def PacketHandler_GUSoundPlayBGM(pPacket) -> None:
    pResult = pPacket

    GetNtlSoundMoodManager().Condition_AskPlay_from_Server(pResult)

def PacketHandler_GUCharUpdateNetPy(pPacket) -> None:
    pData = pPacket

    CDboEventGenerator.UpdateNetPy(pData.netP, pData.dwAccumulationNetP, pData.timeNextGainTime)

    # 기존값과 비교를 위해서, 세팅은 뒤에 한다.
    Logic_SetNetPy(pData.netP)

def PacketHandler_GUBusLocationNfy(pPacket) -> None:
    # 아바타가 위치하고 있는 존의 버스 위치, 방향 정보를 받았다
    pResult = pPacket

    v3Pos = [pResult.vCurLoc.x, pResult.vCurLoc.y, pResult.vCurLoc.z]
    v3Dir = [pResult.vCurDir.x, pResult.vCurDir.y, pResult.vCurDir.z]

    CNtlSLEventGenerator.BusMove(BUS_MOVE_POS_DIR, pResult.hSubject, pResult.busTblidx, v3Pos, v3Dir)

def PacketHandler_GUBusLocationErasedNfy(pPacket) -> None:
    # 아바타가 위치하고 있는 존의 버스가 사라졌다(혹은 디스폰)
    pResult = pPacket

    CNtlSLEventGenerator.BusMove(BUS_MOVE_DELETE_BUS, pResult.hSubject, INVALID_TBLIDX, None, None)

def PacketHandler_GUBusLocationResetAllNfy(pPacket) -> None:
    # 기존에 서버로 부터 받았던 버스의 위치, 방향 정보를 모두 지운다
    #sGU_BUS_LOCATION_RESET_ALL_NFY* pResult = (sGU_BUS_LOCATION_RESET_ALL_NFY*)pPacket;

    CNtlSLEventGenerator.BusMove(BUS_MOVE_RESET, INVALID_SERIAL_ID, INVALID_TBLIDX, None, None)

def PacketHandler_GUItemExpiredNfy(pPacket) -> None:
    pResult = pPacket

    pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pResult.hItem ) )

    if pSobItem:
        pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
        pSobItemAttr.Expired()

        data: "sMsgBoxData" = None
        data.sItemInfo.hSerial = pResult.hItem
        data.sItemInfo.ePlace = PLACE_BAG
        data.sItemInfo.nPlaceIdx = pSobItem.GetParentItemSlotIdx()
        data.sItemInfo.nSlotIdx = pSobItem.GetItemSlotIdx()

        CNtlSLEventGenerator.SobUpdate( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), EVENT_AIUT_ITEM, 0 )
        GetAlarmManager().FormattedAlarmMessage( "DST_COMMERCIAL_MB_UPDATE_TERM_LIMETED_ITEM_MSG", False, data, API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText( pSobItemAttr.GetItemTbl().Name ).c_str() )
    else:
        DBO_ASSERTE( "PacketHandler_GUItempExpredNfy : Item Handle is invalid" )
        # Place, Pos로 다시 한번 검사

def PacketHandler_GUCharRefreshBattleAttributeModifier(pPacket) -> None:
    pNotify = pPacket

    CNtlSLEventGenerator.CharRefreshBattleAttributeModifier( pNotify.hSubject, pNotify.fHonestOffenceModifier, pNotify.fHonestDefenceModifier, pNotify.fStrangeOffenceModifier, pNotify.fStrangeDefenceModifier, pNotify.fWildOffenceModifier, pNotify.fWildDefenceModifier, pNotify.fEleganceOffenceModifier, pNotify.fEleganceDefenceModifier, pNotify.fFunnyOffenceModifier, pNotify.fFunnyDefenceModifier )

def PacketHandler_GUCharRankPointResetNfy(pPacket) -> None:
    #sGU_CHAR_RANKPOINT_RESET_NFY* pNotify = (sGU_CHAR_RANKPOINT_RESET_NFY*)pPacket;

    CNtlSLEventGenerator.CharRankPointResetNfy()

def PacketHandler_GUNetMarbleMemberShipNfy(pPacket) -> None:
    #sGU_NETMARBLEMEMBERIP_NFY* pMsg = (sGU_NETMARBLEMEMBERIP_NFY*)pPacket;

    CDboEventGenerator.NetMarbleMemberShipNfy()

def PacketHandler_GUInventoryCapsuleUnlockNfy(pPacket) -> None:
    #sGU_INVENTORY_CAPSULE_UNLOCK_NFY* pNotify = (sGU_INVENTORY_CAPSULE_UNLOCK_NFY*)pPacket;

    CDboEventGenerator.CapsuleLockItem( False, PLACE_BAG, 0 )

def PacketHandler_GUShopNetPyItemStartRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_SHOP_NETPYITEM_START_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_NETPYITEM_START_RES"), True )
        return

    # Event
    CDboEventGenerator.NetPyShopEvent( eNETPYSHOP_EVENT_START, pResult.byType )

def PacketHandler_GUShopNetPyItemBuyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_SHOP_NETPYITEM_BUY_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_NETPYITEM_BUY_RES"), True )
        return

    # Event
    CDboEventGenerator.NetPyShopEvent( eNETPYSHOP_EVENT_BUY_SUCCESS, INVALID_SERIAL_ID )

def PacketHandler_GUGiftShopStartRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_GIFT_SHOP_START_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_GIFT_SHOP_START_RES"), True )
        return

    Logic_SetWaguPoint(pResult.dwGiftPoint)

    # Event
    CDboEventGenerator.GiftShopEvent( eGIFTSHOP_EVENT_WP_UPDATED, INVALID_SERIAL_ID )

def PacketHandler_GUGiftShopBuyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_GIFT_SHOP_BUY_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_GIFT_SHOP_BUY_RES"), True )
        return

    Logic_SetWaguPoint(pResult.dwGiftPoint)

    # Event
    CDboEventGenerator.GiftShopEvent( eGIFTSHOP_EVENT_BUY_SUCCESS, INVALID_SERIAL_ID )

def PacketHandler_GUDynamicFieldCountNfy(pPacket) -> None:
    pResult = pPacket

    CDboEventGenerator.DynamicFieldCount(pResult.dwCurCount, pResult.dwMaxCount, pResult.nEventTime, pResult.byBossCount)

def PacketHandler_GUDynamicFieldSystemBossPositionRes(pPacket) -> None:
    pResult = pPacket

    CDboEventGenerator.DynamicFieldBossPosition(pResult.byBossCount, pResult.aDynamicFieldBossInfo)

def PacketHandler_GUShopNetPyItemEndRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_SHOP_NETPYITEM_END_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_SHOP_NETPYITEM_END_RES"), True )
        return

    # Event
    CDboEventGenerator.NetPyShopEvent( eNETPYSHOP_EVENT_END, INVALID_SERIAL_ID )

def PacketHandler_GUDurationItemBuyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_DURATION_ITEM_BUY_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_DURATION_ITEM_BUY_RES"), True )
        return
    #/ TBLIDX merchantTblidx, BYTE byPos;

def PacketHandler_GUDurationRenewRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_DURATION_RENEW_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_DURATION_RENEW_RES"), True )
        return

def PacketHandler_GUCashItemHLShopStartRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CASHITEM_HLSHOP_START_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CASHITEM_HLSHOP_START_RES"), True)
        return

    # Event
    CDboEventGenerator.HLShopEvent(eHLSHOP_EVENT_START, pResult.dwRemainAmount)

def PacketHandler_GUCashItemHLShopEndRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CASHITEM_HLSHOP_END_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CASHITEM_HLSHOP_END_RES"), True)
        return

    # Event
    CDboEventGenerator.HLShopEvent(eHLSHOP_EVENT_END, 0)

def PacketHandler_GUCashItemHLShopRefreshRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CASHITEM_HLSHOP_REFRESH_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CASHITEM_HLSHOP_REFRESH_RES"), True)
        return

    # Event
    CDboEventGenerator.HLShopEvent(eHLSHOP_EVENT_REFRESH, pResult.dwRemainAmount)

def PacketHandler_GUCashItemInfoRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CASHITEM_INFO_RES"), True)
        return

    # Event
    CDboEventGenerator.HLShopEventItemInfoRes()

def PacketHandler_GUCashItemInfo(pPacket) -> None:
    pResult = pPacket

    # Event
    CDboEventGenerator.HLShopEventItemInfo(pResult.byCount, pResult.aInfo)

def PacketHandler_GUCashItemMoveRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CASHITEM_MOVE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CASHITEM_MOVE_RES"), True )
        return

    GetAlarmManager().AlarmMessage("DST_YARDRAT_MOVE_SUCCESS")

    # Event
    CDboEventGenerator.HLShopEventItemMoveRes(pResult.qwProductId)

def PacketHandler_GUCashItemUseRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CASHITEM_USE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CASHITEM_USE_RES"), True)
        return

    GetAlarmManager().AlarmMessage("DST_YARDRAT_USE_SUCCESS")

    # Event
    CDboEventGenerator.HLShopEventItemUseRes(pResult.qwProductId)

def PacketHandler_GUCashItemAddNfy(pPacket) -> None:
    pResult = pPacket

    # Event
    CDboEventGenerator.HLShopEventItemAddNfy(pResult.sInfo)

def PacketHandler_GUCashItemDelNfy(pPacket) -> None:
    pResult = pPacket

    # Event
    CDboEventGenerator.HLShopEventItemDelNfy(pResult.qwProductId)

def PacketHandler_GUCashItemBuyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CASHITEM_BUY_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CASHITEM_BUY_RES"), True)
        return

    GetAlarmManager().AlarmMessage("DST_HLS_ITEM_BUY_SUCCESS")

    # Event
    CDboEventGenerator.HLShopEventItemBuyRes(pResult.dwRemainAmount)

def PacketHandler_GUCashItemSendGiftRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CASHITEM_SEND_GIFT_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CASHITEM_SEND_GIFT_RES"), True)
        return

    GetAlarmManager().AlarmMessage("DST_HLS_ITEM_GIFT_SUCCESS")

    # Event
    CDboEventGenerator.HLShopEventItemGiftRes(pResult.dwRemainAmount)

def PacketHandler_GUCashItemRecvGiftNfy(pPacket) -> None:
    pResult = pPacket

    # Event
    CDboEventGenerator.HLShopEventItemAddNfy(pResult.sInfo)

    # Event
    CNtlSLEventGenerator.PopoNotify(GetDisplayStringManager().GetString("DST_SIDEICON_HINT_GIFT_TITLE"), GetDisplayStringManager().GetString("DST_SIDEICON_HINT_GIFT_TEXT"), True, 5.0)

def Packethandler_GUQuickSlotDelNfy(pPacket) -> None:
    pNotify = pPacket

    # peessi: With regard to the skill deletion in the tutorial, the packet will be flushed before the GUI is loaded, before the avatar is created.
    # Here we add the logic to change the value of AvatarInfo in case.

    if not GetNtlSLGlobal().GetSobAvatar():
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

        if not pAvatarInfo.bySetQuickSlotInfo:
            return

        for i in range(0, pAvatarInfo.byQuickSlotInfoCount):
            if pAvatarInfo.sQuickSlotInfo[i].bySlot == pNotify.bySlotID:
                pAvatarInfo.sQuickSlotInfo[i].bySlot = INVALID_BYTE
    else:
        CDboEventGenerator.QuickSlotDelNfy(pNotify.bySlotID)

def PacketHandler_GUCharUpdateLPStatusNfy(pPacket) -> None:
    pNfy = pPacket

    CNtlSLEventGenerator.SobUpdateLPStatusNfy(pNfy.handle, pNfy.bEmergency)

def PacketHandler_GUCharUpdateMaxLP(pPacket) -> None:
    {/*
pNfy = pPacket

pParty = CNtlParty(GetNtlSLGlobal().GetSobAvatar().GetParty())
if pParty.IsMember(pUpdateLp.handle):
    # 나의 파티원이라면 업데이트
    CNtlSLEventGenerator.PartyUpdate(PMT_LP, pNfy.hSubject, pUpdateLp.wCurLP, pUpdateLp.wMaxLP)

pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pUpdateLp.handle) )
if pActor == None:
    return

# LP Sync
pAnimSyncManager = GetNtlSobManager().GetAnimSyncManager()

if pAnimSyncManager.IsExistTarget(pActor.GetSerialID()):
    pAnimSyncManager.SetFinialServerSyncUnit(pActor.GetSerialID(), pUpdateLp.dwLpEpEventId, pUpdateLp.wCurLP, pUpdateLp.wMaxLP)
else:
    Logic_SetLp(pActor, pUpdateLp.wCurLP, pUpdateLp.wMaxLP)
*/

def PacketHandler_GUCharUpdateMaxEP(pPacket) -> None:
    pass  # TODO(snake): port the rest of this
    #sGU_UPDATE_CHAR_MAX_EP* pNfy = (sGU_UPDATE_CHAR_MAX_EP*)pPacket;

def PacketHandler_GUCharUpdateMaxRP(pPacket) -> None:
    {/*
pNfy = pPacket

pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pNfy.hSubject) )
if not pActor:
    return

pSobListAttr = CNtlSobLifeAttr( pActor.GetSobAttr() )

def UpdateRP(self, wMaxRp): ...
Logic_SetRp(pActor, pSobListAttr.GetRp(), pNfy.wMaxRp);*/

def PacketHandler_GUCharUpdateAP(pPacket) -> None:
    pRes = pPacket

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    Logic_SetAp(pSobAvatar, pRes.curAP, pRes.maxAP)

def PacketHandler_GUCharSkyDungeonLimitCountNfy(pPacket) -> None:
    pNfy = pPacket

    if GetNtlSLGlobal().GetSobAvatar() == None:
        return

    GetAlarmManager().FormattedAlarmMessage("DST_SKY_DUNGEON_ENTER_LIMIT", False, None, pNfy.byRemainCount)

def PacketHandler_GSAvatarCharTitleInfo(pPacket) -> None:
    # Receive chartitle information when loading avatar
    pResult = pPacket

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pTitleIndexFlag = pAvatarInfo.abyTitleIndexFlag

    memcpy(pTitleIndexFlag, pResult.TitleIndexFlag, NTL_MAX_CHAR_TITLE_COUNT_IN_FLAG)

def PacketHandler_GSAvatarCharTitleSelectRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_CHARTITLE_SELECT_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_CHARTITLE_SELECT_RES"))
        return

    CDboEventGenerator.CharTitleSelectRes(pResult.tblIndex)

def PacketHandler_GSAvatarCharTitleAdd(pPacket) -> None:
    pResult = pPacket

    CDboEventGenerator.CharTitleUpdate(pResult.tblIndex, False)

def PacketHandler_GSAvatarCharTitleDel(pPacket) -> None:
    pResult = pPacket

    CDboEventGenerator.CharTitleUpdate(pResult.tblIndex, True)

def PacketHandler_GSAvatarCharTitleSelectNfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.EventSobCharTitleSelectNfy(pResult.handle, pResult.charTitle)

# Mascot
class Anonymous:  # namespace (namespaces are just classes if you squint)
    def MascotFailMessage(wResultCode, pcDefault) -> None:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(wResultCode, pcDefault), True)

    def PlayAvatarMascotAction(uiAnimKey) -> None:
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if pAvatar:
            pAvatar.PlayMascotAction(uiAnimKey)

    # emotion packets carry the owner, the mascot is a client object of the owner
    def PlayMascotEmotion(hOwner, byEmotion, skillTblidx) -> None:
        pSobObj = GetNtlSobManager().GetSobObject(hOwner)
        if pSobObj == None:
            return

        if pSobObj.GetClassID() != SLCLASS_PLAYER and pSobObj.GetClassID() != SLCLASS_AVATAR:
            return

        hMascot = CNtlSobPlayer(pSobObj).GetMascotSerial()
        if hMascot == INVALID_SERIAL_ID:
            return

        CNtlSLEventGenerator.SobMascotEmotion(hMascot, byEmotion, skillTblidx)

    def MascotSkillChanged(wResultCode, byMascotIndex, bySlot, skillTblidx, pcSuccessMsg) -> None:
        if wResultCode != GAME_SUCCESS:
            MascotFailMessage(wResultCode, "DST_MASCOTEX_SKILL_FAIL")
            CDboEventGenerator.MascotUpdate(byMascotIndex, MASCOT_UPDATE_SKILL, bySlot, False)
            return

        pData = GetNtlSLGlobal().GetAvatarMascotInfo().Find(byMascotIndex)
        if pData == None or bySlot >= DBO_MASCOT_MAX_SKILL_COUNT:
            return

        pData.skillTblidx[bySlot] = skillTblidx

        if pcSuccessMsg:
            GetAlarmManager().AlarmMessage(pcSuccessMsg)

        PlayAvatarMascotAction(SOC_HAPPY)

        CDboEventGenerator.MascotUpdate(byMascotIndex, MASCOT_UPDATE_SKILL, bySlot)

def PacketHandler_GSMascotExRegisterNfy(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetAvatarMascotInfo().Add(pResult.mascotdata)

    CDboEventGenerator.MascotRegister(pResult.mascotdata)

def PacketHandler_GSMascotExSummonRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_SUMMON_EX_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        MascotFailMessage(pResult.wResultCode, "GU_MASCOT_SUMMON_EX_RES")
        return

    # the world model is created by GU_UPDATE_MASCOT_SUMMON, which every player in range receives
    GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex = pResult.byIndex

    CDboEventGenerator.MascotSummonRes(pResult.byIndex)

def PacketHandler_GSMascotExUnSummonRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_UNSUMMON_EX_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        MascotFailMessage(pResult.wResultCode, "GU_MASCOT_UNSUMMON_EX_RES")
        return

    GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex = INVALID_BYTE

    CDboEventGenerator.MascotUnSummonRes(pResult.byIndex)

def PacketHandler_GSUpdateMascotSummon(pPacket) -> None:
    pResult = pPacket

    pSobObj = GetNtlSobManager().GetSobObject(pResult.handle)
    if pSobObj == None:
        return

    if pSobObj.GetClassID() != SLCLASS_PLAYER and pSobObj.GetClassID() != SLCLASS_AVATAR:
        return

    # INVALID_TBLIDX unsummons
    CNtlSobPlayer(pSobObj).SetMascotTblidx(pResult.tblidx, True)

def PacketHandler_GSMascotExDeleteRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_DELETE_EX_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        MascotFailMessage(pResult.wResultCode, "GU_MASCOT_DELETE_EX_RES")
        return

    GetNtlSLGlobal().GetAvatarMascotInfo().Remove(pResult.byIndex)

    CDboEventGenerator.DeleteMascotRes(pResult.byIndex)

def PacketHandler_GSMascotChangeVP(pPacket) -> None:
    pResult = pPacket

    pData = GetNtlSLGlobal().GetAvatarMascotInfo().GetSummoned()
    if pData == None:
        return

    pData.dwCurVP = pResult.dwCurVP

    CDboEventGenerator.MascotUpdate(pData.byIndex, MASCOT_UPDATE_VP)

def PacketHandler_GSMascotChangeExp(pPacket) -> None:
    pResult = pPacket

    pData = GetNtlSLGlobal().GetAvatarMascotInfo().GetSummoned()
    if pData == None:
        return

    pData.dwCurExp = pResult.dwCurExp

    CDboEventGenerator.MascotUpdate(pData.byIndex, MASCOT_UPDATE_EXP)

def PacketHandler_GSMascotSkillRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_SKILL_RES)

    pResult = pPacket

    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    pData = pInfo.GetSummoned()

    if pResult.wResultCode != GAME_SUCCESS:
        if pResult.wResultCode == MASCOT_NOT_ENOUGH_SP:
            GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_VPLACK")
            PlayAvatarMascotAction(SOC_SAD)
        else:
            MascotFailMessage(pResult.wResultCode, "DST_MASCOTEX_SKILL_FAIL")
            PlayAvatarMascotAction(SOC_CONFUSION)
        return

    if pData == None:
        return

    pData.dwCurVP = pResult.dwNewCurVP

    # the cast animation comes with GU_MASCOT_EX_EMOTION_NFY, which every player around receives
    pSkillTbl = Logic_GetMascotSkillTbl(pResult.bySkillSlot)
    if pSkillTbl:
        pInfo.StartSkillCoolTime(pData.byIndex, pResult.bySkillSlot, pSkillTbl.dwCoolTimeInMilliSecs)

    CDboEventGenerator.MascotUpdate(pData.byIndex, MASCOT_UPDATE_SKILL_USE, pResult.bySkillSlot)
    CDboEventGenerator.MascotUpdate(pData.byIndex, MASCOT_UPDATE_VP)

    Logic_MascotSkillSuccess(pResult.bySkillSlot)

def PacketHandler_GSMascotSkillAddRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_SKILL_ADD_RES)

    pResult = pPacket
    MascotSkillChanged(pResult.wResultCode, pResult.byMascotIndex, pResult.bySlot, pResult.skillTblidx, None)

def PacketHandler_GSMascotSkillUpdateRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_SKILL_UPDATE_RES)

    pResult = pPacket
    MascotSkillChanged(pResult.wResultCode, pResult.byMascotIndex, pResult.bySlot, pResult.skillTblidx, None)

def PacketHandler_GSMascotSkillUpgradeRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_SKILL_UPGRADE_RES)

    pResult = pPacket

    if pResult.wResultCode == GAME_SKILL_TOO_HIGH_LEVEL_TO_TRAIN:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLGRADEUP_MAX")
        return

    MascotSkillChanged(pResult.wResultCode, pResult.byMascotIndex, pResult.bySlot, pResult.skillTblidx, "DST_MASCOTEX_SKILLGRADEUP_SUCESS")

def PacketHandler_GSMascotFusionRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_FUSION_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        MascotFailMessage(pResult.wResultCode, "GU_MASCOT_FUSION_RES")

        # stops the fusion animation, nothing was consumed
        CDboEventGenerator.MascotUpdate(INVALID_BYTE, MASCOT_UPDATE_FUSION, INVALID_BYTE, False)
        return

    sResult: "SMascotFusionResult" = None
    sResult.byMascotIndex = pResult.byMascotIndex
    sResult.byOfferingIndex = pResult.byOfferingMascotIndex
    sResult.bSuccess = pResult.bIsSuccess
    sResult.nextMascotTblidx = pResult.nextMascotTblidx
    sResult.byNewRank = pResult.byNewRank
    sResult.dwMaxVP = pResult.dwMaxVP

    # the mascot list changes only once the fusion window has played its animation
    pFusion = CMascotFusion(GetDialogManager().GetDialog(DIALOG_MASCOT_FUSION))
    if pFusion and pFusion.IsFusing():
        pFusion.SetFusionResult(sResult)
    else:
        Logic_ApplyMascotFusion(sResult)

def PacketHandler_GSMascotAutoLootingRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        MascotFailMessage(pResult.wResultCode, "GU_MASCOT_AUTO_LOOTING_RES")

def PacketHandler_GSMascotRemoteShopSellRes(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        MascotFailMessage(pResult.wResultCode, "GU_MASCOT_REMOTE_SHOP_SELL_RES")
        return

    GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_REMOTE_SELL_FINISH")
    GetDialogManager().CloseDialog(DIALOG_MASCOT_REMOTE_SELL)

def PacketHandler_GSMascotSealSetRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_SEAL_SET_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        MascotFailMessage(pResult.wResultCode, "GU_MASCOT_SEAL_SET_RES")
        return

    # the sealed mascot item and the seal kit stack arrive as regular item packets
    GetNtlSLGlobal().GetAvatarMascotInfo().Remove(pResult.byMascotPos)

    CDboEventGenerator.DeleteMascotRes(pResult.byMascotPos)
    CDboEventGenerator.MascotUpdate(pResult.byMascotPos, MASCOT_UPDATE_SEAL)

def PacketHandler_GSMascotSealClearRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_MASCOT_SEAL_CLEAR_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        MascotFailMessage(pResult.wResultCode, "GU_MASCOT_SEAL_CLEAR_RES")
        return

    # the sealed mascot item is removed by GU_ITEM_DELETE, the mascot it held is back in the mascot list
    GetNtlSLGlobal().GetAvatarMascotInfo().Add(pResult.sMascotData)

    CDboEventGenerator.MascotRegister(pResult.sMascotData)

def PacketHandler_GSMascotEmotionNfy(pPacket) -> None:
    pResult = pPacket

    PlayMascotEmotion(pResult.handle, pResult.byEmotionType, INVALID_TBLIDX)

def PacketHandler_GSMascotExEmotionNfy(pPacket) -> None:
    pResult = pPacket

    PlayMascotEmotion(pResult.handle, pResult.byEmotionType, pResult.tblidx)
