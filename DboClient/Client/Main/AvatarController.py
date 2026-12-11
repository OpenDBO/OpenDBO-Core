# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/AvatarController.py

Python module, lovingly hand-ported from `DboClient/Client/Main/AvatarController.cpp` (2532 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from AvatarController import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)

# core
from NtlSysEvent import *  # noqa: F403 (it is fine)
from NtlEventQueue import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)

# gui
from gui_renderer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlDNController import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

# simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSobHTBSkill import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)
from NtlFSMUtil import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSobVehicle import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DumpCommand import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)

from NtlPLObject.h__..Test_占쏙옙占쏙옙_占쏙옙占쏙옙_占쏙옙占쏙옙_by_HoDong_ import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator.h..Test_占쏙옙占쏙옙_占쏙옙占쏙옙_占쏙옙占쏙옙_by_Peessi_ import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

from TBGui import *  # noqa: F403 (it is fine)
from TBTournamentGui import *  # noqa: F403 (it is fine)

from NtlPlWorldEntity import *  # noqa: F403 (it is fine)

SOUND_SL_GROUND_PICKING = ["Effect\\GENERAL_Picking_Ground.wav",
"Effect\\GENERAL_Picking_Ground-01.wav",
"Effect\\GENERAL_Picking_Ground-02.wav",
"Effect\\GENERAL_Picking_Ground-03.wav"}


NTL_ZOOM_INOUT_SENSITIVITY = 0.03
NTL_MOUSE_YAW_SENSITIVITY = 0.4 // tw
NTL_MOUSE_PITCH_SENSITIVITY = 0.2 // tw
NTL_HEADING_UPDATE_TIME = 5.0
NTL_HEADING_DELTA_TIME = 0.3
NTL_HEADING_DELTA_ANGLE = 10.0
NTL_MAX_HEADING_ANGLE_X = 45.0 // tw

KEY_LOOTING_TIME = 0.1

PICK_FOCUS_TIME = 0.1

def __init__(self):
    m_bHideMouse = False
    m_bLButtonMoveFlag = False
    m_bRButtonMoveFlag = False
    m_bChangeHeadingFlag = False
    m_bSkipMouseWheel = False
    m_bAutoRunKeyboardChangeHeading = False
    m_fChangeHeadingUpdateTime = 0.0
    m_fChangeHeadingDeltaTime = 0.0

    m_fPickTime = 0.0

    m_bMouseAutoRun = False
    m_fChangeHeadingDeltaAngleY = 0.0

    m_fChangeHeadingDeltaAngleX = 0.0

    m_hFocusSerialId = INVALID_SERIAL_ID

    m_iDeltaLButtonMouseX = 0
    m_iDeltaLButtonMouseY = 0
    m_iDeltaRButtonMouseX = 0
    m_iDeltaRButtonMouseY = 0

    m_fMoveMarkTime = 0.0
    m_pMoveMark = None
    m_bAutoRun = False

    m_eRotFlag = CAMERA_ROTATE_FLAG_NONE

    m_fKeyLootingTime = 0.0


    m_bLButtonDownFlag = False
    m_bRButtonDownFlag = False

    sm_cameraMoveCount = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    m_handleMouseWheel = CInputHandler.GetInstance().LinkMouseWheel(self, CAvatarController.MouseWheelHandler)
    m_handleMouseDown = CInputHandler.GetInstance().LinkMouseDown(self, CAvatarController.MouseDownHandler)
    m_handleMouseUp = CInputHandler.GetInstance().LinkMouseUp(self, CAvatarController.MouseUpHandler)
    m_handleMouseMove = CInputHandler.GetInstance().LinkMouseMove(self, CAvatarController.MouseMoveHandler)
    m_handleKeyDown = CInputHandler.GetInstance().LinkKeyDown(self, CAvatarController.KeyboardDownHandler)
    m_handleKeyUp = CInputHandler.GetInstance().LinkKeyUp(self, CAvatarController.KeyboardUpHandler)
    m_handleRestoreHandler = CNtlDeviceRestoreHandler.GetInstance().LinkDeviceRestore(self, CAvatarController.RestoreHandler)

    GetInputActionMap().LinkKeyboardMove(self, CAvatarController.ActionMapKeyboardMove)
    GetInputActionMap().LinkKeyboardDashMove(self, CAvatarController.ActionMapKeyboardDashMove)
    GetInputActionMap().LinkAutoRun(self, CAvatarController.ActionAutoRun)
    GetInputActionMap().LinkAvatarSelect(self, CAvatarController.ActionAvatarSelect)
    GetInputActionMap().LinkJump(self, CAvatarController.ActionJump)
    GetInputActionMap().LinkAirUp(self, CAvatarController.ActionMapAirUp)
    GetInputActionMap().LinkAirDown(self, CAvatarController.ActionMapAirDown)
    GetInputActionMap().LinkCharging(self, CAvatarController.ActionCharging)
    GetInputActionMap().LinkBlocking(self, CAvatarController.ActionBlocking)
    GetInputActionMap().LinkSitAndStand(self, CAvatarController.ActionSitAndStand)
    GetInputActionMap().LinkLooting(self, CAvatarController.ActionLooting)
    GetInputActionMap().LinkAutoTarget(self, CAvatarController.ActionAutoTarget)
    GetInputActionMap().LinkAutoAttack(self, CAvatarController.ActionAutoAttack)
    GetInputActionMap().LinkAutoFollow(self, CAvatarController.ActionAutoFollow)
    GetInputActionMap().LinkPartySelect(self, CAvatarController.ActionPartySelect)
    GetInputActionMap().LinkScouterUse(self, CAvatarController.ActionScouterUse)
    GetInputActionMap().LinkTargetMarking(self, CAvatarController.ActionPartyShareTargetMarking)
    GetInputActionMap().LinkTargetSelecting(self, CAvatarController.ActionPartyShareTargetSelect)
    GetInputActionMap().LinkPartyAutoSelect(self, CAvatarController.ActionPartyAutoSelect)

    LinkMsg(g_EventQueueProcessFilter)
    LinkMsg(g_EventCameraShake)
    LinkMsg(g_EventSobDelete)
    LinkMsg(g_EventSobPickWorldItem)
    LinkMsg(g_EventIconPopupResult)
    LinkMsg(g_EventWorldChange)
    LinkMsg(g_EventHTBRPStock)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventActionFuncBasicAttack)
    LinkMsg(g_EventActionFuncAssist)
    LinkMsg(g_EventActionFuncGetItem)
    LinkMsg(g_EventActionFuncSitAndStand)

    #test
    LinkMsg(g_EventSCS)

    m_uiCurMoveFlags = 0
    m_bAutoRun = False

    # camera zoom min and max setting
    # disable by daneos
    # if(Logic_IsDevUser())
    # {
    # SDevMasterInfo *pDevMasterInfo = API_GetSLDevMasterInformation();
    # GetNtlGameCameraManager()->SetMinDist(pDevMasterInfo->fCameraZoomMin);
    # GetNtlGameCameraManager()->SetMaxDist(pDevMasterInfo->fCameraZoomMax);
    # GetNtlGameCameraManager()->SetFov(pDevMasterInfo->fCameraFov);
    # GetNtlDTCinematicManager()->SetFov(pDevMasterInfo->fCameraFov);
    # }

    return True

def Destroy(self) -> None:
    CInputHandler.GetInstance().UnLinkMouseWheel(m_handleMouseWheel)
    CInputHandler.GetInstance().UnLinkMouseDown(m_handleMouseDown)
    CInputHandler.GetInstance().UnLinkMouseUp(m_handleMouseUp)
    CInputHandler.GetInstance().UnLinkMouseMove(m_handleMouseMove)

    CInputHandler.GetInstance().UnLinkKeyDown(m_handleKeyDown)
    CInputHandler.GetInstance().UnLinkKeyUp(m_handleKeyUp)

    GetInputActionMap().UnLinkKeyboardMove()
    GetInputActionMap().UnLinkKeyboardDashMove()
    GetInputActionMap().UnLinkAvatarSelect()
    GetInputActionMap().UnLinkJump()
    GetInputActionMap().UnLinkAirUp()
    GetInputActionMap().UnLinkAirDown()
    GetInputActionMap().UnLinkCharging()
    GetInputActionMap().UnLinkBlocking()
    GetInputActionMap().UnLinkSitAndStand()
    GetInputActionMap().UnLinkLooting()
    GetInputActionMap().UnLinkAutoTarget()
    GetInputActionMap().UnLinkAutoAttack()
    GetInputActionMap().UnLinkAutoFollow()
    GetInputActionMap().UnLinkPartySelect()
    GetInputActionMap().UnLinkScouterUse()
    GetInputActionMap().UnLinkTargetMarking()
    GetInputActionMap().UnLinkTargetSelecting()
    GetInputActionMap().UnLinkPartyAutoSelect()

    CNtlDeviceRestoreHandler.GetInstance().UnLinkDeviceRestore(m_handleRestoreHandler)

    UnLinkMsg(g_EventQueueProcessFilter)
    UnLinkMsg(g_EventCameraShake)
    UnLinkMsg(g_EventSobDelete)
    UnLinkMsg(g_EventSobPickWorldItem)
    UnLinkMsg(g_EventIconPopupResult)
    UnLinkMsg(g_EventWorldChange)
    UnLinkMsg(g_EventHTBRPStock)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventActionFuncBasicAttack)
    UnLinkMsg(g_EventActionFuncAssist)
    UnLinkMsg(g_EventActionFuncGetItem)
    UnLinkMsg(g_EventActionFuncSitAndStand)

    #test
    UnLinkMsg(g_EventSCS)

    # move mark占쏙옙 占쏙옙占쏙옙占싼댐옙.
    DeleteMoveMark()

def Update(self, fElapsed) -> None:
    # update move mark
    UpdateMoveMark(fElapsed)

    # update change heading
    UpdateChangeHeading(fElapsed)

    CalcCameraRotateToCharBack()  # decide wether to move cam to char-back or not

    # Update Mouse
    UpdateMouse(fElapsed)

    UpdateAutoRun(fElapsed)

    UpdateCameraRotateToCharBack(fElapsed)  # move cam to char back

    GetNtlGameCameraManager().Update(fElapsed)

    m_fKeyLootingTime += fElapsed

    UpdatePickFocus(fElapsed)

    Logic_UpdateSkillResTimeOut(fElapsed)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventQueueProcessFilter:
        if m_uiCurMoveFlags == NTL_MOVE_NONE:
            EventQueueCurrentProcessFilterMsg(g_EventKeyboardMove)
    elif pMsg.Id == g_EventSobDelete:
        pData = pMsg.pData
        if pData.hSerialId == Logic_GetAvatarTargetHandle():
            Logic_SobTarget(INVALID_SERIAL_ID, INVALID_BYTE)
    elif pMsg.Id == g_EventSobPickWorldItem:
        pData = pMsg.pData

        Logic_WorldItemLooting( GetNtlSobManager().GetSobObject( pData.hSerialId ) )
    elif pMsg.Id == g_EventIconPopupResult:
        pData = pMsg.pData

        if pData.nWorkId == PMW_FOLLOW:
            ActionAutoFollow()
    elif pMsg.Id == g_EventWorldChange:
        TeleportReset()
    elif pMsg.Id == g_EventHTBRPStock:
        m_bHTBRPStock = True
    elif pMsg.Id == g_EventDialog:
        pEvent = SDboEventDialog( pMsg.pData )

        if pEvent.iType == DIALOGEVENT_SKIP_MOUSE_WHEEL:
            if pEvent.iSrcDialog == DIALOG_CHAT:
                m_bSkipMouseWheel = True
    elif pMsg.Id == g_EventActionFuncBasicAttack:
        # by daneos..
        #CNtlSobActor* pTargetActor = (CNtlSobActor*)GetNtlSobManager()->GetSobObject(GetNtlSLGlobal()->GetSobAvatar()->GetTargetID());
        #if(!pTargetActor || pTargetActor->GetClassID() != SLCLASS_MONSTER)  // Only available for monster
        #    return;

        ActionAutoAttack()
    elif pMsg.Id == g_EventActionFuncAssist:
        # by daneos.
        #CNtlSobActor* pTargetActor = (CNtlSobActor*)GetNtlSobManager()->GetSobObject(GetNtlSLGlobal()->GetSobAvatar()->GetTargetID());
        #if(!pTargetActor || pTargetActor->GetClassID() != SLCLASS_PLAYER)   // Available only for players
        #    return;
        #ActionAutoAttack();

        ActionAutoTarget()
    elif pMsg.Id == g_EventActionFuncGetItem:
        ActionLooting()
    elif pMsg.Id == g_EventActionFuncSitAndStand:
        ActionSitAndStand(1)
    elif pMsg.Id == g_EventSCS:
        GetAlarmManager().AlarmMessage( L"It is an auto care system !!" ,CAlarmManager.ALARM_ACTION_NOTIFY)

def ConvertStraightMoveFlags(self, uiMoveFlags) -> "RwUInt8":
    if uiMoveFlags == NTL_MOVE_NONE:
        return NTL_MOVE_NONE
    elif uiMoveFlags == NTL_MOVE_B or uiMoveFlags == NTL_MOVE_B_TURN_L or uiMoveFlags == NTL_MOVE_B_TURN_R:
        return NTL_MOVE_B
    elif uiMoveFlags == NTL_MOVE_L or uiMoveFlags == NTL_MOVE_TURN_L or uiMoveFlags == NTL_MOVE_L_TURN_R or uiMoveFlags == NTL_MOVE_L_TURN_L:
        return NTL_MOVE_L
    elif uiMoveFlags == NTL_MOVE_R or uiMoveFlags == NTL_MOVE_TURN_R or uiMoveFlags == NTL_MOVE_R_TURN_R or uiMoveFlags == NTL_MOVE_R_TURN_L:
        return NTL_MOVE_R

    return NTL_MOVE_F

def CalcAvatarStraightRotate(self, uiMoveFlags) -> "RwReal":
    fYaw = GetNtlGameCameraManager().GetYaw()

    if uiMoveFlags == NTL_MOVE_F_TURN_L:
        fYaw += 45.0
    elif uiMoveFlags == NTL_MOVE_F_TURN_R:
        fYaw -= 45.0
    elif uiMoveFlags == NTL_MOVE_B_TURN_L:
        fYaw -= 45.0
    elif uiMoveFlags == NTL_MOVE_B_TURN_R:
        fYaw += 45.0

    return fYaw


def CalcCameraRotateSensitivity(self, iPosX, iPosY, iMouseDeltaX, iMouseDeltaY) -> None:
    fDeltaYaw = (iMouseDeltaX * NTL_MOUSE_YAW_SENSITIVITY)
    fDeltaPitch = (iMouseDeltaY * NTL_MOUSE_PITCH_SENSITIVITY)

    GetNtlGameCameraManager().AddYaw(fDeltaYaw)
    GetNtlGameCameraManager().AddPitch(-fDeltaPitch)

def TeleportReset(self) -> None:
    m_uiCurMoveFlags = NTL_MOVE_NONE
    m_bLButtonMoveFlag = False
    m_bRButtonMoveFlag = False
    m_bChangeHeadingFlag = False
    m_bAutoRunKeyboardChangeHeading = False
    m_fChangeHeadingUpdateTime = 0.0
    m_fChangeHeadingDeltaTime = 0.0
    m_fChangeHeadingDeltaAngleY = 0.0
    m_fChangeHeadingDeltaAngleX = 0.0

    m_bMouseAutoRun = False

    m_iDeltaLButtonMouseX = 0
    m_iDeltaLButtonMouseY = 0
    m_iDeltaRButtonMouseX = 0
    m_iDeltaRButtonMouseY = 0

    m_fMoveMarkTime = 0.0
    m_bAutoRun = False

    m_eRotFlag = CAMERA_ROTATE_FLAG_NONE

    m_fKeyLootingTime = 0.0


def PickPLWorld(self, sPickInfo) -> None:
    #m_uiCurMoveFlags = NTL_MOVE_F;// not sure

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_WORLD):
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    #	if (Logic_GetActorStateId(pSobAvatar) != NTL_FSMSID_FIGHTING_POSE)
    if True:  # scoped block (python does not have those, so here is an if)
        if pSobAvatar.CanMove():
            SetAutoRun(False)

            CNtlSLEventGenerator.TerrainClick(sPickInfo.vPickPos)

            hTargetSerialId = Logic_GetAvatarTargetHandle()
            if hTargetSerialId != INVALID_SERIAL_ID:
                CNtlSLEventGenerator.SobAttackMarkRelease(hTargetSerialId)

            #Every time I shoot a Mark, I create it. Performance is expected to decline
            CreateMoveMark(sPickInfo.vPickPos)

def PickPLObject(self, sPickInfo, someEnum, nXPos, nYPos) -> None:
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_OBJECT):
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return

    if Logic_IsDirectMode(pSobAvatar):
        return

    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_TARGETING ):
        return

    actorStateId = Logic_GetActorStateId(pSobAvatar)
    if actorStateId == NTL_FSMSID_FAINTING or actorStateId == NTL_FSMSID_DIE:
        return

    pEntity = sPickInfo.pPLEntity
    if pEntity == None:
        return

    hTarget = pEntity.GetSerialID()

    pPickActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hTarget) )
    if pPickActor == None:
        return

    if pPickActor.GetClassID() == SLCLASS_VEHICLE:
        hTarget = pPickActor.GetOwnerID()

    if not pPickActor.CanClick():
        return

    DeleteMoveMark()

    if someEnum == 1:  # left mouse button
        bTSSuccess = Logic_SobTarget(hTarget, INVALID_BYTE)
        if not bTSSuccess:
            return

        #sub_457840(hTarget); // to do

        # if using scouter then measure power on selecting target
        if pSobAvatar.GetOtherParam().IsScouterOn():
            CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_MEASURE_POWER_START, hTarget)
    elif someEnum == 3:  # right mouse button
        if Logic_IsEnemyTargetFromAvatarActor(hTarget):
            if GetNtlWorldConcept().IsEnableAction(E_ACTION_ATTACK) and Logic_IsVehicleDriver(pSobAvatar) == False and pPickActor.CanHurted():
                if Logic_isEnemyTargetOcclusion(hTarget):
                    GetAlarmManager().AlarmMessage("DST_SKILL_OCCLUSION_CHECK")
                else:
                    if m_uiCurMoveFlags:
                        CNtlSLEventGenerator.KeyboardMoveStop()

                    # If player is flying simply target the enemy as normal but don't try to attack.
                    if pSobAvatar.IsAirMode():
                        Logic_SobTarget(hTarget, INVALID_BYTE)
                    else:
                        CNtlSLEventGenerator.SobAttackSelect(hTarget)
        else:
            if Logic_IsCommunityActor(pPickActor):
                fCummuRange = Logic_GetCommunityRange(pPickActor)
                if Logic_CanActorCommunity(pSobAvatar, pPickActor, fCummuRange):
                    Logic_SobTarget(hTarget, DBO_MOVE_FOLLOW_INVALID)  # DONT FOLLOW

                    Logic_BeginActorCommunity(pSobAvatar, pPickActor)
                else:
                    Logic_SobTarget(hTarget, DBO_MOVE_FOLLOW_AUTO_ATTACK)  # DBO_MOVE_FOLLOW_AUTO_ATTACK = follow
            else:
                bTSSuccess = Logic_SobTarget(hTarget, INVALID_BYTE)
                if not bTSSuccess:
                    return

                # if using scouter then measure power on selecting target
                if pSobAvatar.GetOtherParam().IsScouterOn():
                    CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_MEASURE_POWER_START, hTarget)

                if pPickActor.GetClassID() == SLCLASS_PLAYER:
                    CDboEventGenerator.IconPopupShow(True, pPickActor.GetSerialID(), PLACE_SUB_TARGETUI, 0, nXPos, nYPos)
                elif pPickActor.GetClassID() == SLCLASS_VEHICLE:
                    CDboEventGenerator.IconPopupShow(True, pPickActor.GetOwnerID(), PLACE_SUB_TARGETUI, 0, nXPos, nYPos)

def PickPLObject(self, sPickInfo) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    if Logic_IsDirectMode(pAvatar):
        return

    if not Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_TARGETING):
        return

    actorStateId = Logic_GetActorStateId(pAvatar)
    if actorStateId == NTL_FSMSID_FAINTING or actorStateId == NTL_FSMSID_DIE:
        return

    pEntity = sPickInfo.pPLEntity
    if pEntity == None:
        return

    hTarget = pEntity.GetSerialID()

    pPickActor = CNtlSobActor(GetNtlSobManager().GetSobObject(hTarget))
    if pPickActor == None:
        return

    if not pPickActor.CanClick():
        return

    if hTarget != Logic_GetAvatarHandle():  # dont select ourself when cast skill on ourself.
        if pPickActor.GetClassID() == SLCLASS_VEHICLE:
            hTarget = pPickActor.GetOwnerID()

        bSelectSuccess = Logic_SobTarget(hTarget, INVALID_BYTE)
        if not bSelectSuccess:
            return

    DeleteMoveMark()

    Logic_UseProc(GetNtlSLGlobal().GetSkillSelectModeHandle(), INVALID_BYTE, hTarget, True)

def MouseUpLBtnHandler(self, pData) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    GetNtlGameCameraManager().UserCameraControlEnable(False)  # disable rotate camera

    if m_bMouseAutoRun:
        return

    m_bLButtonMoveFlag = False

    if m_bRButtonDownFlag:
        return

    # mouse click
    if pData.uiDownDeltaTime <= 300 and m_iDeltaLButtonMouseX < 20 and m_iDeltaLButtonMouseY < 20:
        if Logic_IsDirectMode(pSobAvatar):
            return

        if GetIconMoveManager().GetSrcSerial() != INVALID_SERIAL_ID:
            if GetIconMoveManager().GetSrcPlace() == PLACE_QUICKSLOT:
                CDboEventGenerator.QuickSlotDelNfy(GetIconMoveManager().GetSrcSlotIdx(), -1, True)

                return
            if GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
                Logic_ItemDropConfirmProc()
                return

        if not GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_WORLD) and not GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_OBJECT):
            return

        if Logic_IsClickDisable():
            return

        m_sPickInfo.bTerrainExclusion = False
        m_sPickInfo.bCharacterExclusion = False


        bPickWorld = GetSceneManager().PickWorld(pData.iPosX, pData.iPosY, m_sPickInfo, PICK_TERRAIN_LIMIT, PICK_OBJECT_LIMIT)

        if GetNtlSLGlobal().IsSkillSelectMode() and pData.bDblClick == False:
            PickPLObject(m_sPickInfo)

            if GetNtlSLGlobal().IsSkillSelectMode():
                CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)

            return


        if bPickWorld:
            if pData.bDblClick:
                return

            ePLType = m_sPickInfo.pPLEntity.GetClassType()
            if ePLType == PLENTITY_WORLD:
                PickPLWorld(m_sPickInfo)
                return
            elif ePLType == PLENTITY_OBJECT:
                if m_sPickInfo.pPLEntity.GetSerialID() == INVALID_SERIAL_ID:  # check if its not an object like popo stone
                    PickPLWorld(m_sPickInfo)
                    return
                else:
                    # Required so we can walk on objects like "Statue of time and Dreams"
                    pSobObj = GetNtlSobManager().GetSobObject(m_sPickInfo.pPLEntity.GetSerialID())
                    if pSobObj and (pSobObj.GetFlags() & SLFLAG_NOT_TARGETED):
                        PickPLWorld(m_sPickInfo)
                        return

            PickPLObject(m_sPickInfo, 1, 0, 0)

            if pData.uiFlags & MK_CONTROL:
                GetDboGlobal().GetGamePacketGenerator().SendPartyShareTargetReq(Logic_GetShareTargetBlankSlot(), m_sPickInfo.pPLEntity.GetSerialID())
        elif pSobAvatar.IsAirMode():
            DBO_WARNING_MESSAGE("CAvatarController::MouseUpLBtnHandler: bPickWorld == true && IsAirMode() == true")

def MouseUpRBtnHandler(self, pData) -> None:  # release right button
    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    if m_bMouseAutoRun:
        return

    m_bRButtonMoveFlag = False
    m_bChangeHeadingFlag = False  # stop change heading
    m_fChangeHeadingDeltaTime = 0.0
    GetNtlGameCameraManager().UserCameraControlEnable(False)  # disable rotate camera

    if m_eRotFlag != CAMERA_ROTATE_FLAG_NONE:
        return

    if m_bLButtonDownFlag:
        return

    if pData.uiDownDeltaTime <= 300 and m_iDeltaRButtonMouseX < 10 and m_iDeltaRButtonMouseY < 10:
        if not GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_WORLD) and not GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_OBJECT):
            return

        m_sPickInfo.bTerrainExclusion = False
        m_sPickInfo.bCharacterExclusion = False

        if not pData.bDblClick:
            bPick = GetSceneManager().PickWorld(pData.iPosX, pData.iPosY, m_sPickInfo, PICK_TERRAIN_LIMIT, PICK_OBJECT_LIMIT)
            if bPick:
                ePLType = m_sPickInfo.pPLEntity.GetClassType()
                if ePLType != PLENTITY_WORLD:
                    if ePLType == PLENTITY_OBJECT:
                        if m_sPickInfo.pPLEntity.GetSerialID() != INVALID_SERIAL_ID:
                            PickPLObject(m_sPickInfo, 3, 0, 0)
                    else:
                        PickPLObject(m_sPickInfo, 3, pData.iPosX, pData.iPosY)

def MouseMoveLBtnHandler(self, iPosX, iPosY) -> None:
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_CAMERA_CONTROL):
        return

    if not m_bLButtonMoveFlag:  # check if we start using left mouse movement
        m_iOldLButtonMouseX = iPosX
        m_iOldLButtonMouseY = iPosY

        m_bLButtonMoveFlag = True
        GetNtlGameCameraManager().UserCameraControlEnable(True)  # enable rotate camera
        return

    iDeltaX = m_iOldLButtonMouseX - iPosX
    iDeltaY = m_iOldLButtonMouseY - iPosY

    m_iDeltaLButtonMouseX += abs(iDeltaX)
    m_iDeltaLButtonMouseY += abs(iDeltaY)

    CalcCameraRotateSensitivity(iPosX, iPosY, iDeltaX, iDeltaY)

    m_iOldLButtonMouseX = iPosX
    m_iOldLButtonMouseY = iPosY

def MouseMoveRBtnHandler(self, iPosX, iPosY) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    if not m_bRButtonMoveFlag:
        m_iOldRButtonMouseX = iPosX
        m_iOldRButtonMouseY = iPosY

        m_bRButtonMoveFlag = True
        GetNtlGameCameraManager().UserCameraControlEnable(True)  # enable rotate camera
        return

    bActiveWorldConcept = GetNtlWorldConcept().IsEnableAction(E_ACTION_CHANGE_HEADING)

    bChangeHeadingEnable = False

    if m_bAutoRun:
        if not bActiveWorldConcept:
            SetAutoRun(False)

        if bActiveWorldConcept and not Logic_IsVehicleDriver(pSobAvatar):
            bChangeHeadingEnable = True
    else:
        if bActiveWorldConcept and not Logic_IsVehicleDriver(pSobAvatar):
            bChangeHeadingEnable = True

    actorStateId = Logic_GetActorStateId(pSobAvatar)
    if actorStateId == NTL_FSMSID_DASH or actorStateId == NTL_FSMSID_SITDOWN or actorStateId == NTL_FSMSID_SIT or actorStateId == NTL_FSMSID_FIGHTING or actorStateId == NTL_FSMSID_SLEEP or actorStateId == NTL_FSMSID_PARALYZE or actorStateId == NTL_FSMSID_SKILL_CASTING or actorStateId == NTL_FSMSID_SKILL_ACTION or actorStateId == NTL_FSMSID_SOCIAL_ACTION or actorStateId == NTL_FSMSID_FAINTING or actorStateId == NTL_FSMSID_DIE or actorStateId == NTL_FSMSID_AIR_JUMP:
        bChangeHeadingEnable = False

    elif not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
        bChangeHeadingEnable = False

    # disabled: to fix change heading while jumping
    #else if (!pSobAvatar->CanMove())
    #	bChangeHeadingEnable = FALSE;

    elif Logic_IsDirectMode(pSobAvatar):
        bChangeHeadingEnable = False

    iDeltaX = m_iOldRButtonMouseX - iPosX
    iDeltaY = m_iOldRButtonMouseY - iPosY

    m_iDeltaRButtonMouseX += abs(iDeltaX)
    m_iDeltaRButtonMouseY += abs(iDeltaY)

    if bChangeHeadingEnable and (iDeltaX != 0 or iDeltaY != 0):  # vertical only movement must still change the flight pitch
        if not m_bChangeHeadingFlag:
            m_bChangeHeadingFlag = True
            m_fChangeHeadingUpdateTime = 0.0
            m_fChangeHeadingDeltaTime = 0.0
            m_fChangeHeadingDeltaAngleY = 0.0
            m_fChangeHeadingDeltaAngleX = 0.0


            fYaw = GetNtlGameCameraManager().GetYaw()
            pSobAvatar.SetAngleY(fYaw)

            if pSobAvatar.IsAirMode():
                # tw clamps the camera pitch instead of ignoring it
                fPitch = GetNtlGameCameraManager().GetPitch()
                fPitch = max(-NTL_MAX_HEADING_ANGLE_X, min(NTL_MAX_HEADING_ANGLE_X, fPitch))
                pSobAvatar.SetAngleX(fPitch)

                m_fChangeHeadingDeltaAngleX += iDeltaY * NTL_MOUSE_PITCH_SENSITIVITY

            vDir = pSobAvatar.GetDirection()
            API_GetSLPacketGenerator().SendChangeHeading(vDir)

        m_fChangeHeadingDeltaAngleY += iDeltaX * NTL_MOUSE_YAW_SENSITIVITY

        bSuccess = True
        CNtlSLEventGenerator.InputChagneHeading(False, iDeltaX * NTL_MOUSE_YAW_SENSITIVITY, pSobAvatar.IsAirMode() == True, iDeltaY * NTL_MOUSE_PITCH_SENSITIVITY, bSuccess)

    CalcCameraRotateSensitivity(iPosX, iPosY, iDeltaX, iDeltaY)

    m_iOldRButtonMouseX = iPosX
    m_iOldRButtonMouseY = iPosY

def MouseMoveHandler(self, uiMouseData) -> "int":
    # the input handler captures the mouse while a button is held (tw), the position is virtual and never stops at the screen edge
    pData = uiMouseData

    if m_bRButtonDownFlag:
        MouseMoveRBtnHandler(pData.iPosX, pData.iPosY)
    elif m_bLButtonDownFlag:
        MouseMoveLBtnHandler(pData.iPosX, pData.iPosY)

    return True

def CalcCameraRotateToCharBack(self) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_CAMERA_CONTROL):
        return

    if m_bAutoRun:
        if m_uiCurMoveFlags != NTL_MOVE_NONE or m_bLButtonDownFlag or m_bRButtonMoveFlag:
            m_eRotFlag = CAMERA_ROTATE_FLAG_NONE
            return
        else:
            m_eRotFlag = CAMERA_ROTATE_FLAG_ADJUST
            return
    else:
        if m_uiCurMoveFlags == NTL_MOVE_NONE or m_bLButtonDownFlag or m_bRButtonMoveFlag:
            m_eRotFlag = CAMERA_ROTATE_FLAG_NONE
            return
        else:
            m_eRotFlag = CAMERA_ROTATE_FLAG_ADJUST
            return

    if m_eRotFlag == CAMERA_ROTATE_FLAG_ACCORD:
        vDir = pSobAvatar.GetDirection()
        fAngleY = CNtlMath.LineToAngleY(vDir)

        GetNtlGameCameraManager().SetYaw(fAngleY)

        m_eRotFlag = CAMERA_ROTATE_FLAG_NONE


def UpdateCameraRotateToCharBack(self, fElapsed) -> None:
    if m_eRotFlag != CAMERA_ROTATE_FLAG_ADJUST:
        return

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_CAMERA_CONTROL):
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    stateID = Logic_GetActorStateId(pSobAvatar)
    if stateID == NTL_FSMSID_DASH:
        return

    fDeltaAngleY = 180.0 * fElapsed

    vDir = pSobAvatar.GetDirection()
    fAngleY = CNtlMath.LineToAngleY(vDir)
    fCovAngleY = GetNtlGameCameraManager().GetYaw()


    if fAngleY < 0.0:
        fAngleY += 360.0
    if fCovAngleY >= 360.0:
        fCovAngleY -= 360.0

    # Rotation is counterclockwise rotation.
    # subtract the character angle from the camera angle.
    fSubAngleY = fCovAngleY - fAngleY

    if fSubAngleY > 0.0:
        if fSubAngleY > 180.0:  # Increase the angle.
            fSubAngleY = 360.0 - fSubAngleY
        else:  # Reduce the angle.
            fSubAngleY = -fSubAngleY  #(This is counterclockwise and must be removed.)
    else:
        if fSubAngleY > -180.0:  # Increase the angle.
            fSubAngleY = fabsf(fSubAngleY)
        else:  # Reduce the angle.
            fSubAngleY = -(360.0 - fabs(fSubAngleY))  # It is counterclockwise and must be removed.

    if fabsf(fSubAngleY) < fDeltaAngleY:
        vDir = pSobAvatar.GetDirection()
        fAngleY = CNtlMath.LineToAngleY(vDir)

        GetNtlGameCameraManager().SetYaw(fAngleY)

        m_eRotFlag = CAMERA_ROTATE_FLAG_ACCORD
    else:
        if fSubAngleY > 0.0:
            GetNtlGameCameraManager().AddYaw(fDeltaAngleY)
        else:
            GetNtlGameCameraManager().AddYaw(-fDeltaAngleY)

def UpdateAutoRun(self, fElapsed) -> None:
    if m_bAutoRun:
        bMoveState = 0

        vPos: "RwV3d" = None
        vDir: "RwV3d" = None
        fSpeed: "RwReal" = None

        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        NTL_ASSERT(pSobAvatar, "CAvatarController::UpdateAutoRun: not exist avatar instance")

        if not Logic_IsVehicleDriver( pSobAvatar ):
            bMoveState = FSMUtil_IsMove(pSobAvatar.GetCurrentState())

            vPos = pSobAvatar.GetPosition()
            vDir = pSobAvatar.GetDirection()
            fSpeed = Logic_GetFrontRunSpeed(pSobAvatar)
        else:
            pVehicleObj = GetNtlSobManager().GetSobObject( pSobAvatar.GetVehicleID() )

            if pVehicleObj:
                bMoveState = FSMUtil_IsMove(pVehicleObj.GetCurrentState())

                vPos = pVehicleObj.GetPosition()
                vDir = pVehicleObj.GetDirection()
                fSpeed = Logic_GetFrontRunSpeed(pVehicleObj)
            else:
                bMoveState = FSMUtil_IsMove(pSobAvatar.GetCurrentState())

                vPos = pSobAvatar.GetPosition()
                vDir = pSobAvatar.GetDirection()
                fSpeed = Logic_GetFrontRunSpeed(pSobAvatar)

        if not bMoveState:
            SetAutoRun(False)
            return

        if not Logic_IsVehicleDriver(pSobAvatar):
            CNtlVector vHeading, vDest
            NtlGetDestination_Keyboard(vDir.x, vDir.y, vDir.z, fSpeed, vPos.x, vPos.y, vPos.z, m_uiCurMoveFlags, fElapsed * 1000., 1.0, vHeading, vDest)

            vNewDir: "RwV3d" = None
            CNtlMath.MathRwV3dAssign(vNewDir, vHeading.x, vHeading.y, vHeading.z)

            pSobAvatar.SetDirection(vNewDir)

            if m_uiCurMoveFlags == NTL_MOVE_TURN_L or m_uiCurMoveFlags == NTL_MOVE_TURN_R:
                fAngleY = CNtlMath.LineToAngleY(vNewDir)
                GetNtlGameCameraManager().SetYaw(fAngleY)
        else:
            pSobVehicle = GetNtlSobManager().GetSobObject(pSobAvatar.GetVehicleID())

            if pSobVehicle:
                byMoveFlags = 0

                if m_uiCurMoveFlags == NTL_MOVE_TURN_L:
                    byMoveFlags = NTL_MOVE_F_TURN_L
                elif m_uiCurMoveFlags == NTL_MOVE_TURN_R:
                    byMoveFlags = NTL_MOVE_F_TURN_R
                else:
                    byMoveFlags = NTL_MOVE_F

                pBeData = CNtlBeCharData(pSobAvatar.GetBehaviorData())
                pMoveStuff = pBeData.GetMoveStuff()
                if pMoveStuff.byMoveFlags != byMoveFlags:
                    CNtlSLEventGenerator.KeyboardMove(byMoveFlags, False, 0.)

                CNtlVector vHeading, vDest
                NtlGetDestination_Keyboard(vDir.x, vDir.z, vDir.y, fSpeed, vPos.x, vPos.y, vPos.z, byMoveFlags, fElapsed * 1000., 0.8, vHeading, vDest)

                vNewDir: "RwV3d" = None
                CNtlMath.MathRwV3dAssign(vNewDir, vHeading.x, vHeading.y, vHeading.z)

                if m_uiCurMoveFlags == NTL_MOVE_TURN_L or m_uiCurMoveFlags == NTL_MOVE_TURN_R:
                    fAngleY = CNtlMath.LineToAngleY(vNewDir)
                    GetNtlGameCameraManager().SetYaw(fAngleY)
    #else if(m_bAutoRunKeyboardChangeHeading) // not sure
    #{
    #	ActionAutoRun();
    #}

def MouseWheelHandler(self, uiMouseData) -> "int":
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_CAMERA_CONTROL):
        return True

    if m_bSkipMouseWheel:
        m_bSkipMouseWheel = False
        return True

    pData = uiMouseData

    fDelta = -pData.zDelta * NTL_ZOOM_INOUT_SENSITIVITY

    if GetNtlGameCameraManager().IsActiveFreeCamera():
        # In the free camera,
        fSpeed = GetNtlGameCameraManager().FreeCameraGetMoveSpeed()
        fSpeed = pData.zDelta < 0? max(fSpeed - 0.02, 0.01): fSpeed + 0.02
        GetNtlGameCameraManager().FreeCameraSetMoveSpeed(fSpeed)
    else:
        GetNtlGameCameraManager().ZoomInOut(fDelta)

    return True

def RestoreHandler(self) -> "int":
    return True

def MouseDownHandler(self, uiMouseData) -> "int":
    pData = uiMouseData

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar == None:
        return False

    if not pData.bDblClick:
        if pData.chBtnType == MOUSE_RBTN:  # right button
            m_bRButtonDownFlag = True
            m_iOldRButtonMouseX = pData.iPosX
            m_iOldRButtonMouseY = pData.iPosY
            m_iDeltaRButtonMouseX = 0
            m_iDeltaRButtonMouseY = 0
        elif pData.chBtnType == MOUSE_LBTN:  # left button
            m_bLButtonDownFlag = True
            m_iOldLButtonMouseX = pData.iPosX
            m_iOldLButtonMouseY = pData.iPosY
            m_iDeltaLButtonMouseX = 0
            m_iDeltaLButtonMouseY = 0

        if pData.uiFlags & MK_LBUTTON and pData.uiFlags & MK_RBUTTON:
            m_bLButtonDownFlag = True
            m_bLButtonMoveFlag = True
            m_iOldLButtonMouseX = pData.iPosX
            m_iOldLButtonMouseY = pData.iPosY
            m_iDeltaLButtonMouseX = 0
            m_iDeltaLButtonMouseY = 0
            m_iDeltaRButtonMouseX = 0
            m_iDeltaRButtonMouseY = 0

            m_bMouseAutoRun = True

            ActionAutoRun()

        if m_uiCurMoveFlags and pData.chBtnType == MOUSE_RBTN:
            if pAvatar.IsAirMode() == False:
                ActionMapKeyboardMove(m_uiCurMoveFlags)
        else:
            CalcCameraRotateToCharBack()
    else:
        m_bChangeHeadingFlag = False

        if pData.chBtnType == MOUSE_LBTN:
            m_bLButtonDownFlag = True
            m_bLButtonMoveFlag = False
        elif pData.chBtnType == MOUSE_RBTN:
            m_bRButtonDownFlag = True
            m_bRButtonMoveFlag = False

            if Logic_IsDirectMode(pAvatar) == False and Logic_IsVehicleDriver(pAvatar) == False:
                actorStateID = Logic_GetActorStateId(pAvatar)
                if actorStateID != NTL_FSMSID_DASH and actorStateID != NTL_FSMSID_AIR_JUMP and actorStateID != NTL_FSMSID_AIR_ACCEL:
                    if GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE) and GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_WORLD) and GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_OBJECT):
                        m_sPickInfo.bTerrainExclusion = False
                        m_sPickInfo.bCharacterExclusion = False
                        bPick = GetSceneManager().PickWorld(pData.iPosX, pData.iPosY, m_sPickInfo, PICK_TERRAIN_LIMIT, PICK_OBJECT_LIMIT)
                        # Do air dash regardless of pick status so right clicking on far terrain, sky and so on also make player dash in the air.
                        if pAvatar.IsAirMode():
                            if Logic_IsAirDashPossible():
                                SetAutoRun(False)
                                DeleteMoveMark()

                                # a missed pick (sky) keeps the old pick position, dash straight ahead instead
                                if bPick:
                                    CNtlSLEventGenerator.AirDashMove(True, m_sPickInfo.vPickPos, NTL_MOVE_F)
                                else:
                                    CNtlSLEventGenerator.AirDashMove(False, None, NTL_MOVE_F)

                                hTargetSerialId = Logic_GetAvatarTargetHandle()
                                if hTargetSerialId != INVALID_SERIAL_ID:
                                    CNtlSLEventGenerator.SobAttackMarkRelease(hTargetSerialId)
                        elif bPick:
                            # the invalid checks if its something like a statue...
                            # TODO: Grender: Why not for all objects or even all objects and characters?
                            ePLType = m_sPickInfo.pPLEntity.GetClassType()
                            if ePLType == PLENTITY_WORLD or (ePLType == PLENTITY_OBJECT and m_sPickInfo.pPLEntity.GetSerialID() == INVALID_SERIAL_ID):
                                if Logic_IsPassiveDashUsePossible():
                                    SetAutoRun(False)
                                    DeleteMoveMark()

                                    # CNtlSob::GetPosition((int)v16, (float *)&v36);
                                    # if (!sub_518660((int)v16, &v36, (int)&v39))
                                    if True:  # scoped block (python does not have those, so here is an if)
                                        CNtlSLEventGenerator.MouseDashMove(m_sPickInfo.vPickPos, MOUSE_DASH_LIMIT)

                                    hTargetSerialId = Logic_GetAvatarTargetHandle()
                                    if hTargetSerialId != INVALID_SERIAL_ID:
                                        CNtlSLEventGenerator.SobAttackMarkRelease(hTargetSerialId)

        if m_bMouseAutoRun:
            SetAutoRun(False)
            #	CNtlSLEventGenerator::KeyboardMoveStop();

    if m_bLButtonDownFlag == True or m_bRButtonDownFlag == True:
        if m_bHideMouse == False:
            m_bHideMouse = True
            GetCursorManager().ShowMouseCursor(False)  # the input handler puts the cursor back where it was pressed

    return True


def MouseUpHandler(self, uiMouseData) -> "int":
    pData = uiMouseData

    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    if pData.chBtnType == MOUSE_LBTN:
        m_bLButtonDownFlag = False
        MouseUpLBtnHandler(pData)
    elif pData.chBtnType == MOUSE_RBTN:
        m_bRButtonDownFlag = False
        MouseUpRBtnHandler(pData)

    if m_bMouseAutoRun:
        SetAutoRun(False)
        CNtlSLEventGenerator.KeyboardMoveStop()

        if pAvatar:
            # to do
            #v9 = *(_DWORD *)(*(_DWORD *)(v7 + 168) + 8);
            #if (v9)
            if True:  # scoped block (python does not have those, so here is an if)
                #	if ((*(int(**)(void))(*(_DWORD *)v9 + 56))())
                if True:  # scoped block (python does not have those, so here is an if)
                    if Logic_IsVehicleDriver(pAvatar) == False:
                        serial = pAvatar.GetTargetID()
                        if serial != INVALID_SERIAL_ID:
                            pSobTar = GetNtlSobManager().GetSobObject(serial)
                            if pSobTar:
                                pass  # TODO(snake): port the rest of this
                                # to do

    # console debug module
    GetDumpCmdManager().SetTargetSerial(Logic_GetAvatarTargetHandle())

    if m_uiCurMoveFlags and pData.chBtnType == MOUSE_RBTN:
        if pAvatar.IsAirMode() == False:
            ActionMapKeyboardMove(m_uiCurMoveFlags)
    else:
        pass  # TODO(snake): port the rest of this
        # by daneos: so when we move with both mouse buttons and release left button, there is camera rotate issue
        #	CalcCameraRotateToCharBack();


    if m_bLButtonDownFlag == False and m_bRButtonDownFlag == False:
        if m_bHideMouse == True:
            m_bHideMouse = False
            GetCursorManager().ShowMouseCursor(True)

    return True

def KeyboardDownHandler(self, uiKeyData) -> "int":
    pData = uiKeyData

    if pData.uiChar & 0xFF:
        if m_bHTBRPStock:
            bySetRPStock = (pData.uiChar - 48)
            uiRPStock = Logic_GetRpStock(GetNtlSLGlobal().GetSobAvatar())
            if bySetRPStock <= uiRPStock:
                API_GetSLPacketGenerator().SendHTBRPBallUseReq(bySetRPStock)
                m_bHTBRPStock = False

    if pData.uiChar == NTL_KEY_F3:
        pass  # TODO(snake): port the rest of this
    elif pData.uiChar == NTL_KEY_F4:
        pass  # TODO(snake): port the rest of this
    elif pData.uiChar == NTL_KEY_F5:
        if Logic_IsDevUser():
            GetDboGlobal().ToggleDebugDisplay()
    # #ifndef NDEBUG  (preprocessor? i barely know her)
    elif pData.uiChar == NTL_KEY_F8:
        if Logic_IsDevUser():
            bShowProfilerGui = True
            CNtlPLEventGenerator.ShowProfilerGui(bShowProfilerGui)
            bShowProfilerGui = not bShowProfilerGui
    # #endif
    elif pData.uiChar == NTL_KEY_F11:
        # #ifdef _UICONFIG
        GetDboGlobal().GetDBOUIConfig().Reflash()
        # #endif
        # peessi: 천占쏙옙占쏙옙占싹뱄옙占쏙옙회 占쏙옙占쏙옙표 占쌓쏙옙트占쏙옙.
        #if( !CTBGui::m_pInstance->m_pTournamentGui )
        #{
        #	CTBGui::m_pInstance->m_pTournamentGui = NTL_NEW CTBTournamentGui( "BudokaiTournamentGui" );
        #	if( !CTBGui::m_pInstance->m_pTournamentGui->Create() )
        #	{
        #		CTBGui::m_pInstance->m_pTournamentGui->Destroy();
        #		NTL_DELETE( CTBGui::m_pInstance->m_pTournamentGui );
        #	}
        #	else
        #	{
        #		CNtlPLGuiManager::GetInstance()->AddGui( CTBGui::m_pInstance->m_pTournamentGui );
        #		GetDialogManager()->RegistDialog( DIALOG_BUDOKAI_TOURNAMENT, CTBGui::m_pInstance->m_pTournamentGui, &CTBTournamentGui::SwitchDialog );
        #		CTBGui::m_pInstance->m_pTournamentGui->Show( true );
        #	}
        #}
        #else
        #{
        #	if( CTBGui::m_pInstance->m_pTournamentGui )
        #	{
        #		CTBGui::m_pInstance->m_pTournamentGui->Show( false );
        #		CNtlPLGuiManager::GetInstance()->RemoveGui( CTBGui::m_pInstance->m_pTournamentGui );
        #		GetDialogManager()->UnRegistDialog( DIALOG_BUDOKAI_TOURNAMENT );
        #		CTBGui::m_pInstance->m_pTournamentGui->Destroy();
        #		NTL_DELETE( CTBGui::m_pInstance->m_pTournamentGui );
        #	}
        #}
    elif pData.uiChar == NTL_KEY_NUMLOCK:
        if Logic_IsDevUser():
            bDrawGUI = False
            CNtlPLGuiManager.GetInstance().RenderEnable(bDrawGUI)
            bDrawGUI = not bDrawGUI
    elif pData.uiChar == NTL_KEY_F9:
        pass  # TODO(snake): port the rest of this
    elif pData.uiChar == NTL_KEY_F10:
        pass  # TODO(snake): port the rest of this

    elif pData.uiChar == NTL_KEY_F11:
        pass  # TODO(snake): port the rest of this

    elif pData.uiChar == NTL_KEY_F12:
        pass  # TODO(snake): port the rest of this



    return True

def KeyboardUpHandler(self, uiKeyData) -> "int":
    return True


def CreateMoveMark(self, pPos) -> None:
    if m_pMoveMark == None:
        m_pMoveMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_COMMON_MOVE)

    m_pMoveMark.SetPosition(pPos)

    # 占쏙옙占쏙옙
    nSoundIndex = NtlRandomNumber(0, 3)
    Logic_PlayGUISound((SOUND_SL_GROUND_PICKING[nSoundIndex]))

def DeleteMoveMark(self) -> None:
    if m_pMoveMark:
        GetSceneManager().DeleteEntity(m_pMoveMark)
        m_pMoveMark = None
        m_fMoveMarkTime = 0.0

def UpdateMoveMark(self, fElapsed) -> None:
    # move mark를 잠깐 띄웠다가 없앤다.
    if m_pMoveMark:
        m_fMoveMarkTime += fElapsed
        if m_fMoveMarkTime > 3.0:
            DeleteMoveMark()

def UpdateMouse(self, fElapsed) -> None:
    if not m_bMouseAutoRun and m_bLButtonDownFlag and m_bRButtonDownFlag:
        m_bMouseAutoRun = True
        ActionAutoRun()

    # the camera and heading follow the mouse move events (MouseMoveHandler)
    if not m_bRButtonDownFlag and m_bLButtonDownFlag:
        sm_cameraMoveCount += 1

def UpdateChangeHeading(self, fElapsed) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    DBO_ASSERT(pSobAvatar, "CAvatarController::UpdateChangeHeading: Not exist avatar instance")

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_CHANGE_HEADING):
        return

    # change heading
    if m_bChangeHeadingFlag:
        m_fChangeHeadingDeltaTime += fElapsed
        m_fChangeHeadingUpdateTime += fElapsed

        if m_fChangeHeadingDeltaTime >= NTL_HEADING_DELTA_TIME:
            if fabsf(m_fChangeHeadingDeltaAngleY) > NTL_HEADING_DELTA_ANGLE or fabsf(m_fChangeHeadingDeltaAngleX) > NTL_HEADING_DELTA_ANGLE:
                vDir = pSobAvatar.GetDirection()
                API_GetSLPacketGenerator().SendChangeHeading(vDir)

                m_fChangeHeadingDeltaAngleY = 0.0
                m_fChangeHeadingDeltaAngleX = 0.0
                m_fChangeHeadingUpdateTime = 0.0

            m_fChangeHeadingDeltaTime = 0.0

        if m_fChangeHeadingUpdateTime >= NTL_HEADING_UPDATE_TIME:
            vDir = pSobAvatar.GetDirection()
            API_GetSLPacketGenerator().SendChangeHeading(vDir)

            m_fChangeHeadingDeltaAngleY = 0.0
            m_fChangeHeadingDeltaAngleX = 0.0
            m_fChangeHeadingUpdateTime = 0.0

    if m_bAutoRun and m_bAutoRunKeyboardChangeHeading:
        m_fChangeHeadingUpdateTime += fElapsed

        if m_fChangeHeadingUpdateTime >= NTL_HEADING_DELTA_TIME:
            if not Logic_IsVehicleDriver(pSobAvatar):
                vDir = pSobAvatar.GetDirection()
                API_GetSLPacketGenerator().SendChangeHeading(vDir)

            m_fChangeHeadingUpdateTime = 0.0

def ActionMapAirUp(self, bKeyDown) -> "int":
    return ActionMapAirUpDown(bKeyDown ? AVATAR_AIR_UPDOWN_UP : AVATAR_AIR_UPDOWN_NONE)

def ActionMapAirDown(self, bKeyDown) -> "int":
    return ActionMapAirUpDown(bKeyDown ? AVATAR_AIR_UPDOWN_DOWN : AVATAR_AIR_UPDOWN_NONE)

# tw: the jump/sit keys fly up/down while held. Standing in the air it flies straight up/down,
# while moving it tilts the flight (CNtlBehaviorCharAirMove::UpdateAirTilt).
def ActionMapAirUpDown(self, byUpDown) -> "int":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar == None:
        return True

    # the release always goes through, the key may be released after landing
    if byUpDown != AVATAR_AIR_UPDOWN_NONE:
        if not pAvatar.IsAirMode() or Logic_IsDirectMode(pAvatar):
            return True

        if not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
            return True

        if not Logic_CanKeybaordInput_in_Tutorial(ETL_KEYBOARD_INPUT_TYPE_MOVE):
            return True

    CNtlSLEventGenerator.AvatarAirUpDown(byUpDown)

    return True

def UpdatePickFocus(self, fElapsed) -> None:
    m_fPickTime += fElapsed

    if GetNtlGuiManager().IsGuiFocus():
        m_sPickInfo_for_Cursor.bWorldPick = False
        m_sPickInfo_for_Cursor.pSobObj = None

        GetCursorManager().Update(fElapsed, m_sPickInfo_for_Cursor)
    else:
        if m_fPickTime < PICK_FOCUS_TIME:
            return

        if not GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_OBJECT):
            return

        m_sPickInfo.bTerrainExclusion = False
        m_sPickInfo.bCharacterExclusion = False

        pSobObj = None
        bWorldPick = GetSceneManager().PickWorld(CMouse.m_nX, CMouse.m_nY, m_sPickInfo, PICK_TERRAIN_LIMIT, PICK_OBJECT_LIMIT)

        if bWorldPick:
            uiSerialId = m_sPickInfo.pPLEntity.GetSerialID()

            pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
            if pSobObj:
                if pSobObj.GetClassID() == SLCLASS_MONSTER:
                    actorStateId = Logic_GetActorStateId(CNtlSobActor(pSobObj))
                    if actorStateId == NTL_FSMSID_FAINTING or actorStateId == NTL_FSMSID_DIE:
                        m_fPickTime = 0.
                        m_sPickInfo_for_Cursor.bWorldPick = False
                        m_sPickInfo_for_Cursor.pSobObj = None

                        GetCursorManager().Update(fElapsed, m_sPickInfo_for_Cursor)
                        return

                if m_hFocusSerialId != INVALID_SERIAL_ID and m_hFocusSerialId != uiSerialId:
                    CNtlSLEventGenerator.SobLostFocus(m_hFocusSerialId)

                if not (pSobObj.GetFlags() & SLFLAG_NOT_HIGHLIGHTED):
                    if m_hFocusSerialId != uiSerialId:
                        m_hFocusSerialId = uiSerialId
                        CNtlSLEventGenerator.SobGotFocus(m_hFocusSerialId)
            else:
                if m_hFocusSerialId != INVALID_SERIAL_ID:
                    CNtlSLEventGenerator.SobLostFocus(m_hFocusSerialId)
                    m_hFocusSerialId = INVALID_SERIAL_ID
        else:
            if m_hFocusSerialId != INVALID_SERIAL_ID:
                CNtlSLEventGenerator.SobLostFocus(m_hFocusSerialId)
                m_hFocusSerialId = INVALID_SERIAL_ID

        m_sPickInfo_for_Cursor.bWorldPick = bWorldPick
        m_sPickInfo_for_Cursor.pSobObj = pSobObj

        GetCursorManager().Update(fElapsed, m_sPickInfo_for_Cursor)
        m_fPickTime = 0.

def ActionMapKeyboardMove(self, uiMoveFlags) -> "int":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    DBO_ASSERT(pSobAvatar, "CAvatarController::ActionMapKeyboardMove: Not exist avatar instance")

    if Logic_IsDirectMode(pSobAvatar):
        return True

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
        return True

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_MOVE ):
        return False

    actorStateId = Logic_GetActorStateId(pSobAvatar)
    if actorStateId == NTL_FSMSID_FAINTING or actorStateId == NTL_FSMSID_DIE or actorStateId == NTL_FSMSID_TELEPORT or actorStateId == NTL_FSMSID_SLIDING or actorStateId == NTL_FSMSID_SKILL_ACTION or actorStateId == NTL_FSMSID_DIRECTION:
        return True

    # Make sure the free camera is enabled.
    if GetNtlGameCameraManager().IsActiveFreeCamera():
        GetNtlGameCameraManager().FreeCameraMove(uiMoveFlags)
        return True

    if m_bAutoRun:
        if m_bMouseAutoRun:
            return False

        if not (uiMoveFlags == NTL_MOVE_NONE or uiMoveFlags == NTL_MOVE_TURN_L or uiMoveFlags == NTL_MOVE_TURN_R):
            SetAutoRun(False)
            m_bAutoRunKeyboardChangeHeading = False
        else:
            if uiMoveFlags == NTL_MOVE_TURN_L or uiMoveFlags == NTL_MOVE_TURN_R:
                if m_uiCurMoveFlags != uiMoveFlags:  #we dont want to keep sending "change heading" every time but only when it actually changes
                    if not Logic_IsVehicleDriver(pSobAvatar):
                        vDir = pSobAvatar.GetDirection()
                        API_GetSLPacketGenerator().SendChangeHeading(vDir)

                        m_bAutoRunKeyboardChangeHeading = True
                        m_fChangeHeadingUpdateTime = 0.0
            else:
                m_bAutoRunKeyboardChangeHeading = False

            m_uiCurMoveFlags = uiMoveFlags
            return True

    uiOldMoveFlags = m_uiCurMoveFlags


    #
    # info:	if we do return TRUE/FALSE here while actorStateId == NTL_FSMSID_JUMP
    # then player will keep moving after jump finished.
    # So dont do this here.

    if pSobAvatar.IsAirMode() and actorStateId == NTL_FSMSID_AIR_ACCEL:  # change air dash/accel direction
        # holding forward (with or without turning) keeps accelerating too, only other moves leave the accel
        if uiMoveFlags == NTL_MOVE_NONE or uiMoveFlags == NTL_MOVE_TURN_L or uiMoveFlags == NTL_MOVE_TURN_R or uiMoveFlags == NTL_MOVE_F or uiMoveFlags == NTL_MOVE_F_TURN_L or uiMoveFlags == NTL_MOVE_F_TURN_R:
            if uiMoveFlags == NTL_MOVE_TURN_L or uiMoveFlags == NTL_MOVE_F_TURN_L:
                uiMoveFlags = NTL_MOVE_F_TURN_L
            elif uiMoveFlags == NTL_MOVE_TURN_R or uiMoveFlags == NTL_MOVE_F_TURN_R:
                uiMoveFlags = NTL_MOVE_F_TURN_R
            else:
                uiMoveFlags = NTL_MOVE_F

            m_uiCurMoveFlags = uiMoveFlags

            pBeData = CNtlBeCharData(pSobAvatar.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()

            if pMoveStuff.byFormFlag == NTL_MOVE_FLAG_FLY_DASH:
                CNtlSLEventGenerator.AirDashMove(False, None, uiMoveFlags, False)
            else:
                CNtlSLEventGenerator.AirAccelMove(uiMoveFlags, False)

            return True

    m_uiCurMoveFlags = uiMoveFlags
    bRotateCamera = m_bRButtonMoveFlag == False ? True:False

    if uiMoveFlags == NTL_MOVE_NONE:
        CNtlSLEventGenerator.KeyboardMoveStop()
    else:
        bAvatarAngleChange = False
        fAngleY = 0.0

        if Logic_IsVehicleDriver(pSobAvatar):
            if uiMoveFlags == NTL_MOVE_L:
                uiMoveFlags = NTL_MOVE_TURN_L
                bRotateCamera = False
            elif uiMoveFlags == NTL_MOVE_R:
                uiMoveFlags = NTL_MOVE_TURN_R
                bRotateCamera = False

            if m_bRButtonMoveFlag:
                bRotateCamera = False
        elif m_bRButtonMoveFlag:
            bAvatarAngleChange = True
            fAngleY = CalcAvatarStraightRotate(uiMoveFlags)
            uiMoveFlags = ConvertStraightMoveFlags(uiMoveFlags)

            m_uiCurMoveFlags = uiMoveFlags

        CNtlSLEventGenerator.KeyboardMove(uiMoveFlags, bAvatarAngleChange, fAngleY)  # if this is not here, then char wont move if he didnt move before

        # this is important. In case we move forward/back + left/right angle
        if m_bRButtonMoveFlag:
            if uiOldMoveFlags == uiMoveFlags:
                if not Logic_IsVehicleDriver(pSobAvatar):
                    vDir = pSobAvatar.GetDirection()
                    API_GetSLPacketGenerator().SendChangeHeading(vDir)

        DeleteMoveMark()

    # console debug module
    GetDumpCmdManager().SetTargetSerial(Logic_GetAvatarTargetHandle())

    # camera auto rotate.
    if bRotateCamera:
        if uiOldMoveFlags != uiMoveFlags:
            CalcCameraRotateToCharBack()

    return 1

def ActionAutoRun(self) -> "int":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return False

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
        return True

    pController = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_RANK_BATTLE)
    if pController:
        pass  # TODO(snake): port the rest of this
        # if (*(_DWORD *)(v7 + 32))
        # return 1;

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_AUTORUN ):
        return False

    #if(!pSobAvatar->CanMove())
    #	return TRUE;

    if m_uiCurMoveFlags != NTL_MOVE_NONE:
        return True

    if Logic_IsDirectMode(pSobAvatar):
        return True

    actorStateId = Logic_GetActorStateId(pSobAvatar)
    if actorStateId == NTL_FSMSID_DASH or actorStateId == NTL_FSMSID_FAINTING or actorStateId == NTL_FSMSID_DIE or actorStateId == NTL_FSMSID_TELEPORT or actorStateId == NTL_FSMSID_SLIDING or actorStateId == NTL_FSMSID_SKILL_ACTION or actorStateId == NTL_FSMSID_DIRECTION:
        return True

    fYaw = GetNtlGameCameraManager().GetYaw()

    pSobAvatar.SetAngleY(fYaw)

    CNtlSLEventGenerator.KeyboardMove(NTL_MOVE_F, False, 0.0)

    hTargetSerialId = Logic_GetAvatarTargetHandle()
    if hTargetSerialId != INVALID_SERIAL_ID:
        Logic_SobTarget(hTargetSerialId, INVALID_BYTE)

    DeleteMoveMark()

    # console debug module
    GetDumpCmdManager().SetTargetSerial(hTargetSerialId)

    SetAutoRun(True)

    return 1

def ActionMapKeyboardDashMove(self, uiMoveFlags) -> "int":
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
        return True

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    DBO_ASSERT(pAvatar, "CAvatarController::ActionMapKeyboardDashMove: Not exist avatar instance")

    actorStateID = Logic_GetActorStateId(pAvatar)
    if actorStateID == NTL_FSMSID_DASH or actorStateID == NTL_FSMSID_AIR_JUMP or actorStateID == NTL_FSMSID_AIR_ACCEL:
        return True

    if pAvatar.IsAirMode():
        if uiMoveFlags == NTL_MOVE_F:
            if Logic_IsAirDashPossible():
                CNtlSLEventGenerator.AirDashMove(False, None, uiMoveFlags)
                SetAutoRun(False)
    else:
        if not Logic_IsPassiveDashUsePossible():
            return True

        if uiMoveFlags == NTL_MOVE_F or uiMoveFlags == NTL_MOVE_B or uiMoveFlags == NTL_MOVE_L or uiMoveFlags == NTL_MOVE_R:
            CNtlSLEventGenerator.KeyboardDashMove(uiMoveFlags)

        hTargetSerialId = Logic_GetAvatarTargetHandle()
        if hTargetSerialId != INVALID_SERIAL_ID:
            Logic_SobTarget(hTargetSerialId, INVALID_BYTE)

        if not m_bMouseAutoRun:
            SetAutoRun(False)

    return True

def ActionAvatarSelect(self) -> "int":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return True

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
        return True

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_TARGETING ):
        return False

    if Logic_GetActorStateFlags(pAvatar) & NTL_FSMSF_NOT_INPUT:
        return False

    Logic_SobTarget(pAvatar.GetSerialID(), INVALID_BYTE)

    return 1

def ActionJump(self, uiMoveFlags) -> "int":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    DBO_ASSERT(pAvatar, "CAvatarController::ActionJump: Not exist avatar instance")

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
        return True

    #if (GetDialogManager()->IsOpenDialog(103)) // to do
    #{
    #	return FALSE;
    #	}

    if Logic_IsTransformGreatNamek(pAvatar) or Logic_IsTransformSpinAttack(pAvatar) or Logic_IsTransformRollingAttack(pAvatar):
        return True

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_MOVE ):
        return False

    byStateID = Logic_GetActorStateId(pAvatar)

    #if (byStateID == NTL_FSMSID_FIGHTING_POSE)
    #{
    #	return TRUE;
    #}

    if Logic_IsVehicleDriver(pAvatar):
        if uiMoveFlags != NTL_MOVE_UNKNOWN:  # if we release space
            API_GetSLPacketGenerator().SendVehicleStuntNfy()

            CNtlSLEventGenerator.SobVehicleStunt(pAvatar.GetSerialID())

        return True

    m_bAutoRunKeyboardChangeHeading = False

    if uiMoveFlags == NTL_MOVE_UNKNOWN:  # check if we release the space
        # the air jump moves up until the key is released, the air up/down key stops it (ActionMapAirUp)
        if m_uiCurMoveFlags >= NTL_MOVE_HEIGHT_UP and m_uiCurMoveFlags <= NTL_MOVE_HEIGHT_UP_R:
            m_uiCurMoveFlags = NTL_MOVE_NONE
    else:
        if byStateID == NTL_FSMSID_JUMP:  # check if we press space while jump
            if not Logic_IsPassiveAirPossible():
                return True

            match m_uiCurMoveFlags:
                case NTL_MOVE_F:
                    case NTL_MOVE_F_TURN_L_JUMP:
                        case NTL_MOVE_F_TURN_R_JUMP:
                            m_uiCurMoveFlags = NTL_MOVE_HEIGHT_UP_F
                            break

                case NTL_MOVE_B:
                    case NTL_MOVE_B_TURN_L_JUMP:
                        case NTL_MOVE_B_TURN_R_JUMP:
                            m_uiCurMoveFlags = NTL_MOVE_HEIGHT_UP_B
                            break

                case NTL_MOVE_L:
                    case NTL_MOVE_L_TURN_L_JUMP:
                        case NTL_MOVE_L_TURN_R_JUMP:
                            m_uiCurMoveFlags = NTL_MOVE_HEIGHT_UP_L
                            break

                case NTL_MOVE_R:
                    case NTL_MOVE_R_TURN_L_JUMP:
                        case NTL_MOVE_R_TURN_R_JUMP:
                            m_uiCurMoveFlags = NTL_MOVE_HEIGHT_UP_R
                            break

                case _:
                    m_uiCurMoveFlags = NTL_MOVE_HEIGHT_UP
                    break

            CNtlSLEventGenerator.ActionMapAirJump(m_uiCurMoveFlags)
        elif pAvatar.IsAirMode():
            pass  # TODO(snake): port the rest of this
            # flying up is the air up/down key (ActionMapAirUp), no jump in the air
        else:
            if m_bRButtonMoveFlag:
                uiMoveFlags = ConvertStraightMoveFlags(uiMoveFlags)

            CNtlSLEventGenerator.ActionMapJump(uiMoveFlags)

    return True

def ActionCharging(self, uiCharging) -> "int":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return True

    if uiCharging:
        if not GetNtlWorldConcept().IsEnableAction(E_ACTION_CHARGING):
            return True

    if not Logic_IsPassiveChargingUsePossible():
        return True

    if uiCharging:
        CNtlSLEventGenerator.ActionMapCharging(True)
    else:
        CNtlSLEventGenerator.ActionMapCharging(False)

    hTargetSerialId = Logic_GetAvatarTargetHandle()
    if hTargetSerialId != INVALID_SERIAL_ID:
        Logic_SobTarget(hTargetSerialId, INVALID_BYTE)

    return True

def ActionBlocking(self, uiBlocking) -> "int":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return True

    if uiBlocking:
        if not GetNtlWorldConcept().IsEnableAction(E_ACTION_CHARGING):
            return True

        if not Logic_IsPassiveBlockingUsePossible():
            return True

        if not Logic_IsPassiveBlockingUsePossibleCoolTime():  # Check out cool-time.
            GetAlarmManager().AlarmMessage( "DST_BLOCK_MODE_COOLTIME" )
            return 1

        CNtlSLEventGenerator.ActionMapBlocking(True)
    else:
        CNtlSLEventGenerator.ActionMapBlocking(False)

    hTargetSerialId = Logic_GetAvatarTargetHandle()
    if hTargetSerialId != INVALID_SERIAL_ID:
        Logic_SobTarget(hTargetSerialId, INVALID_BYTE)

    return 1

def ActionSitAndStand(self, bKeyDown) -> "int":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    NTL_ASSERT(pSobAvatar, "CAvatarController::ActionSitAndStand: not exist avatar instance")

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
        return True

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_MOVE ):
        return False

    if Logic_IsVehicleDriver(pSobAvatar):
        return True

    byStateID = Logic_GetActorStateId(pSobAvatar)

    if pSobAvatar.IsAirMode():
        pass  # TODO(snake): port the rest of this
        # flying down is the air up/down key (ActionMapAirDown), no sitting in the air
    else:
        if bKeyDown:
            CNtlSLEventGenerator.ActionMapSitAndStand()
        else:
            m_uiCurMoveFlags = NTL_MOVE_NONE

    if bKeyDown:
        hTargetSerialId = Logic_GetAvatarTargetHandle()
        if hTargetSerialId != INVALID_SERIAL_ID:
            Logic_SobTarget(hTargetSerialId, INVALID_BYTE)

    return True

def ActionLooting(self) -> "int":
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_LOOTING):
        return True

    if m_fKeyLootingTime >= KEY_LOOTING_TIME:
        vPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
        pSobObject = GetNtlSobManager().GetSobNearWorldItem(vPos)

        Logic_WorldItemLooting( pSobObject )

        m_fKeyLootingTime = 0.0

    return 1

def ActionAutoTarget(self) -> "int":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_TARGETTING):
        return True

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_TARGETING ):
        return False

    if Logic_GetActorStateFlags(pAvatar) & NTL_FSMSF_NOT_INPUT:
        return False

    pSobActor = Logic_FindNearEnemyFromAvatarActor()
    if pSobActor:
        Logic_SobTarget(pSobActor.GetSerialID(), INVALID_BYTE)

    return 1

def ActionAutoAttack(self) -> "int":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return True

    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_ATTACK):
        return True

    if Logic_IsDirectMode(pAvatar):
        return True

    if pAvatar.IsAirMode():
        return True

    hTargetSerialId = Logic_GetAvatarTargetHandle()
    if hTargetSerialId != INVALID_SERIAL_ID:
        pTarSobObj = GetNtlSobManager().GetSobObject(hTargetSerialId)
        if pTarSobObj:
            bEnemy = Logic_IsEnemyTargetFromAvatarActor(hTargetSerialId)

            if bEnemy:
                if pTarSobObj.CanHurted() and Logic_IsVehicleDriver(pAvatar) == False:
                    if Logic_isEnemyTargetOcclusion(hTargetSerialId):
                        GetAlarmManager().AlarmMessage("DST_SKILL_OCCLUSION_CHECK")
                        return True

                    CNtlSLEventGenerator.SobAttackSelect(hTargetSerialId)
            else:
                API_GetSLPacketGenerator().SendCrossFireReq(hTargetSerialId)

    return True

def ActionAutoFollow(self) -> "int":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return True

    # auto follow
    hTargetSerialId = Logic_GetAvatarTargetHandle()
    if hTargetSerialId == INVALID_SERIAL_ID:
        return True

    if hTargetSerialId == pAvatar.GetSerialID():
        return True

    pSobObj = GetNtlSobManager().GetSobObject(hTargetSerialId)

    if pSobObj == None:
        return True

    if not (pSobObj.GetFlags() & SLFLAG_CAN_AUTO_FOLLOW_TARGET):
        return True

    if Logic_IsAirMode():
        GetAlarmManager().AlarmMessage("GAME_COMMON_CANT_DO_THAT_IN_AIR_MODE_STATE")
        return True

    if GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_RANK_BATTLE):
        return True

    if GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_T_BUDOKAI):
        return True

    if GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DOJO_SCRAMBLE):
        return True

    if GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DOJO_DUEL):
        return True

    CNtlSLEventGenerator.ActionMapAutoFollow(hTargetSerialId)

    return True

def ActionPartySelect(self, uiIdx) -> "int":
    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_TARGETING ):
        return False

    if GetNtlDTCinematicManager().IsRunning():
        return True

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar:
        pParty = pSobAvatar.GetParty()

        # 占싣뱄옙타 占쏙옙占쏙옙 占쏙옙티 占쏙옙占쏙옙체占쏙옙 占쏙옙티 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쌉된댐옙
        if pParty.GetAvatarIndex() <= uiIdx:
            uiIdx += 1

        pMember = sPartyMember( pParty.GetMemberbyIndex(uiIdx) )
        if pMember:
            hTargetSerialId = Logic_GetAvatarTargetHandle()
            if pMember.hSerial != hTargetSerialId:
                pSobObj = GetNtlSobManager().GetSobObject(pMember.hSerial)
                if pSobObj:
                    Logic_SobTarget(pMember.hSerial, INVALID_BYTE)

    return 1

def ActionScouterUse(self) -> "int":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return False

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_SCOUTER_MODE ):
        return False

    bStatusOn = False

    if pSobAvatar.GetOtherParam().IsScouterOn() == False:
        bStatusOn = True
    else:
        bStatusOn = False

    # send event to avatar status
    CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_STATUS, True, bStatusOn)


    return True


def SetAutoRun(self, bAutoRun) -> None:
    if m_bAutoRun != bAutoRun:
        Logic_SetAutoRun(bAutoRun)

    if bAutoRun == False and m_bMouseAutoRun == True:
        m_bMouseAutoRun = False

    m_bAutoRun = bAutoRun

def ActionPartyShareTargetMarking(self, uiSlot) -> "int":
    if uiSlot < 0 or uiSlot >= NTL_MAX_SHARETARGET_COUNT:
        return False

    hTargetId = Logic_GetAvatarTargetHandle()

    if hTargetId == INVALID_SERIAL_ID:
        return False

    GetDboGlobal().GetGamePacketGenerator().SendPartyShareTargetReq( uiSlot, hTargetId)

    return True

def ActionPartyShareTargetSelect(self, uiSlot) -> "int":
    if uiSlot < 0 or uiSlot >= NTL_MAX_SHARETARGET_COUNT:
        return False

    uiSerialID = Logic_GetShareTargetSerial(uiSlot)
    if uiSerialID == INVALID_SERIAL_ID:
        return False

    # The PickPLObject () method is used to select the target.
    info: "SWorldPickInfo" = None
    PickPLObject(info, 1, 0, 0)

    return True

#
# 순차적으로 파티멤버를 타겟팅한다.
def ActionPartyAutoSelect(self) -> "int":
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
        return True

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_TARGETING ):
        return False

    if Logic_GetActorStateFlags(GetNtlSLGlobal().GetSobAvatar()) & NTL_FSMSF_NOT_INPUT:
        return False

    nSelectIndex = 0
    pParty = GetNtlSLGlobal().GetSobAvatar().GetParty()
    if not pParty or pParty.GetMemberCount() == 0:
        return False

    nSelectIndex = nSelectIndex >= pParty.GetMemberCount() ? 0 : nSelectIndex
    hNewTargetID = pParty.GetMemberbyIndex(nSelectIndex).uiKey
    hTargetSerialId = Logic_GetAvatarTargetHandle()
    if hNewTargetID != hTargetSerialId:
        if GetNtlSobManager().GetSobObject(hNewTargetID):
            Logic_SobTarget(hNewTargetID, INVALID_BYTE)
        else:
            if GetDboGlobal().GetCommunityTarget() != INVALID_SERIAL_ID:
                CNtlSLEventGenerator.CommuTargetRelease(GetDboGlobal().GetCommunityTarget())

            pMember = pParty.GetMemberbyIndex(nSelectIndex)
            CNtlSLEventGenerator.CommuTargetSelect(None, hNewTargetID, pMember.wszMemberName, COMMU_TARGET_PARTY)

        nSelectIndex += 1

    return True
