# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLEventFunc.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLEventFunc.cpp` (6677 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlEventQueue import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from QuestNarrationTable import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# system message
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def SysMsg(self, hSerialId, chMsg, bServerMsg=True */) -> None:
    sSysMsg: "SNtlEventSysMsg" = None
    sSysMsg.hSerialId = hSerialId
    sSysMsg.strMsg = chMsg
    sSysMsg.bServerMsg = bServerMsg

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSysMsg
    msg.pData = void(sSysMsg)

    _SendMsg(msg)

def SysMsg(self, pMsgString, eType=SNtlEventSysStringMsg.TYPE_CHAT_WARN */) -> None:
    sSysMsg: "SNtlEventSysStringMsg" = None
    sSysMsg.szMessage = WCHAR(pMsgString)
    sSysMsg.eType = eType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSysStringMsg
    msg.pData = void(sSysMsg)

    _SendMsg(msg)

def SysMsg(self, pMsgString, eType=SNtlEventSysStringMsg.TYPE_CHAT_WARN */) -> None:
    sSysMsg: "SNtlEventSysStringMsg" = None
    sSysMsg.szMessage = pMsgString
    sSysMsg.eType = eType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSysStringMsg
    msg.pData = void(sSysMsg)

    _SendMsg(msg)

def FormatSysMsg(self, hSerialId, csMsg, bServerMsg, *args) -> None:
    sSysMsg: "SNtlEventFormatSysMsg" = None
    sSysMsg.hSerialID = hSerialId
    sSysMsg.strMsg = csMsg
    sSysMsg.bServerMsg = bServerMsg

    args: "va_list" = None
    va_start( args, bServerMsg )
    sSysMsg.args = args

    msg: "RWS.CMsg" = None
    msg.Id = g_EventFormatSysMsg
    msg.pData = void(sSysMsg)

    _SendMsg(msg)
    va_end( args )

def FormatSysMsg(self, pMsgString, *args) -> None:
    sSysMsg: "SNtlEventFormatSysStringMsg" = None
    sSysMsg.szMessage = pMsgString

    args: "va_list" = None
    va_start( args, pMsgString )
    sSysMsg.args = args

    msg: "RWS.CMsg" = None
    msg.Id = g_EventFormatSysStringMsg
    msg.pData = void(sSysMsg)

    _SendMsg(msg)
    va_end( args )

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# network
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def NetSendError(self, pNetSender) -> None:
    sSendError: "SNtlEventNetSendError" = None
    sSendError.pNetSender = pNetSender

    msg: "RWS.CMsg" = None
    msg.Id = g_EventNetSendError
    msg.pData = void(sSendError)
    _SendMsg(msg)

def NotifySendPacket(self, pPacket) -> None:
    SEND_MSG(g_EventNotifySendPacket, pPacket)

def NotifyReceivePacket(self, pPacket) -> None:
    SEND_MSG(g_EventNotifyReceivePacket, pPacket)

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# world change
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def WorldChange(self, bWorldChange) -> None:
    sWorldChange: "SNtlEventWorldChange" = None
    sWorldChange.bWorldChange = bWorldChange

    SEND_MSG(g_EventWorldChange, sWorldChange)

def CreateWorld(self, bCreate) -> None:
    sCreateWorld: "SNtlEventCreateWorld" = None
    sCreateWorld.bCreate = bCreate

    SEND_MSG(g_EventCreateWorld, sCreateWorld)

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# avatar/camera movement and rotation
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def CameraSmoothingMove(self, bEnable) -> None:
    sCameraSmoothingMove: "SNtlEventCameraSmoothingMove" = None
    sCameraSmoothingMove.bEnable = bEnable

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCameraSmoothingMove
    msg.pData = void(sCameraSmoothingMove)
    _SendMsg(msg)

def CameraShake(self, hSerialId, bLowShakeFlag) -> None:
    pObj = GetNtlSobManager().GetSobObject(hSerialId)
    pActor = CNtlSobActor(pObj)

    sCameraShake: "SNtlEventCameraShake" = None
    sCameraShake.pActor = pActor
    sCameraShake.bLowShakeFlag = bLowShakeFlag

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCameraShake
    msg.pData = void(sCameraShake)
    _SendMsg(msg)

def CameraDash(self, hSerialId, fDashSpeed, vDest) -> None:
    pObj = GetNtlSobManager().GetSobObject(hSerialId)
    pActor = CNtlSobActor(pObj)

    sCameraDash: "SNtlEventCameraDash" = None
    sCameraDash.pActor = pActor
    sCameraDash.fDashSpeed = fDashSpeed
    RwV3dAssignMacro(sCameraDash.vDest, vDest)

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCameraDash
    msg.pData = void(sCameraDash)
    _SendMsg(msg)

def CameraNpc(self, hSerialId) -> None:
    pObj = GetNtlSobManager().GetSobObject(hSerialId)
    pActor = CNtlSobActor(pObj)

    GetNtlSLGlobal().SetNpcFacingHandle(hSerialId)  # set facing
    API_GetSLPacketGenerator().SendCharTargetFacing(hSerialId, True)

    sCameraNpc: "SNtlEventCameraNpc" = None
    sCameraNpc.pActor = pActor

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCameraNpc
    msg.pData = void(sCameraNpc)
    _SendMsg(msg)

def CameraDB(self, hSerialId) -> None:
    pObj = GetNtlSobManager().GetSobObject(hSerialId)
    pActor = CNtlSobActor(pObj)

    sCameraDB: "SNtlEventCameraDB" = None
    sCameraDB.pActor = pActor

    SEND_MSG(g_EventCameraDB, sCameraDB)

# time machine test camera
def CameraTimeMachine(self, hSerialID) -> None:
    pObj = GetNtlSobManager().GetSobObject(hSerialID)
    sCameraTM: "SNtlEventCameraTimeMachine" = None
    sCameraTM.pObject = pObj

    SEND_MSG(g_EventCameraTimeMachine, sCameraTM)

def CameraExplosion(self, hSerialID, uiExplosionId) -> None:
    pObject = GetNtlSobManager().GetSobObject( hSerialID )

    sExplosion: "SNtlEventCameraExplosion" = None
    sExplosion.pObject = pObject
    sExplosion.uiExplosionId = uiExplosionId

    SEND_MSG(g_EventCameraExplosion, sExplosion)

def CameraTimeMachineArrive(self, bStart, hSerialID) -> None:
    pObject = GetNtlSobManager().GetSobObject( hSerialID )

    sTMArrive: "SNtlEventCameraTimeMachineArrive" = None
    sTMArrive.bStart = bStart
    sTMArrive.pObject = pObject

    SEND_MSG(g_EventCameraTimeMachineArrive, sTMArrive)

def CameraKnockDownMatrix(self, hSerialID, fLifeTime) -> None:
    pActor = GetNtlSobManager().GetSobObject( hSerialID )

    sKDMatrix: "SNtlEventCameraKnockDownMatrix" = None
    sKDMatrix.pActor = pActor
    sKDMatrix.fLifeTime = fLifeTime

    SEND_MSG(g_EventCameraKnockDownMatrix, sKDMatrix)

def CameraDirectNodeClear(self) -> None:
    pass  # TODO(snake): port the rest of this


def CameraDirectSplineNode(self, fDelayTime, vStartPos, vEndPos, vLookAtPos, byDirectLookAtType, pKey) -> None:
    sCameraDTSplineNode: "SNtlEventCameraDTSplineNode" = None
    sCameraDTSplineNode.fDelayTime = fDelayTime
    RwV3dAssignMacro(sCameraDTSplineNode.vStartPos, vStartPos)
    RwV3dAssignMacro(sCameraDTSplineNode.vEndPos, vEndPos)
    sCameraDTSplineNode.vLookAtPos = vLookAtPos
    sCameraDTSplineNode.byDirectLookAtType = byDirectLookAtType

    if pKey:
        strcpy_s(sCameraDTSplineNode.chKey, NTL_MAX_DIRECT_NAME, pKey)

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCameraDTSplineNode
    msg.pData = void(sCameraDTSplineNode)
    _SendMsg(msg)

# switch to free camera
def CameraFree(self) -> None:
    SEND_MSG(g_EventCameraFree, None)

# switch to first person camera
def CameraFPS(self, vCurrLookAt, vTargetLookAt) -> None:
    data: "SNtlEventCameraFPS" = None
    data.vCurrLookAt = vCurrLookAt
    data.vTargetLookAt = vTargetLookAt

    SEND_MSG(g_EventCameraFPS, data)

# switch to bus camera
def CameraBus(self, pActor) -> None:
    data: "SNtlEventCameraControlBus" = None
    data.pActor = pActor

    SEND_MSG(g_EventCameraBus, data)

def CameraControlDelete(self, byControllerType) -> None:
    sCameraDelete: "SNtlEventCameraControlDelete" = None
    sCameraDelete.byControllerType = byControllerType

    SEND_MSG(g_EventCameraControlDelete, sCameraDelete)



#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# action mapping
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def ActionMapHalt(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapHalt
    msg.pData = None
    _SendMsg(msg)

def ActionMapJump(self, uiMoveFlags) -> None:
    sJump: "SNtlEventActionMapJump" = None
    sJump.uiMoveFlags = uiMoveFlags

    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapJump
    msg.pData = void(sJump)
    _SendMsg(msg)

def ActionMapAirJump(self, uiMoveFlags) -> None:
    sJump: "SNtlEventActionMapAirJump" = None
    sJump.uiMoveFlags = uiMoveFlags

    SEND_MSG(g_EventActionMapAirJump, sJump)

def ActionMapCharging(self, bStartOrEnd) -> None:
    sCharging: "SNtlEventActionMapCharging" = None
    sCharging.bStartOrEnd = bStartOrEnd

    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapCharging
    msg.pData = void(sCharging)
    _SendMsg(msg)

def ActionMapBlocking(self, bStartOrEnd) -> None:
    sBlocking: "SNtlEventActionMapBlocking" = None
    sBlocking.bStartOrEnd = bStartOrEnd

    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapBlocking
    msg.pData = void(sBlocking)
    _SendMsg(msg)

def ActionMapSitAndStand(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapSitAndStand
    msg.pData = None
    _SendMsg(msg)

def ActionMapSkillUse(self, hSerialId, bExistTarget, hTargetSerialId, hSkillSerialId, fFollowRange, bySkillSlotIdx, byRpBonusType, skillTblidx) -> None:

    sSkillUse: "SNtlEventActionMapSkillUse" = None
    sSkillUse.hSerialId = hSerialId
    sSkillUse.bExistTarget = bExistTarget
    sSkillUse.hTargetSerialId = hTargetSerialId
    sSkillUse.hSkillSerialId = hSkillSerialId
    sSkillUse.fFollowRange = fFollowRange
    sSkillUse.bySkillSlotIdx = bySkillSlotIdx
    sSkillUse.byRpBonusType = byRpBonusType
    sSkillUse.skillTblidx = skillTblidx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapSkillUse
    msg.pData = void(sSkillUse)
    _SendMsg(msg)

def ActionMapSocialUse(self, uiTblId) -> None:
    sSocialUse: "SNtlEventActionMapSocialUse" = None
    sSocialUse.uiTblId = uiTblId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapSocialUse
    msg.pData = void(sSocialUse)
    _SendMsg(msg)

def ActionMapPrivateShopOpen(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapPrivateShopOpen
    msg.pData = void(None)

    _SendMsg(msg)

def ActionMapHTBUse(self, hSerialId, hTargetSerialId, hHTBSerialId, fFollowRange, byHTBSlotIdx) -> None:
    sHTBUse: "SNtlEventActionMapHTBUse" = None
    sHTBUse.hSerialId = hSerialId
    sHTBUse.hTargetSerialId = hTargetSerialId
    sHTBUse.hSkillSerialId = hHTBSerialId
    sHTBUse.fFollowRange = fFollowRange
    sHTBUse.bySkillSlotIdx = byHTBSlotIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapHTBUse
    msg.pData = void(sHTBUse)
    _SendMsg(msg)

def ActionMapItemUse(self, hSerialId, hTargetSerialId, byPlace, byPos, byCastingTime, hRefObject, byKeyPlace, byKeyPos) -> None:
    sItemUse: "SNtlEventActionMapItemUse" = None
    sItemUse.hSerialId = hSerialId
    sItemUse.hTargetSerialId = hTargetSerialId
    sItemUse.byPlace = byPlace
    sItemUse.byPos = byPos
    sItemUse.byCastingTime = byCastingTime
    sItemUse.hRefObject = hRefObject
    sItemUse.byKeyPlace = byKeyPlace
    sItemUse.byKeyPos = byKeyPos


    SEND_MSG(g_EventActionMapItemUse, sItemUse)

def ActionMapAutoFollow(self, hTargetSerialId) -> None:
    sAutoFollow: "SNtlEventActionMapAutoFollow" = None
    sAutoFollow.hTargetSerialId = hTargetSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventActionMapAutoFollow
    msg.pData = void(sAutoFollow)
    _SendMsg(msg)

def ActionMapDice(self) -> None:
    SEND_MSG(g_EventActionMapDice, None)

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# simulation object event
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


def SobShowNfy(self, hSerialId, bVisible) -> None:
    sShowNfy: "SNtlEventSobShowNfy" = None
    sShowNfy.hSerialId = hSerialId
    sShowNfy.bShow = bVisible

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobShowNfy
    msg.pData = void(sShowNfy)
    _SendMsg(msg)


def TerrainClick(self, vPickPos, bServerSend=True*/) -> None:
    sTerrainClick: "SNtlEventTerrainClick" = None
    RwV3dAssignMacro(sTerrainClick.vPickPos, vPickPos)
    sTerrainClick.bServerSend = bServerSend

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTerrainClick
    msg.pData = void(sTerrainClick)
    _SendMsg(msg)

def SobTargetSelect(self, hSerialId, bFollow=False*/) -> "RwBool":
    pObj = GetNtlSobManager().GetSobObject( hSerialId )
    if pObj and pObj.GetClassID() == SLCLASS_VEHICLE:
        hSerialId = pObj.GetOwnerID()

    sSobTargetSelect: "SNtlEventSobTargetSelect" = None
    sSobTargetSelect.bSuccess = True
    sSobTargetSelect.hSerialId = hSerialId
    sSobTargetSelect.bFollow = bFollow

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobTargetSelect
    msg.pData = void(sSobTargetSelect)
    _SendMsg(msg)

    return sSobTargetSelect.bSuccess

def SobTargetSelectRelease(self, hSerialId) -> None:
    pObj = GetNtlSobManager().GetSobObject( hSerialId )
    if pObj and pObj.GetClassID() == SLCLASS_VEHICLE:
        hSerialId = pObj.GetOwnerID()

    sSobTargetSelectRelease: "SNtlEventSobTargetSelectRelease" = None
    sSobTargetSelectRelease.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobTargetSelectRelease
    msg.pData = void(sSobTargetSelectRelease)
    _SendMsg(msg)

def SobAttackMarkRelease(self, hSerialId) -> None:
    sSobAttackMarkRelease: "SNtlEventSobAttackMarkRelease" = None
    sSobAttackMarkRelease.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobAttackMarkRelease
    msg.pData = void(sSobAttackMarkRelease)
    _SendMsg(msg)

def SobAttackSelect(self, hSerialId) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    pActor = GetNtlSobManager().GetSobObject(hSerialId)

    # -- targeting shit
    Logic_SobTarget(hSerialId, 0)  # null coz we dont wanna follow in there
    #SERIAL_HANDLE hCurTarget = pAvatar->GetTargetID();
    #if (hCurTarget != INVALID_SERIAL_ID && hCurTarget != hSerialId)
    #	CNtlSLEventGenerator::SobTargetSelectRelease(hCurTarget);

    #pAvatar->SetTargetID(hSerialId);
    #CNtlSLEventGenerator::SobTargetSelect(hSerialId);
    #
    #API_GetSLPacketGenerator()->SendCharTargetSelect(hSerialId);
    # --

    sSobAttackSelect: "SNtlEventSobAttackSelect" = None
    sSobAttackSelect.hSerialId = hSerialId
    sSobAttackSelect.pSobActor = pActor

    SEND_MSG(g_EventSobAttackSelect, sSobAttackSelect)

def SobGotFocus(self, hSerialId) -> None:
    sSobGotFocus: "SNtlEventSobGotFocus" = None
    sSobGotFocus.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobGotFocus
    msg.pData = void(sSobGotFocus)
    _SendMsg(msg)

def SobLostFocus(self, hSerialId) -> None:
    sSobLostFocus: "SNtlEventSobLostFocus" = None
    sSobLostFocus.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobLostFocus
    msg.pData = void(sSobLostFocus)
    _SendMsg(msg)

def KeyboardMove(self, byMoveFlags, bAvatarAngleChange, fAvatarAngleY) -> None:
    if Logic_IsDirectMode(GetNtlSLGlobal().GetSobAvatar()):
        return

    sKeyboardMove: "SNtlEventKeyboardMove" = None
    sKeyboardMove.byMoveFlags = byMoveFlags
    sKeyboardMove.bAvatarAngleChange = bAvatarAngleChange
    sKeyboardMove.fAvatarAngleY = fAvatarAngleY

    SEND_MSG(g_EventKeyboardMove, sKeyboardMove)


def KeyboardMoveStop(self) -> None:
    if Logic_IsDirectMode(GetNtlSLGlobal().GetSobAvatar()):
        return

    sKeyboardMove: "SNtlEventKeyboardMove" = None

    SEND_MSG(g_EventKeyboardMoveStop, sKeyboardMove)

def MouseDashMove(self, vPickPos, fLimitDist) -> None:
    sMouseDashMove: "SNtlEventMouseDashMove" = None
    RwV3dAssignMacro(sMouseDashMove.vPickPos, vPickPos)
    sMouseDashMove.fLimitDist = fLimitDist

    SEND_MSG(g_EventMouseDashMove, sMouseDashMove)


def KeyboardDashMove(self, uiMoveFlags) -> None:
    sKeyboardDashMove: "SNtlEventKeyboardDashMove" = None
    sKeyboardDashMove.uiMoveFlags = uiMoveFlags

    SEND_MSG(g_EventKeyboardDashMove, sKeyboardDashMove)

def AirDashMove(self, bMouse, pvPickPos, uiMoveFlags, bUpdateMove=True*/) -> None:
    sDashMove: "SNtlEventAirDashMove" = None

    if bMouse:
        RwV3dAssignMacro(sDashMove.vPickPos, pvPickPos)
    else:
        sDashMove.vPickPos.x = 0.
        sDashMove.vPickPos.y = 0.
        sDashMove.vPickPos.z = 0.

    sDashMove.uiMoveFlags = uiMoveFlags
    sDashMove.bMouse = bMouse
    sDashMove.bUpdateMove = bUpdateMove

    SEND_MSG(g_EventAirDashMove, sDashMove)

def AirAccelMove(self, byMoveDirection, bUpdateMove=True*/) -> None:
    sMove: "SNtlEventAirAccelMove" = None

    sMove.byMoveDirection = byMoveDirection
    sMove.bUpdateMove = bUpdateMove

    SEND_MSG(g_EventAirAccelMove, sMove)

def AvatarAirUpDown(self, byUpDown) -> None:
    sData: "SNtlEventAvatarAirUpDown" = None
    sData.byUpDown = byUpDown

    SEND_MSG(g_EventAvatarAirUpDown, sData)

def InputChagneHeading(self, bSmoothing, fDeltaAngleY, bSetAngleX, fDeltaAngleX, bSuccess) -> None:
    sChangeHeading: "SNtlEventInputChangeHading" = None
    sChangeHeading.bSuccess = True
    sChangeHeading.bSoothing = bSmoothing
    sChangeHeading.fDeltaAngleY = fDeltaAngleY

    sChangeHeading.bSetAngleX = bSetAngleX
    sChangeHeading.fDeltaAngleX = -fDeltaAngleX

    msg: "RWS.CMsg" = None
    msg.Id = g_EventInputChangeHeading
    msg.pData = void(sChangeHeading)
    _SendMsg(msg)

    bSuccess = sChangeHeading.bSuccess


def SobAvatarCreate(self, uiClassId, hSerialId, pCharState, bUIAvatarCreate=False*/) -> None:
    sSobCreate: "SNtlEventSobAvatarCreate" = None

    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.pCharState = pCharState
    sSobCreate.bUIAvatarCreate = bUIAvatarCreate
    sSobCreate.pSobObj = 0

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobPlayerCreate(self, uiClassId, hSerialId, vLoc, vDir, pPcBrief, pCharState, bIsClientCreate=False */) -> None:
    sSobCreate: "SNtlEventSobPlayerCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    RwV3dAssignMacro(sSobCreate.vLoc, vLoc)
    RwV3dAssignMacro(sSobCreate.vDir, vDir)
    sSobCreate.pPcBrief = pPcBrief
    sSobCreate.pCharState = pCharState
    sSobCreate.pSobObj = 0
    sSobCreate.bIsClientCreate = bIsClientCreate

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobMonsterCreate(self, uiClassId, hSerialId, vLoc, vDir, pMobBrief, pCharState, bIsClientCreate=False */) -> None:
    sSobCreate: "SNtlEventSobMonsterCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    RwV3dAssignMacro(sSobCreate.vLoc, vLoc)
    RwV3dAssignMacro(sSobCreate.vDir, vDir)
    sSobCreate.pCharState = pCharState
    sSobCreate.pMobBrief = pMobBrief
    sSobCreate.bIsClientCreate = bIsClientCreate

    sSobCreate.pSobObj = 0

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobNpcCreate(self, uiClassId, hSerialId, vLoc, vDir, pNpcBrief, pCharState, bNameCreate, bIsClientCreate=False */) -> None:
    sSobCreate: "SNtlEventSobNpcCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    RwV3dAssignMacro(sSobCreate.vLoc, vLoc)
    RwV3dAssignMacro(sSobCreate.vDir, vDir)
    sSobCreate.pCharState = pCharState
    sSobCreate.pNpcBrief = pNpcBrief
    sSobCreate.bCreateName = bNameCreate
    sSobCreate.bIsClientCreate = bIsClientCreate

    sSobCreate.pSobObj = 0

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobPetCreate(self, uiClassId, hSerialId, vLoc, vDir, bOwnerAvatar, uPetBrief, pCharState) -> None:
    sSobCreate: "SNtlEventSobPetCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    RwV3dAssignMacro(sSobCreate.vLoc, vLoc)
    RwV3dAssignMacro(sSobCreate.vDir, vDir)
    sSobCreate.pCharState = pCharState
    sSobCreate.bOwnerAvatar = bOwnerAvatar
    sSobCreate.uPetBrief = uPetBrief

    sSobCreate.pSobObj = 0

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

# Remove custom mascot creation - mascots should be created through existing system

def SobWorldItemCreate(self, uiClassId, hSerialId, vLoc, eObjType, pBrief, pState, pItemOptionSet) -> None:
    sWorldItemCreate: "SNtlEventSobWorldItemCreate" = None
    sWorldItemCreate.uiClassId = uiClassId
    sWorldItemCreate.hSerialId = hSerialId
    RwV3dAssignMacro( sWorldItemCreate.vLoc, vLoc )
    sWorldItemCreate.eObjType = eObjType
    sWorldItemCreate.pBrief = pBrief
    sWorldItemCreate.pState = pState
    sWorldItemCreate.pItemOptionSet = pItemOptionSet
    sWorldItemCreate.pSobObj = 0

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void( sWorldItemCreate )
    _SendMsg( msg )

    return sWorldItemCreate.pSobObj

def SobDropItemInfoCreate(self, hSerialId) -> None:
    sDropItemInfoCreate: "SNtlEventSobDropItemInfoCreate" = None
    sDropItemInfoCreate.hSerialId = hSerialId

    sDropItemInfoCreate.pSobObj = 0

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreateDropItemInfo
    msg.pData = void(sDropItemInfoCreate)
    _SendMsg(msg)

    return sDropItemInfoCreate.pSobObj

def SobSlotItemCreate(self, pParentSobItem, uiClassId, hSerialId, uiItemTblId, sOptionSet, byPlace, bySlotIdx, byStackCount, byRank, byGrade, byDur, bNeedToIdentify, bCreateItemModel, byBattleAttribute, byRestrictState, wszMaker, byDurationType, StartTime, EndTime) -> None:
    sSobCreate: "SNtlEventSobItemCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.pSobObj = 0
    sSobCreate.pParentSobObj = pParentSobItem
    sSobCreate.uiItemTblId = uiItemTblId
    sSobCreate.sOptionSet = sOptionSet
    memcpy(sSobCreate.sOptionSet, sOptionSet, len(sITEM_OPTION_SET))
    sSobCreate.byPlace = byPlace
    sSobCreate.bySlotIdx = bySlotIdx
    sSobCreate.byStackCount = byStackCount
    sSobCreate.byRank = byRank
    sSobCreate.byGrade = byGrade
    sSobCreate.byDur = byDur
    sSobCreate.bNeedToIdentify = bNeedToIdentify
    sSobCreate.bCreateItemModel = bCreateItemModel
    sSobCreate.byBattleAttribute = byBattleAttribute
    sSobCreate.byRestrictState = byRestrictState
    sSobCreate.wszMaker = wszMaker
    sSobCreate.byDurationType = byDurationType
    sSobCreate.StartTime = StartTime
    sSobCreate.EndTime = EndTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobQuestItemCreate(self, uiClassId, hSerialId, uiQuestItemTblId, bySlotIdx, byStackCount) -> None:
    sSobCreate: "SNtlEventSobQuestItemCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.pSobObj = 0
    sSobCreate.uiQuestItemTblId = uiQuestItemTblId
    sSobCreate.bySlotIdx = bySlotIdx
    sSobCreate.byStackCount = byStackCount

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobStatusCreate(self, uiClassId, uiCurrHp, uiDamage, uiFillHp, uiFillMp, uiFillCp, bDamage) -> None:
    sSobCreate: "SNtlEventSobStatusCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = INVALID_SERIAL_ID
    sSobCreate.pSobObj = 0
    sSobCreate.bDamage = bDamage
    sSobCreate.uiCurrHp = uiCurrHp
    sSobCreate.uiDamage = uiDamage
    sSobCreate.uiFillHp = uiFillHp
    sSobCreate.uiFillMp = uiFillMp
    sSobCreate.uiFillCp = uiFillCp

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobTriggerObject(self, uiClassId, hSerialId, uiTblId, vLoc, pPLEntity) -> None:
    sSobCreate: "SNtlEventSobTriggerObjectCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.uiTriggerObjectTblid = uiTblId
    sSobCreate.vLoc = vLoc
    sSobCreate.pPLEntity = pPLEntity

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobDynamicObject(self, hOwner, uiClassId, hSerialId, byType, uiTblId, vLoc, byState) -> None:
    sSobCreate: "SNtlEventSobDynamicObjectCreate" = None
    sSobCreate.hOwner = hOwner
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.uiTableIndexForType = uiTblId
    sSobCreate.byType = byType
    sSobCreate.vLoc = vLoc
    sSobCreate.byState = byState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobEventObjectCreate(self, uiClassId, hSerialId, pPLEntity) -> None:
    sSobCreate: "SNtlEventSobEventObjectCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.pPlEntity = pPLEntity

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj


def SobProjectileCreate(self, uiClassId, hOwnerSerialId, hTargetSerialId, uiBehavior, byShotType, fSpeed, bLeftHand, bCreateHitStuffEffect, pBoneName, pEffKey, fTargetHeight, pProjExtData, fWeightElapsedValue=1.0*/) -> None:
    sSobCreate: "SNtlEventSobProjectileCreate" = None
    sSobCreate.chBoneName[0] = 0
    sSobCreate.chEffName[0] = 0

    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = INVALID_SERIAL_ID
    sSobCreate.pSobObj = 0
    sSobCreate.hOwnerSerialId = hOwnerSerialId
    sSobCreate.hTargetSerialId = hTargetSerialId
    sSobCreate.uiBehavior = uiBehavior
    sSobCreate.byShotType = byShotType
    sSobCreate.fSpeed = fSpeed
    sSobCreate.bLeftHand = bLeftHand
    sSobCreate.bCreateHitStuffEffect = bCreateHitStuffEffect
    if pBoneName and strlen(pBoneName) > 0:
        strcpy_s(sSobCreate.chBoneName, NTL_MAX_BONE_NAME, pBoneName)
    if pEffKey and strlen(pEffKey) > 0:
        strcpy_s(sSobCreate.chEffName, NTL_MAX_EFFECT_NAME, pEffKey)

    sSobCreate.fTargetHeight = fTargetHeight
    sSobCreate.pProjExtData = pProjExtData
    sSobCreate.fWeightElapsedValue = fWeightElapsedValue

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobSkillCreate(self, uiOwnerID, uiClassId, hSerialId, uiSkillTblId, bySlodIdx, byRpBonusType, bRPBonusAutoMode, iExp, uiRemainTime=0 */) -> None:
    sSobCreate: "CNtlEventSobSkillCreate" = None
    sSobCreate.uiOwnerID = uiOwnerID
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.pSobObj = 0
    sSobCreate.uiSkillTblId = uiSkillTblId
    sSobCreate.bySlodIdx = bySlodIdx
    sSobCreate.byRPBonusType = byRpBonusType
    sSobCreate.bRPBonusAutoMode = bRPBonusAutoMode
    sSobCreate.iExp = iExp
    sSobCreate.uiRemainTime = uiRemainTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobHTBSkillCreate(self, uiOwnerID, uiClassId, hSerialId, uiHTBTblId, bySlotIdx, uiRemainTime=0 */) -> None:
    sSobCreate: "SNtlEventSobHTBSkillCreate" = None
    sSobCreate.uiOwnerID = uiOwnerID
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.pSobObj = 0
    sSobCreate.uiHTBSkillTblId = uiHTBTblId
    sSobCreate.bySlotIdx = bySlotIdx
    sSobCreate.uiRemainTime = uiRemainTime


    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobActionSkillCreate(self, uiClassId, hSerialId, uiActionTblId, bySlotIdx) -> None:
    sSobCreate: "SNtlEventSobActionSkillCreate" = None

    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.pSobObj = 0
    sSobCreate.uiActionSkillTblId = uiActionTblId
    sSobCreate.bySlotIdx = bySlotIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobBuffCreate(self, uiClassId, hSerialId, byBuffIndex, byBuffType, uiTblId, uiRemainTime, uiKeepTime, aBuffParameter, bActive) -> None:
    sSobCreate: "CNtlEventSobBuffCreate" = None
    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = hSerialId
    sSobCreate.pSobObj = 0
    sSobCreate.byBuffType = byBuffType
    sSobCreate.uiTblId = uiTblId
    sSobCreate.uiRemainTime = uiRemainTime
    sSobCreate.uiKeepTime = uiKeepTime
    sSobCreate.byBuffIndex = byBuffIndex
    sSobCreate.bActive = bActive

    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        memcpy(sSobCreate.aBuffParameter[i], aBuffParameter[i], len(sDBO_BUFF_PARAMETER))


    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobVehicleCreate(self, uiClassId, pCharState, vLoc, vDir, uiVehicleTblIdx, bForChild, bOwnerAvatar) -> None:
    sSobCreate: "SNtlEventSobVehicleCreate" = None

    sSobCreate.uiClassId = uiClassId
    sSobCreate.hSerialId = INVALID_SERIAL_ID
    sSobCreate.pCharState = pCharState
    sSobCreate.vLoc = vLoc
    sSobCreate.vDir = vDir
    sSobCreate.uiVehicleTblIdx = uiVehicleTblIdx
    sSobCreate.bForChild = bForChild
    sSobCreate.bOwnerAvatar = bOwnerAvatar

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCreate
    msg.pData = void(sSobCreate)
    _SendMsg(msg)

    return sSobCreate.pSobObj

def SobDelete(self, hSerialId) -> None:
    sSobDelete: "SNtlEventSobDelete" = None
    sSobDelete.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobDelete
    msg.pData = void(sSobDelete)
    _SendMsg(msg)

def SobDeletePostMsg(self, hSerialId) -> None:
    sSobDelete: "SNtlEventSobDelete" = None
    sSobDelete.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobDelete
    msg.pData = void(sSobDelete)
    PostMsg( msg, void(sSobDelete), len(SNtlEventSobDelete) )

def SobSummonPetSpawnSync(self, hSerialId, hPetSerialId) -> None:
    sSobSummonPet: "SNtlEventSobSummonPetSpawnSync" = None
    sSobSummonPet.hSerialId = hSerialId
    sSobSummonPet.hPetSerialId = hPetSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSummonPetSpawnSync
    msg.pData = void(sSobSummonPet)
    _SendMsg(msg)

def SobPetSkillInfo(self, bySkillCount, pSkillInfoPet) -> None:
    sPetSkillInfo: "SNtlEventSobPetSkillInfo" = None
    sPetSkillInfo.bySkillCount = bySkillCount
    memcpy( sPetSkillInfo.aSkillInfo, pSkillInfoPet, bySkillCount*len(sSKILL_INFO_PET) )

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobPetSkillInfo
    msg.pData = void(sPetSkillInfo)
    _SendMsg(msg)


def SobMove(self, hSerialId, byMoveFlags, byFormFlag, vCurrLoc, vDir, uiTimeStamp) -> None:
    sSobMove: "SNtlEventSobMove" = None
    sSobMove.hSerialId = hSerialId
    sSobMove.bMouseMove = False
    sSobMove.vCurrLoc = vCurrLoc
    sSobMove.vDir = vDir
    sSobMove.byMoveFlags = byMoveFlags
    sSobMove.byFormFlag = byFormFlag
    sSobMove.uiTimeStamp = uiTimeStamp
    sSobMove.byPathNodeNum = 0
    sSobMove.pPathNode = None

    SEND_MSG(g_EventSobMove, sSobMove)

def SobMoveSync(self, hSerialId, vCurLoc, vCurDir, dwTimeStamp) -> None:
    sMoveSync: "SNtlEventSobMoveSync" = None
    sMoveSync.hSerialId = hSerialId
    sMoveSync.vLoc = vCurLoc
    sMoveSync.vDir = vCurDir
    sMoveSync.dwTimeStamp = dwTimeStamp

    SEND_MSG(g_EventSobMoveSync, sMoveSync)

def SobMoveCollision(self, hSerialId, vCurLoc, vCurDir, vDirForced, fForcedSpeed) -> None:
    sMoveCollision: "SNtlEventSobMoveCollision" = None
    sMoveCollision.hSerialId = hSerialId
    sMoveCollision.vLoc = vCurLoc
    sMoveCollision.vDir = vCurDir
    sMoveCollision.vDirForced = vDirForced
    sMoveCollision.fForcedSpeed = fForcedSpeed

    SEND_MSG(g_EventSobMoveCollision, sMoveCollision)

def SobMoveCollisionEnd(self, hSerialId, vCurLoc) -> None:
    sMoveCollisionEnd: "SNtlEventSobMoveCollisionEnd" = None
    sMoveCollisionEnd.hSerialId = hSerialId
    sMoveCollisionEnd.vLoc = vCurLoc

    SEND_MSG(g_EventSobMoveCollisionEnd, sMoveCollisionEnd)

def SobChangeHeading(self, hSerialId, vDir) -> None:
    sChangeHeading: "SNtlEventSobChangeHeading" = None
    sChangeHeading.hSerialId = hSerialId
    sChangeHeading.vDir = vDir

    SEND_MSG(g_EventSobChangeHeading, sChangeHeading)

def SobSplineMove(self, hSerialId, bGroundCheck, bRunMove, pSplineName, vStartPos) -> None:
    sSobSplineMove: "SNtlEventSobSplineMove" = None
    sSobSplineMove.hSerialId = hSerialId
    sSobSplineMove.bGroundCheck = bGroundCheck
    sSobSplineMove.bRunMove = bRunMove
    sSobSplineMove.pSplineName = pSplineName
    sSobSplineMove.vStartPos = vStartPos

    SEND_MSG(g_EventSobSplineMove, sSobSplineMove)

def SobMoveStop(self, hSerialId, vCurrLoc, vDir, uiTimeStamp) -> None:
    sSobMoveStop: "SNtlEventSobMoveStop" = None

    sSobMoveStop.hSerialId = hSerialId
    sSobMoveStop.vLoc = vCurrLoc
    sSobMoveStop.vDir = vDir

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobMoveStop
    msg.pData = void(sSobMoveStop)
    _SendMsg(msg)

def SobDestMove(self, hSerialId, byFormFlag, vCurrLoc, vDest, uiTimeStamp, byPathNodeNum=0*/, pPathNode=None*/) -> None:
    sSobMove: "SNtlEventSobMove" = None
    sSobMove.hSerialId = hSerialId
    sSobMove.bMouseMove = True
    sSobMove.vCurrLoc = vCurrLoc
    sSobMove.vLoc = vDest
    sSobMove.byFormFlag = byFormFlag
    sSobMove.uiTimeStamp = uiTimeStamp
    sSobMove.byPathNodeNum = byPathNodeNum
    sSobMove.pPathNode = pPathNode

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobMove
    msg.pData = void(sSobMove)
    _SendMsg(msg)

def SobSecondDestMove(self, hSerialId, byFormFlag, vCurrLoc, vDest, vSecondDest, uiTimeStamp) -> None:
    sSobSecondDestMove: "SNtlEventSobSecondDestMove" = None
    sSobSecondDestMove.hSerialId = hSerialId
    sSobSecondDestMove.byFormFlag = byFormFlag
    sSobSecondDestMove.vCurrLoc = vCurrLoc
    sSobSecondDestMove.vLoc = vDest
    sSobSecondDestMove.vSecondDest = vSecondDest
    sSobSecondDestMove.uiTimeStamp = uiTimeStamp

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSecondDestMove
    msg.pData = void(sSobSecondDestMove)
    _SendMsg(msg)

def SobDirectionFloat(self, hSerialId, byMoveFlags) -> None:
    sFloat: "SNtlEventSobDirectionFloat" = None
    sFloat.hSerialId = hSerialId
    sFloat.byMoveFlags = byMoveFlags

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobDirectionFloat
    msg.pData = void(sFloat)
    _SendMsg(msg)

def SobAdjustMovePosition(self, hSerialId, vAdjustPos) -> None:
    sSobAdjustMovePos: "SNtlEventSobAdjustMovePosition" = None
    sSobAdjustMovePos.hSerialId = hSerialId
    sSobAdjustMovePos.vAdjustPos = vAdjustPos

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobAdjustMovePosition
    msg.pData = void(sSobAdjustMovePos)
    _SendMsg(msg)

def SobDash(self, hSerialId, vDest, byMoveFlags, uiTimeStamp) -> None:
    sSobDash: "SNtlEventSobDash" = None

    sSobDash.hSerialId = hSerialId
    sSobDash.vDest = vDest
    sSobDash.byMoveFlags = byMoveFlags
    sSobDash.uiTimeStamp = uiTimeStamp

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobDash
    msg.pData = void(sSobDash)
    _SendMsg(msg)

def SobFollowMove(self, hSerialId, hTargetSerialId, byFormFlag, vCurrLoc, fFollowRange, byReason, uiTimeStamp) -> None:
    sSobFollowMove: "SNtlEventSobFollowMove" = None
    sSobFollowMove.hSerialId = hSerialId
    sSobFollowMove.hTargetSerialId = hTargetSerialId
    sSobFollowMove.byFormFlag = byFormFlag
    sSobFollowMove.vCurrLoc = vCurrLoc
    sSobFollowMove.fFollowRange = fFollowRange
    sSobFollowMove.byReason = byReason
    sSobFollowMove.uiTimeStamp = uiTimeStamp

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobFollowMove
    msg.pData = void(sSobFollowMove)
    _SendMsg(msg)


def SobAdjustMovement(self, hSerialId, vDest, vHeading) -> None:
    sSobAdjustMove: "SNtlEventSobAdjustMove" = None
    sSobAdjustMove.hSerialId = hSerialId
    sSobAdjustMove.vDest = vDest
    sSobAdjustMove.vHeading = vHeading

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobAdjustMove
    msg.pData = void(sSobAdjustMove)
    _SendMsg(msg)

def SobItemAdd(self, hSerialId, hItemSerialId, uiItemTblId, sOptionSet, byPlace, bySlotIdx, byStackCount, byRank, byGrade, byDur, byMaxDur, bNeedToIdentify, byBattleAttribute, byRestrictState, wszMaker, byDurationType, StartTime, EndTime) -> None:
    sSobItemAdd: "SNtlEventSobItemAdd" = None

    sSobItemAdd.hSerialId= hSerialId
    sSobItemAdd.hItemSerialId = hItemSerialId
    memcpy(sSobItemAdd.sOptionSet, sOptionSet, len(sITEM_OPTION_SET))
    sSobItemAdd.uiItemTblId = uiItemTblId
    sSobItemAdd.byPlace = byPlace
    sSobItemAdd.bySlotIdx = bySlotIdx
    sSobItemAdd.byStackCount = byStackCount
    sSobItemAdd.byRank = byRank
    sSobItemAdd.byGrade = byGrade
    sSobItemAdd.byDur = byDur
    sSobItemAdd.byMaxDur = byMaxDur
    sSobItemAdd.bNeedToIdentify = bNeedToIdentify
    sSobItemAdd.byBattleAttribute = byBattleAttribute
    sSobItemAdd.byRestrictState = byRestrictState
    sSobItemAdd.wszMaker = wszMaker
    sSobItemAdd.byDurationType = byDurationType
    sSobItemAdd.StartTime = StartTime
    sSobItemAdd.EndTime = EndTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobItemAdd
    msg.pData = void(sSobItemAdd)
    _SendMsg(msg)

def SobItemUpdate(self, hSerialId, hItemSerialId, uiItemTblId, sOptionSet, byPlace, bySlotIdx, byStackCount, byRank, byGrade, byDur, byMaxDur, bNeedToIdentify, byBattleAttribute, byRestrictState, wszMaker, byDurationType, StartTime, EndTime) -> None:
    sSobItemUpdate: "SNtlEventSobItemUpdate" = None

    sSobItemUpdate.hSerialId= hSerialId
    sSobItemUpdate.hItemSerialId = hItemSerialId
    sSobItemUpdate.uiItemTblId = uiItemTblId
    memcpy(sSobItemUpdate.sOptionSet, sOptionSet, len(sITEM_OPTION_SET))
    sSobItemUpdate.byPlace = byPlace
    sSobItemUpdate.bySlotIdx = bySlotIdx
    sSobItemUpdate.byStackCount = byStackCount
    sSobItemUpdate.byRank = byRank
    sSobItemUpdate.byGrade = byGrade
    sSobItemUpdate.byDur = byDur
    sSobItemUpdate.byMaxDur = byMaxDur
    sSobItemUpdate.bNeedToIdentify = bNeedToIdentify
    sSobItemUpdate.byBattleAttribute = byBattleAttribute
    sSobItemUpdate.byRestrictState = byRestrictState
    sSobItemUpdate.wszMaker = wszMaker
    sSobItemUpdate.byDurationType = byDurationType
    sSobItemUpdate.StartTime = StartTime
    sSobItemUpdate.EndTime = EndTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobItemUpdate
    msg.pData = void(sSobItemUpdate)
    _SendMsg(msg)

def SobItemDelete(self, hSerialId, hItemSerialId, byPlace, bySlotIdx) -> None:
    sSobItemDelete: "SNtlEventSobItemDelete" = None

    sSobItemDelete.hSerialId = hSerialId
    sSobItemDelete.hItemSerialId = hItemSerialId
    sSobItemDelete.byPlace = byPlace
    sSobItemDelete.bySlotIdx = bySlotIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobItemDelete
    msg.pData = void(sSobItemDelete)
    _SendMsg(msg)

def SobItemSort(self, hSerialId, hItemSerialId, byPlace, bySlotIdx, byStackCount, bLast) -> None:
    sSobItemSort: "SNtlEventSobItemSort" = None

    sSobItemSort.hSerialId = hSerialId
    sSobItemSort.hItemSerialId = hItemSerialId
    sSobItemSort.byPlace = byPlace
    sSobItemSort.bySlotIdx = bySlotIdx
    sSobItemSort.byStackCount = byStackCount
    sSobItemSort.bLast = bLast

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobItemSort
    msg.pData = void(sSobItemSort)
    _SendMsg(msg)

def ItemSocketInsertBead(self, hSerialId, bSuccess, byItemPlace, byItemPos, byRestrictState, byDurationType, nUseStartTime, nUseEndTime, pRandomOption, byBeadPlace, byBeadPos, byBeadRemainStack) -> None:
    sEvent: "SNtlEventItemSocketInsertBead" = None

    sEvent.hSerialId = hSerialId
    sEvent.bSuccess = bSuccess
    sEvent.byItemPlace = byItemPlace
    sEvent.byItemPos = byItemPos
    sEvent.byRestrictState = byRestrictState
    sEvent.byDurationType = byDurationType
    sEvent.nUseStartTime = nUseStartTime
    sEvent.nUseEndTime = nUseEndTime
    sEvent.pRandomOption = pRandomOption
    sEvent.byBeadPlace = byBeadPlace
    sEvent.byBeadPos = byBeadPos
    sEvent.byBeadRemainStack = byBeadRemainStack

    msg: "RWS.CMsg" = None
    msg.Id = g_EventItemSocketInsertBead
    msg.pData = void(sEvent)
    _SendMsg(msg)

def ItemSocketDestroyBead(self, hSerialId, byPlace, byPos, byRestrictState, byDurationType) -> None:
    sEvent: "SNtlEventItemSocketDestroyBead" = None

    sEvent.hSerialId = hSerialId
    sEvent.byPlace = byPlace
    sEvent.byPos = byPos
    sEvent.byRestrictState = byRestrictState
    sEvent.byDurationType = byDurationType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventItemSocketDestroyBead
    msg.pData = void(sEvent)
    _SendMsg(msg)

def SobAvatarItemMove(self, hSerial, hSrcSerial, bySrcPlace, bySrcSlotIdx, hDestSerial, byDestPlace, byDestSlotIdx) -> None:
    sSobItemMove: "SNtlEventSobItemMove" = None

    sSobItemMove.hSerialId= hSerial
    sSobItemMove.hSrcSerial = hSrcSerial
    sSobItemMove.bySrcPlace = bySrcPlace
    sSobItemMove.bySrcSlotIdx = bySrcSlotIdx
    sSobItemMove.hDestSerial = hDestSerial
    sSobItemMove.byDestPlace = byDestPlace
    sSobItemMove.byDestSlotIdx = byDestSlotIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobItemMove
    msg.pData = void(sSobItemMove)
    _SendMsg(msg)

def SobAvatarItemStackMove(self, hSerialId, hSrcSerial, bySrcPlace, bySrcSlotIdx, bySrcStackCount, hDestSerial, byDestPlace, byDestSlotIdx, byDestStackCount) -> None:
    sSobItemStackMove: "SNtlEventSobItemStackMove" = None

    sSobItemStackMove.hSerialId = hSerialId
    sSobItemStackMove.hSrcSerial = hSrcSerial
    sSobItemStackMove.bySrcPlace = bySrcPlace
    sSobItemStackMove.bySrcSlotIdx = bySrcSlotIdx
    sSobItemStackMove.bySrcStackCount = bySrcStackCount
    sSobItemStackMove.hDestSerial = hDestSerial
    sSobItemStackMove.byDestPlace = byDestPlace
    sSobItemStackMove.byDestSlotIdx = byDestSlotIdx
    sSobItemStackMove.byDestStackCount = byDestStackCount

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobItemStackMove
    msg.pData = void(sSobItemStackMove)
    _SendMsg(msg)

def SobEquipModelChange(self, hSerialId, bySlotIdx, uiTblId, byGrade, byBattleAttribute) -> None:
    sSobEquipChange: "SNtlEventSobEquipChange" = None
    sSobEquipChange.hSerialId = hSerialId
    sSobEquipChange.bySlotIdx = bySlotIdx
    sSobEquipChange.uiTblId = uiTblId
    sSobEquipChange.byGrade = byGrade
    sSobEquipChange.byBattleAttribute = byBattleAttribute

    SEND_MSG(g_EventSobEquipChange, sSobEquipChange)

def SobEquipItemDurDown(self, pArrDurablity) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobEquipItemDurDown
    msg.pData = void( pArrDurablity )
    _SendMsg(msg)

def SobEquipItemDurUpdate(self, hSerialId, byArrDurablity) -> None:
    sSobItemDurUpdate: "SNtlEventSobItemDurUpdate" = None
    sSobItemDurUpdate.hSerialId = hSerialId
    sSobItemDurUpdate.byDur = byArrDurablity

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobItemDurUpdate
    msg.pData = void(sSobItemDurUpdate )
    _SendMsg(msg)

def SobItemUseAction(self, hSerialId, uiTableIdx, ucSkillResultCount, pSkillResult) -> None:
    sSobItemUseAction: "SNtlEventSobItemUseAction" = None
    sSobItemUseAction.hSerialId = hSerialId
    sSobItemUseAction.uiItemTableIdx = uiTableIdx
    sSobItemUseAction.ucSkillResultCount = ucSkillResultCount
    sSobItemUseAction.pSkillResult = pSkillResult

    SEND_MSG(g_EventSobItemUseAction, sSobItemUseAction)

def SobItemUpgrade(self, byItemGrade, byItemPlace, byItemPos, byStonePlace, byStonePos, byStoneStack, byCorePlace, byCorePos, byCoreStack, bItemDestroy) -> None:
    sSobItemUpgrade: "SNtlEventSobItemUpgrade" = None
    sSobItemUpgrade.byItemGrade = byItemGrade
    sSobItemUpgrade.byItemPlace = byItemPlace
    sSobItemUpgrade.byItemPos = byItemPos
    sSobItemUpgrade.byStonePlace = byStonePlace
    sSobItemUpgrade.byStonePos = byStonePos
    sSobItemUpgrade.byStoneStack = byStoneStack
    sSobItemUpgrade.byCorePlace = byCorePlace
    sSobItemUpgrade.byCorePos = byCorePos
    sSobItemUpgrade.byCoreStack = byCoreStack
    sSobItemUpgrade.bItemDestroy = bItemDestroy

    SEND_MSG(g_EventSobItemUpgrade, sSobItemUpgrade)

def SobItemChangeOptionSet(self, pOptionSet, byItemPlace, byItemPos, byKitPlace, byKitPos, byKitRemainStack) -> None:
    sSobItem: "SNtlEventSobItemChangeOptionSet" = None
    sSobItem.pOptionSet = pOptionSet
    sSobItem.byItemPlace = byItemPlace
    sSobItem.byItemPos = byItemPos
    sSobItem.byKitPlace = byKitPlace
    sSobItem.byKitPos = byKitPos
    sSobItem.byKitRemainStack = byKitRemainStack

    SEND_MSG(g_EventSobItemChangeOptionSet, sSobItem)

def SobItemChangeBattleAttribute(self, byBattleAttribute, byItemPlace, byItemPos) -> None:
    sSobUpdate: "SNtlEventSobItemChangeBattleAttribute" = None
    sSobUpdate.byBattleAttribute = byBattleAttribute
    sSobUpdate.byItemPlace = byItemPlace
    sSobUpdate.byItemPos = byItemPos

    SEND_MSG(g_EventSobItemChangeBattleAttribute, sSobUpdate)

def SobEquipItemUpgradeAll(self, byCount, abyUpgradeValue) -> None:
    sSobItemUpgrade: "SNtlEventSobEquippedItemUpgradeAll" = None
    sSobItemUpgrade.byCount = byCount
    sSobItemUpgrade.abyUpgradeValue = abyUpgradeValue

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobEquippedItemUpgradeAll
    msg.pData = void( sSobItemUpgrade )
    _SendMsg( msg )

def SobItemCancel(self, hSerialId) -> None:
    sSobItemCancel: "SNtlEventSobItemCancel" = None
    sSobItemCancel.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobItemCancel
    msg.pData = void( sSobItemCancel )
    _SendMsg( msg )

def SobItemUseResFailed(self, hSerialId) -> None:
    sSobEvent: "SNtlEventSob" = None
    sSobEvent.hSerialId = hSerialId

    SEND_MSG( g_EventSobItemUseResFailed, sSobEvent )

def SobItemCasting(self, hSerialId, uiTargetSerialI, uiItemTblId, fCurrCastingTime, fMaxCastingTime) -> None:
    sSobItemCasting: "SNtlEventSobItemCasting" = None
    sSobItemCasting.hSerialId = hSerialId
    sSobItemCasting.hTargetSerialId = uiTargetSerialI
    sSobItemCasting.uiItemTblId = uiItemTblId
    sSobItemCasting.fCurrCastingTime = fCurrCastingTime
    sSobItemCasting.fMaxCastingTime = fMaxCastingTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobItemCasting
    msg.pData = void( sSobItemCasting )
    _SendMsg( msg )

def SobCheckItemInOut(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCheckItemInOut
    msg.pData = void( None )
    _SendMsg( msg )

def SobItemRestrictUpdate(self, byPlace, byPos, byRestrictState) -> None:
    sEvent: "SNtlEventSobItemRestrictionUpdate" = None
    sEvent.byPlace = byPlace
    sEvent.byPos = byPos
    sEvent.byRestrictState = byRestrictState

    SEND_MSG(g_EventSobItemRestrictionUpdate, sEvent)


def EventPartySelectStateInit(self, bySelectState, dwParam, bLastStage) -> None:
    sEvent: "SNtlEventPartySelectStateInit" = None
    sEvent.bySelectState = bySelectState
    sEvent.dwParam = dwParam
    sEvent.bLastStage = bLastStage

    SEND_MSG(g_EventPartySelectStateInit, sEvent)

def EventPartySelectState(self, hTarget, bySelectState) -> None:
    sEvent: "SNtlEventPartySelectState" = None
    sEvent.hTarget = hTarget
    sEvent.bySelectState = bySelectState

    SEND_MSG(g_EventPartySelectState, sEvent)

def EventBattleDungeonStateUpdate(self, byStage, titleTblidx, subTitleTblidx, dwLimitTime) -> None:
    sEvent: "SNtlEventBattleDungeonStateUpdate" = None
    sEvent.byStage = byStage
    sEvent.titleTblidx = titleTblidx
    sEvent.subTitleTblidx = subTitleTblidx
    sEvent.dwLimitTime = dwLimitTime

    SEND_MSG(g_EventBattleDungeonStateUpdate, sEvent)

def EventBattleDungeonStageClear(self) -> None:
    SEND_MSG(g_EventBattleDungeonStageClear, None)

def EventBattleDungeonLimitTime(self, dwLimitTime, bStart) -> None:
    sEvent: "SNtlEventBattleDungeonLimitTime" = None
    sEvent.dwLimitTime = dwLimitTime
    sEvent.bStart = bStart

    SEND_MSG(g_EventBattleDungeonLimitTime, sEvent)

def EventBattleDungeonFail(self) -> None:
    SEND_MSG(g_EventBattleDungeonFail, None)

def EventBattleDungeonRewardFinish(self) -> None:
    SEND_MSG(g_EventBattleDungeonRewardFinish, None)


def SobDeleteQuickSlotIcon(self, hSerialId) -> None:
    sEvent: "SNtlEventSobDeleteQuickSlotIcon" = None
    sEvent.hSerialId = hSerialId

    SEND_MSG(g_EventSobDeleteQuickSlotIcon, sEvent)

def SobWarehouseUpdate(self, uiMessageType, uiSerial, uiValue=0 */, iValue2=0 */) -> None:
    sSobWarehouseUpdate: "SNtlEventSobWarehouseUpdate" = None

    sSobWarehouseUpdate.uiMessageType = uiMessageType
    sSobWarehouseUpdate.uiSerial = uiSerial
    sSobWarehouseUpdate.uiValue = uiValue
    sSobWarehouseUpdate.iValue2 = iValue2

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobWarehouseUpdate
    msg.pData = void(sSobWarehouseUpdate)
    _SendMsg( msg )

def SobWarehouseItemCreate(self, byItemCount, pData) -> None:
    sSobWarehouseItemCreate: "SNtlEventSobWarehouseItemCreate" = None

    sSobWarehouseItemCreate.byItemCount = byItemCount
    sSobWarehouseItemCreate.pData = pData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobWarehouseItemCreate
    msg.pData = void(sSobWarehouseItemCreate)
    _SendMsg( msg )

def SobWarehouseItemAdd(self, hSerialId, hItemSerialId, uiItemTblId, sOptionSet, byPlace, bySlotIdx, byStackCount, byRank, byGrade, byDur, byMaxDur, bNeedToIdentify, byBattleAttribute, byRestrictState, wszMaker, byDurationType, StartTime, EndTime) -> None:
    sSobItemAdd: "SNtlEventSobItemAdd" = None

    sSobItemAdd.hSerialId= hSerialId
    sSobItemAdd.hItemSerialId = hItemSerialId
    memcpy(sSobItemAdd.sOptionSet, sOptionSet, len(sITEM_OPTION_SET))
    sSobItemAdd.uiItemTblId = uiItemTblId
    sSobItemAdd.byPlace = byPlace
    sSobItemAdd.bySlotIdx = bySlotIdx
    sSobItemAdd.byStackCount = byStackCount
    sSobItemAdd.byRank = byRank
    sSobItemAdd.byGrade = byGrade
    sSobItemAdd.byDur = byDur
    sSobItemAdd.byMaxDur = byMaxDur
    sSobItemAdd.bNeedToIdentify = bNeedToIdentify
    sSobItemAdd.byBattleAttribute = byBattleAttribute
    sSobItemAdd.byRestrictState = byRestrictState
    sSobItemAdd.wszMaker = wszMaker
    sSobItemAdd.byDurationType = byDurationType
    sSobItemAdd.StartTime = StartTime
    sSobItemAdd.EndTime = EndTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobWarehouseItemAdd
    msg.pData = void(sSobItemAdd)
    _SendMsg(msg)

def SobWarehouseItemDelete(self, hSerialId, hItemSerialId, byPlace, bySlotIdx) -> None:
    sSobItemDelete: "SNtlEventSobItemDelete" = None

    sSobItemDelete.hSerialId = hSerialId
    sSobItemDelete.hItemSerialId = hItemSerialId
    sSobItemDelete.byPlace = byPlace
    sSobItemDelete.bySlotIdx = bySlotIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobWarehouseItemDelete
    msg.pData = void(sSobItemDelete)
    _SendMsg(msg)

def SobWarehouseItemMove(self, hSerial, hSrcSerial, bySrcPlace, bySrcSlotIdx, hDestSerial, byDestPlace, byDestSlotIdx) -> None:
    sSobItemMove: "SNtlEventSobItemMove" = None

    sSobItemMove.hSerialId= hSerial
    sSobItemMove.hSrcSerial = hSrcSerial
    sSobItemMove.bySrcPlace = bySrcPlace
    sSobItemMove.bySrcSlotIdx = bySrcSlotIdx
    sSobItemMove.hDestSerial = hDestSerial
    sSobItemMove.byDestPlace = byDestPlace
    sSobItemMove.byDestSlotIdx = byDestSlotIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobWarehouseItemMove
    msg.pData = void(sSobItemMove)
    _SendMsg(msg)

def SobWarehouseItemMoveStack(self, hSerialId, hSrcSerial, bySrcPlace, bySrcSlotIdx, bySrcStackCount, hDestSerial, byDestPlace, byDestSlotIdx, byDestStackCount) -> None:
    sSobItemStackMove: "SNtlEventSobItemStackMove" = None

    sSobItemStackMove.hSerialId = hSerialId
    sSobItemStackMove.hSrcSerial = hSrcSerial
    sSobItemStackMove.bySrcPlace = bySrcPlace
    sSobItemStackMove.bySrcSlotIdx = bySrcSlotIdx
    sSobItemStackMove.bySrcStackCount = bySrcStackCount
    sSobItemStackMove.hDestSerial = hDestSerial
    sSobItemStackMove.byDestPlace = byDestPlace
    sSobItemStackMove.byDestSlotIdx = byDestSlotIdx
    sSobItemStackMove.byDestStackCount = byDestStackCount

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobWarehouseItemStackMove
    msg.pData = void(sSobItemStackMove)
    _SendMsg(msg)

def SobQuestItemAdd(self, hSerialId, uiQuestItemTblId, bySlotIdx, byStackCount) -> None:
    sSobQuestItemAdd: "SNtlEventSobQuestItemAdd" = None
    sSobQuestItemAdd.hSerialId = hSerialId
    sSobQuestItemAdd.uiQuestItemTblId = uiQuestItemTblId
    sSobQuestItemAdd.bySlotIdx = bySlotIdx
    sSobQuestItemAdd.byStackCount = byStackCount

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobQuestItemAdd
    msg.pData = void( sSobQuestItemAdd )
    _SendMsg( msg )


def SobQuestItemDelete(self, hSerialId, ucDeleteSlotIdx) -> None:
    sSobQuestItemDelete: "SNtlEventSobQuestItemDelete" = None
    sSobQuestItemDelete.hSerialId = hSerialId
    sSobQuestItemDelete.bySlotIdx = ucDeleteSlotIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobQuestItemDelete
    msg.pData = void( sSobQuestItemDelete )
    _SendMsg( msg )

def SobAvatarQuestItemMove(self, hSerialId, ucSrcSlotIdx, uiSrcTblIdx, ucDestSlotIdx, uiDestTblIdx) -> None:
    sSobQuestItemMove: "SNtlEventSobQuestItemMove" = None
    sSobQuestItemMove.hSerialId = hSerialId
    sSobQuestItemMove.bySrcSlotIdx = ucSrcSlotIdx
    sSobQuestItemMove.uiSrcTblIdx = uiSrcTblIdx
    sSobQuestItemMove.byDestSlotIdx = ucDestSlotIdx
    sSobQuestItemMove.uiDestTblIdx = uiDestTblIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobQuestItemMove
    msg.pData = void( sSobQuestItemMove )
    _SendMsg( msg )

def SobQuestItemUpdate(self, hSerialId, ucSlotIdx, ucCount) -> None:
    sSobQuestItemUpdate: "SNtlEventSobQuestItemUpdate" = None
    sSobQuestItemUpdate.hSerialId = hSerialId
    sSobQuestItemUpdate.bySlotIdx = ucSlotIdx
    sSobQuestItemUpdate.byCount = ucCount

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobQuestItemUpdate
    msg.pData = void( sSobQuestItemUpdate )
    _SendMsg( msg )

def SobStanding(self, hSerialId, vLoc, vDir) -> None:
    sSobStanding: "SNtlEventSobStanding" = None

    sSobStanding.hSerialId = hSerialId
    RwV3dAssignMacro(sSobStanding.vLoc, vLoc)
    RwV3dAssignMacro(sSobStanding.vDir, vDir)

    SEND_MSG(g_EventSobStanding, sSobStanding)

def SobFightingMode(self, hSerialId, bFightingMode) -> None:
    sSobFightingMode: "SNtlEventSobFightingMode" = None

    sSobFightingMode.hSerialId = hSerialId
    sSobFightingMode.bFightingMode = bFightingMode

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobFightingMode
    msg.pData = void(sSobFightingMode)
    _SendMsg(msg)

def SobAttack(self, hSerialId, hAttackerSerialId, hDefenderSpawnId, bChainAtt, byAttRes, byAttSeq, byBlocking, uiDamage, uiAbsorbedDamage, uiReflectedDamage, lpEpRecovered, uiSyncEventId) -> None:
    sSobAttack: "SNtlEventSobAttack" = None

    sSobAttack.hSerialId = hSerialId
    sSobAttack.hAttackerSerialId = hAttackerSerialId
    sSobAttack.hDefenderSerialId = hDefenderSpawnId
    sSobAttack.bChainAtt = bChainAtt
    sSobAttack.byAttRes = byAttRes
    sSobAttack.byAttSeq = byAttSeq
    sSobAttack.byBlocking = byBlocking
    sSobAttack.uiDamage = uiDamage
    sSobAttack.uiAbsorbedDamage = uiAbsorbedDamage
    sSobAttack.uiReflectedDamage = uiReflectedDamage
    sSobAttack.lpEpRecovered = lpEpRecovered
    sSobAttack.uiSyncEventId = uiSyncEventId

    sSobAttack.vPushDir.x = 0.0
    sSobAttack.vPushDir.y = 0.0
    sSobAttack.vPushDir.z = 0.0

    SEND_MSG(g_EventSobAttack, sSobAttack)

def SobSpecialAttack(self, hSerialId, hAttackerSerialId, hDefenderSpawnId, byAttackType, bySourceType, sourceTblidx, byAttackResult, uiDamage) -> None:
    sSobAttack: "SNtlEventSobSpecialAttack" = None

    sSobAttack.hSerialId = hSerialId
    sSobAttack.hAttackerSerialId = hAttackerSerialId
    sSobAttack.hDefenderSerialId = hDefenderSpawnId
    sSobAttack.byAttackType = byAttackType
    sSobAttack.bySourceType = bySourceType
    sSobAttack.sourceTblidx = sourceTblidx
    sSobAttack.byAttackResult = byAttackResult
    sSobAttack.uiDamage = uiDamage

    SEND_MSG(g_EventSobSpecialAttack, sSobAttack)

def SobBattleNotification(self, hSerialId) -> None:
    sEvent: "SNtlEventSob" = None
    sEvent.hSerialId = hSerialId

    SEND_MSG(g_EventSobBattleNotification, sEvent)

def SobAttacked(self, hSerialId, hAttackerSerialId) -> None:
    sSobAttacked: "SNtlEventSobAttacked" = None

    sSobAttacked.hSerialId = hSerialId
    sSobAttacked.hAttackerSerialId = hAttackerSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobAttacked
    msg.pData = void(sSobAttacked)
    _SendMsg(msg)

def SobPetBeginAttack(self, hAttackerSerialIdx, hDefenderSpawnId) -> None:
    sSobPetBeginAttack: "SNtlEventSobPetBeginAttack" = None

    sSobPetBeginAttack.hSerialId = hAttackerSerialIdx
    sSobPetBeginAttack.hDefenderSerialId = hDefenderSpawnId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobPetBeginAttack
    msg.pData = void(sSobPetBeginAttack)
    _SendMsg(msg)


def SobHit(self, hSerialId, pHitStuff) -> None:
    sSobHit: "SNtlEventSobHit" = None

    sSobHit.hSerialId = hSerialId
    memcpy(sSobHit.sHitStuff, pHitStuff, len(SHitStuff))

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobHit
    msg.pData = void(sSobHit)
    _SendMsg(msg)

def SobAttackFollow(self, hSerialId, hDefenderSerialId) -> None:
    sSobAttackFollow: "SNtlEventSobAttackFollow" = None

    sSobAttackFollow.hSerialId = hSerialId
    sSobAttackFollow.hDefenderSerialId = hDefenderSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobAttackFollow
    msg.pData = void(sSobAttackFollow)
    _SendMsg(msg)


def SobAutoAttackMode(self, hSerialId, bAttackMode) -> None:
    sSobAttackMode: "SNtlEventSobAttackMode" = None

    sSobAttackMode.hSerialId = hSerialId
    sSobAttackMode.bAttackMode = bAttackMode

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobAttackMode
    msg.pData = void(sSobAttackMode)
    _SendMsg(msg)


def SobJump(self, hSerialId, byMoveDirection, vDir, vJumpDir) -> None:
    sSobJump: "SNtlEventSobJump" = None

    sSobJump.hSerialId = hSerialId
    sSobJump.byMoveDirection = byMoveDirection
    sSobJump.vDir = vDir
    sSobJump.vJumpDir = vJumpDir

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobJump
    msg.pData = void(sSobJump)
    _SendMsg(msg)

def SobJumpDirection(self, hSerialId, vJumpDir, uiTimeStamp) -> None:
    sSobJumpDirection: "SNtlEventSobJumpDirection" = None

    sSobJumpDirection.hSerialId = hSerialId
    sSobJumpDirection.vJumpDir = vJumpDir
    sSobJumpDirection.uiTimeStamp = uiTimeStamp

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobJumpDirection
    msg.pData = void(sSobJumpDirection)
    _SendMsg(msg)

def SobJumpEnd(self, hSerialId) -> None:
    sSobJump: "SNtlEventSobJump" = None

    sSobJump.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobJumpEnd
    msg.pData = void(sSobJump)
    _SendMsg(msg)


def SobSit(self, hSerialId, bSitDown) -> None:
    sSobSit: "SNtlEventSobSit" = None

    sSobSit.hSerialId = hSerialId
    sSobSit.bSitDown = bSitDown

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSit
    msg.pData = void(sSobSit)
    _SendMsg(msg)

def SobPrivateShop(self, hSerialId, pName, bOwnerEmpty, byShopState) -> None:
    sSobPrivateShop: "SNtlEventSobPrivateShop" = None

    sSobPrivateShop.hSerialId = hSerialId
    wcscpy_s(sSobPrivateShop.wcShopName, NTL_MAX_PRIVATESHOP_NAME, pName)
    sSobPrivateShop.bIsOwnerEmpty = bOwnerEmpty
    sSobPrivateShop.byShopState = byShopState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobPrivateShop
    msg.pData = void(sSobPrivateShop)
    _SendMsg(msg)

def SobConvertClass(self, hSerialId, byClass) -> None:
    sSobConvertClass: "SNtlEventSobConvertClass" = None

    sSobConvertClass.hSerialId = hSerialId
    sSobConvertClass.byClass = byClass

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobConvertClass
    msg.pData = void(sSobConvertClass)
    _SendMsg(msg)


def SobDirectPlay(self, hSerialId, byDirectType, uiTblId, bTimeLoop, fLoopTime) -> None:
    sSobDirectPlay: "SNtlEventSobDirectPlay" = None

    sSobDirectPlay.hSerialId = hSerialId
    sSobDirectPlay.byDirectType = byDirectType
    sSobDirectPlay.uiTblId = uiTblId
    sSobDirectPlay.bTimeLoop = bTimeLoop
    sSobDirectPlay.fLoopTime = fLoopTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobDirectPlay
    msg.pData = void(sSobDirectPlay)
    _SendMsg(msg)

def SobAnimPlay(self, hSerialId, uiAnimId, bTimeLoop, fLoopTime) -> None:
    sSobAnimPlay: "SNtlEventSobAnimPlay" = None

    sSobAnimPlay.hSerialId = hSerialId
    sSobAnimPlay.uiAnimId = uiAnimId
    sSobAnimPlay.bTimeLoop = bTimeLoop
    sSobAnimPlay.fLoopTime = fLoopTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobAnimPlay
    msg.pData = void(sSobAnimPlay)
    _SendMsg(msg)

def SobMascotEmotion(self, hMascot, byEmotion, skillTblidx) -> None:
    sEmotion: "SNtlEventSobMascotEmotion" = None

    sEmotion.hSerialId = hMascot
    sEmotion.byEmotion = byEmotion
    sEmotion.skillTblidx = skillTblidx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobMascotEmotion
    msg.pData = void(sEmotion)
    _SendMsg(msg)

def SobProxyGUIUpdate(self, hSerialId, uiUpdateFlags, bShow) -> None:
    sSobProxyGUIUpdate: "SNtlEventSobProxyGUIUpdate" = None

    sSobProxyGUIUpdate.hSerialId = hSerialId
    sSobProxyGUIUpdate.uiUpdateFlags = uiUpdateFlags
    sSobProxyGUIUpdate.bShow = bShow

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobProxyGUIUpdate
    msg.pData = void(sSobProxyGUIUpdate)
    _SendMsg(msg)

def SobCooling(self, hSerialId, bStart) -> None:
    sSobCooling: "SNtlEventSobCooling" = None

    sSobCooling.hSerialId = hSerialId
    sSobCooling.bStartOrEnd = bStart

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCooling
    msg.pData = void(sSobCooling)
    _SendMsg(msg)

def SobSkillCancel(self, hSerialId, wReason) -> None:
    sSobSkillCancel: "SNtlEventSobSkillCancel" = None

    sSobSkillCancel.hSerialId = hSerialId
    sSobSkillCancel.wReason = wReason

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSkillCancel
    msg.pData = void(sSobSkillCancel)
    _SendMsg(msg)


def SobSkillAffectingCancel(self, hSerialId) -> None:
    sSobSkillAffectingCancel: "SNtlEventSobSkillAffectingCancel" = None

    sSobSkillAffectingCancel.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSkillAffectingCancel
    msg.pData = void(sSobSkillAffectingCancel)
    _SendMsg(msg)

def SobSkillCasting(self, hSerialId, hTargetSerialI, uiSkillTblId, fCurrCastingTime, fMaxCastingTime) -> None:
    sSobSkillCasting: "SNtlEventSobSkillCasting" = None

    sSobSkillCasting.hSerialId = hSerialId
    sSobSkillCasting.hTargetSerialId = hTargetSerialI
    sSobSkillCasting.uiSkillTblId = uiSkillTblId
    sSobSkillCasting.fCurrCastingTime = fCurrCastingTime
    sSobSkillCasting.fMaxCastingTime = fMaxCastingTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSkillCasting
    msg.pData = void(sSobSkillCasting)
    _SendMsg(msg)

def SobSkillAction(self, hSerialId, wResultCode, uiTargetSerialI, uiSkillTblId, byRpBonusType, byResultCount, pSkillAct, uiSyncEventId, vFinalLoc) -> None:
    sSobSkillAction: "SNtlEventSobSkillAction" = None

    sSobSkillAction.hSerialId = hSerialId
    sSobSkillAction.wResultCode = wResultCode
    sSobSkillAction.hTargetSerialId = uiTargetSerialI
    sSobSkillAction.uiSkillTblId = uiSkillTblId
    sSobSkillAction.byRpBonusType = byRpBonusType
    sSobSkillAction.byResultCount = byResultCount
    sSobSkillAction.pSkillAct = pSkillAct
    sSobSkillAction.uiSyncEventId = uiSyncEventId
    sSobSkillAction.vFinalLoc = vFinalLoc

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSkillAction
    msg.pData = void(sSobSkillAction)
    _SendMsg(msg)

def SobSkillActioned(self, hSerialId, uiAttackerSerialI) -> None:
    sSobSkillActioned: "SNtlEventSobSkillActioned" = None

    sSobSkillActioned.hSerialId = hSerialId
    sSobSkillActioned.hAttackerSerialId = uiAttackerSerialI

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSkillActioned
    msg.pData = void(sSobSkillActioned)
    _SendMsg(msg)

def SobSkillResult(self, hSerialId, byResultCount, pSkillResult) -> None:
    sSobSkillResult: "SNtlEventSobSkillResult" = None

    sSobSkillResult.hSerialId = hSerialId
    sSobSkillResult.byResultCount = byResultCount
    sSobSkillResult.pSkillResult = pSkillResult

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSkillResult
    msg.pData = void(sSobSkillResult)
    _SendMsg(msg)

def SobSkillAdd(self, hSerialId, bySkillSlotIdx, uiSkillTblId) -> None:
    sSobSkillAdd: "SNtlEventSobSkillAdd" = None

    sSobSkillAdd.hSerialId = hSerialId
    sSobSkillAdd.bySkillSlotIdx = bySkillSlotIdx
    sSobSkillAdd.uiSkillTblId = uiSkillTblId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSkillAdd
    msg.pData = void(sSobSkillAdd)
    _SendMsg(msg)


def SobSkillUpgrade(self, hSerialId, bySkillSlotIdx, uiUpgradeSkillTblId) -> None:
    sSobSkillUpgrade: "SNtlEventSobSkillUpgrade" = None

    sSobSkillUpgrade.hSerialId = hSerialId
    sSobSkillUpgrade.bySkillSlotIdx = bySkillSlotIdx
    sSobSkillUpgrade.uiUpgradeSkillTblId = uiUpgradeSkillTblId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSkillUpgrade
    msg.pData = void(sSobSkillUpgrade)
    _SendMsg(msg)

def SobSkillResetOne(self, hSerialId, preSkillTblidx, resetSkillTblidx, skillIndex) -> None:
    sSobSkillResetOne: "SNtlEventSobSkillResetOne" = None

    sSobSkillResetOne.hSerialId = hSerialId
    sSobSkillResetOne.preSkillTblidx = preSkillTblidx
    sSobSkillResetOne.resetSkillTblidx = resetSkillTblidx
    sSobSkillResetOne.skillIndex = skillIndex

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSkillResetOne
    msg.pData = void(sSobSkillResetOne)
    _SendMsg(msg)

def SobHTBSkillAdd(self, hSerialId, byHTBSkillSlotIdx, uiHTBSkillTblId) -> None:
    sSobHTBSkillAdd: "SNtlEventSobHTBSkillAdd" = None

    sSobHTBSkillAdd.hSerialId = hSerialId
    sSobHTBSkillAdd.byHTBSkillSlotIdx = byHTBSkillSlotIdx
    sSobHTBSkillAdd.uiHTBSkillTblId = uiHTBSkillTblId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobHTBSkillAdd
    msg.pData = void(sSobHTBSkillAdd)
    _SendMsg(msg)


def SobHTBSkillAction(self, hSerialId, pCharState) -> None:
    sSobHTBSkillAction: "SNtlEventSobHTBSkillAction" = None

    sSobHTBSkillAction.hSerialId = hSerialId
    sSobHTBSkillAction.pCharState = pCharState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobHTBSkillAction
    msg.pData = void(sSobHTBSkillAction)
    _SendMsg(msg)

def SobSocialAction(self, hSerialId, tblIdx) -> None:
    sSobSocialAction: "SNtlEventSobSocialAction" = None

    sSobSocialAction.hSerialId = hSerialId
    sSobSocialAction.uiTblIdx = tblIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSocialAction
    msg.pData = void(sSobSocialAction)
    _SendMsg(msg)

def SobSocialActionCooling(self, tblIdx) -> None:
    sSobSocialActionCooling: "SNtlEventSobSocialActionCooling" = None

    sSobSocialActionCooling.uiTblIdx = tblIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobSocialActionCooling
    msg.pData = void(sSobSocialActionCooling)
    _SendMsg(msg)

def SobSkillInit(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventSkillInit
    _SendMsg( msg )

def SobSkillSetPassiveEffect(self, uiSkillTblidx, bySkillSlotIdx, pPassiveEffectData) -> None:
    sSetSkillPassiveEffect: "SNtlEventSetSkillPassiveEffect" = None
    sSetSkillPassiveEffect.uiSkillTblidx = uiSkillTblidx
    sSetSkillPassiveEffect.bySkillSlotIdx = bySkillSlotIdx
    sSetSkillPassiveEffect.pPassiveEffectData = pPassiveEffectData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSetSkillPassiveEffect
    msg.pData = void( sSetSkillPassiveEffect )
    _SendMsg( msg )

def SobSkillInfoText(self, wchMsg, uiColor, byMsgType) -> None:
    sInfo: "SNtlEventSobSkillInfoText" = None
    sInfo.wchMsg = wchMsg
    sInfo.uiColor = uiColor
    sInfo.byMsgType = byMsgType

    SEND_MSG(g_EventSkillInfoText, sInfo)

def SobBuffAdd(self, hSerialId, byBuffIndex, byBuffType, uiTblId, uiRemainTime, uiKeepTime, aBuffParameter) -> None:
    sSobBuffAdd: "SNtlEventSobBuffAdd" = None

    sSobBuffAdd.byBuffIndex = byBuffIndex
    sSobBuffAdd.hSerialId = hSerialId
    sSobBuffAdd.byBuffType = byBuffType
    sSobBuffAdd.uiTblId = uiTblId
    sSobBuffAdd.uiRemainTime = uiRemainTime
    sSobBuffAdd.uiKeepTime = uiKeepTime
    sSobBuffAdd.bActive = True
    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        memcpy(sSobBuffAdd.aBuffParameter[i], aBuffParameter[i], len(sDBO_BUFF_PARAMETER))

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobBuffAdd
    msg.pData = void(sSobBuffAdd)
    _SendMsg(msg)

def SobBuffDrop(self, hSerialId, byBuffIndex, byBuffType) -> None:
    sSobBuffDrop: "SNtlEventSobBuffDrop" = None

    sSobBuffDrop.byBuffIndex = byBuffIndex
    sSobBuffDrop.hSerialId = hSerialId
    sSobBuffDrop.byBuffType = byBuffType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobBuffDrop
    msg.pData = void(sSobBuffDrop)
    _SendMsg(msg)

def SobBuffRefreshAll(self, hSerial, byCount, pBuffInfo) -> None:
    sSobBuffRefreshAll: "SNtlEventSobBuffRefreshAll" = None

    sSobBuffRefreshAll.hSerialId = hSerial
    sSobBuffRefreshAll.byCount = byCount
    sSobBuffRefreshAll.pBuffInfo = pBuffInfo

    SEND_MSG(g_EventSobBuffRefreshAll, sSobBuffRefreshAll)

def SobBuffActivate(self, hSerial, pBuffInfo) -> None:
    pData: "SNtlEventSobBuffActivate" = None

    pData.hSerialId = hSerial
    pData.pBuffInfo = pBuffInfo

    SEND_MSG(g_EventSobBuffActivate, pData)

def SobBuffAutoRecover(self, hSerial, byBuffIndex, dwRemainTime, dwRemainValue) -> None:
    sData: "SNtlEventSobBuffAutoRecover" = None

    sData.hSerialId = hSerial
    sData.byBuffIndex = byBuffIndex
    sData.dwRemainTime = dwRemainTime
    sData.dwRemainValue = dwRemainValue

    SEND_MSG(g_EventSobBuffAutoRecover, sData)

def SobFakeBuffAdd(self, hSerialId, byBuffIndex, byBuffType, uiTblId, uiRemainTime, uiKeepTime, aBuffParameter) -> None:
    sSobFakeBuffAdd: "SNtlEventFakeBuffAdd" = None

    sSobFakeBuffAdd.byBuffIndex = byBuffIndex
    sSobFakeBuffAdd.hSerialId = hSerialId
    sSobFakeBuffAdd.byBuffType = byBuffType
    sSobFakeBuffAdd.uiTblId = uiTblId
    sSobFakeBuffAdd.uiRemainTime = uiRemainTime
    sSobFakeBuffAdd.uiKeepTime = uiKeepTime
    sSobFakeBuffAdd.bActive = True
    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        memcpy(sSobFakeBuffAdd.aBuffParameter[i], aBuffParameter[i], len(sDBO_BUFF_PARAMETER))

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobFakeBuffAdd
    msg.pData = void(sSobFakeBuffAdd)
    _SendMsg(msg)

def SobFakeBuffDrop(self, hSerialId, byBuffIndex, byBuffType) -> None:
    sSobFakeBuffDrop: "SNtlEventFakeBuffDrop" = None

    sSobFakeBuffDrop.byBuffIndex = byBuffIndex
    sSobFakeBuffDrop.hSerialId = hSerialId
    sSobFakeBuffDrop.byBuffType = byBuffType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobFakeBuffDrop
    msg.pData = void(sSobFakeBuffDrop)
    _SendMsg(msg)

def SobFakeBuffRefreshAll(self, hSerialId, byCount, pBuffInfo) -> None:
    sSobFakeBuffRefeshAll: "SNtlEventFakeBuffRefreshAll" = None

    sSobFakeBuffRefeshAll.hSerialId = hSerialId
    sSobFakeBuffRefeshAll.byCount = byCount
    sSobFakeBuffRefeshAll.pBuffInfo = pBuffInfo

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobFakeBuffRefreshAll
    msg.pData = void(sSobFakeBuffRefeshAll)
    _SendMsg(msg)

def SobFakeBuffActivate(self, hSerial, pBuffInfo) -> None:
    pData: "SNtlEventSobBuffActivate" = None

    pData.hSerialId = hSerial
    pData.pBuffInfo = pBuffInfo

    SEND_MSG(g_EventSobFakeBuffActivate, pData)

def SobStateTransition(self, hSerialId, uiTransState) -> None:
    sSobStateTrans: "SNtlEventSobStateTransition" = None
    sSobStateTrans.hSerialId = hSerialId
    sSobStateTrans.uiTransState = uiTransState

    SEND_MSG(g_EventSobStateTransition, sSobStateTrans)

def SobServerUpdateState(self, hSerialId, pState) -> None:
    sSobServerState: "SNtlEventSobServerUpdateState" = None
    sSobServerState.hSerialId = hSerialId
    sSobServerState.pState = pState

    SEND_MSG(g_EventSobServerUpdateState, sSobServerState)

def SobServerUpdateStatePostMsg(self, hSerialId, pState) -> None:
    sSobServerState: "SNtlEventSobServerUpdateState" = None
    sSobServerState.hSerialId = hSerialId
    sSobServerState.pState = pState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobServerUpdateState
    msg.pData = void( sSobServerState )

    PostMsg( msg, void( sSobServerState ), len( SNtlEventSobServerUpdateState ) )

def SobServerUpdateCondition(self, hSerialId, qwCondition) -> None:
    sSobServerCondition: "SNtlEventSobServerUpdateCondition" = None
    sSobServerCondition.hSerialId = hSerialId
    sSobServerCondition.dwCondition = qwCondition

    SEND_MSG(g_EventSobServerUpdateCondition, sSobServerCondition)

def SobServerUpdateAspect(self, hSerialId, sAspectState) -> None:
    sSobServerAspect: "SNtlEventSobServerUpdateAspect" = None
    sSobServerAspect.hSerialId = hSerialId
    sSobServerAspect.sApectState = sAspectState

    SEND_MSG(g_EventSobServerUpdateAspect, sSobServerAspect)

def SobFainting(self, hSerialId) -> None:
    sSobFainting: "SNtlEventSobFainting" = None
    sSobFainting.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobFainting
    msg.pData = void(sSobFainting)
    _SendMsg(msg)

def SobUpdate(self, hSerialId, uiUpdateType, uiParam1) -> None:
    sSobInfoUpdate: "SNtlEventSobInfoUpdate" = None
    sSobInfoUpdate.hSerialId = hSerialId
    sSobInfoUpdate.uiUpdateType = uiUpdateType
    sSobInfoUpdate.uiParam1 = uiParam1

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobInfoUpdate
    msg.pData = void(sSobInfoUpdate)
    _SendMsg(msg)

def SobNpcCommunity(self, hSerialId, bShow, uiTriggerId, byInputType) -> None:
    sSobNpcCommunity: "SNtlEventSobNpcCommunity" = None
    sSobNpcCommunity.hSerialId = hSerialId
    sSobNpcCommunity.bShow = bShow
    sSobNpcCommunity.uiTriggerId = uiTriggerId
    sSobNpcCommunity.byInputType = byInputType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobNpcCommunity
    msg.pData = void(sSobNpcCommunity)
    _SendMsg(msg)

def SobTriggerObjCommunity(self, hSerialId, bShow, uiTriggerId, byInputType) -> None:
    sSobTriggerObjCommunity: "SNtlEventSobTriggerObjCommunity" = None
    sSobTriggerObjCommunity.hSerialId = hSerialId
    sSobTriggerObjCommunity.bShow = bShow
    sSobTriggerObjCommunity.uiTriggerId = uiTriggerId
    sSobTriggerObjCommunity.byInputType = byInputType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobTriggerObjCommunity
    msg.pData = void(sSobTriggerObjCommunity)
    _SendMsg(msg)

def SobPrivateShopCommunity(self, hSerialId, bOwnerEmpty, byShopState) -> None:
    sSobPrivateShopCommunity: "SNtlEventSobPrivateShopCommunity" = None
    sSobPrivateShopCommunity.hSerialId = hSerialId
    sSobPrivateShopCommunity.bOwnerEmpty = bOwnerEmpty
    sSobPrivateShopCommunity.byShopState = byShopState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobPrivateShopCommunity
    msg.pData = void(sSobPrivateShopCommunity)
    _SendMsg(msg)

def SobDynamicObjCommunity(self, hSerialId, bShow) -> None:
    sSobDynamicObjCommunity: "SNtlEventSobDynamicObjCommunity" = None
    sSobDynamicObjCommunity.hSerialId = hSerialId
    sSobDynamicObjCommunity.bShow = bShow

    SEND_MSG( g_EventSobDynamicObjCommunity, sSobDynamicObjCommunity )

def SobTargetUpdate(self, hSerialId, bShow) -> None:
    sSobTargetInfoUpdate: "SNtlEventSobTargetInfoUpdate" = None
    sSobTargetInfoUpdate.hSerialId = hSerialId
    sSobTargetInfoUpdate.bShow = bShow

    SEND_MSG(g_EventSobTargetInfoUpdate, sSobTargetInfoUpdate)

def SobTargetChanged(self, hObject, hTarget) -> None:
    sInfo: "SNtlEventSobTargetChanged" = None
    sInfo.hSerialId = hObject
    sInfo.hTarget = hTarget

    SEND_MSG(g_EventSobTargetChanged, sInfo)

def SobPickWorldItem(self, hSerialId) -> None:
    sSobPickWorldItem: "SNtlEventSobPickWorldItem" = None
    sSobPickWorldItem.hSerialId = hSerialId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobPickWorldItem
    msg.pData = void(sSobPickWorldItem)
    _SendMsg(msg)


def SobCastingDirect(self, pActor, bSkillOrItemCasting, bStartOrEnd) -> None:
    sSobCastingDirect: "SNtlEventSobCastingDirect" = None
    sSobCastingDirect.pActor = pActor
    sSobCastingDirect.bSkillOrItemCasting = bSkillOrItemCasting
    sSobCastingDirect.bStartOrEnd = bStartOrEnd

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobCastingDirect
    msg.pData = void(sSobCastingDirect)
    _SendMsg(msg)


def SobRevivalNotify(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobRevivalNotify
    msg.pData = None
    _SendMsg(msg)


def PartyUpdate(self, iMessage, hSerial=INVALID_SERIAL_ID */, uiValue=0 */, iValue2=0 */) -> None:
    sPartyUpdate: "SNtlEventPartyUpdate" = None
    sPartyUpdate.iMessage = iMessage
    sPartyUpdate.hSerialId = hSerial
    sPartyUpdate.uiValue = uiValue
    sPartyUpdate.iValue2 = iValue2

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPartyUpdate
    msg.pData = void(sPartyUpdate)

    _SendMsg(msg)

def PartyCreate(self, pcName) -> None:
    sPartyCreate: "SNtlEventPartyCreate" = None
    sPartyCreate.pcName = pcName

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPartyCreate
    msg.pData = void(sPartyCreate)

    _SendMsg(msg)

def PartyDisband(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventPartyLeave

    _SendMsg(msg)

def PartyMemberAdd(self, hSerial, pwcName, byRace=0 */, byClass=0 */, byLevel=0 */, curLP=0 */, maxLP=0 */, wCurEP=0 */, wMaxEP=0 */, uiWorldTableIndex=0xffffffff */, uiWorldID=0xffffffff */, fX=0. */, fY=0. */, fZ=0. */) -> None:
    sPartyAdd: "SNtlEventPartyAdd" = None
    sPartyAdd.hSerial = hSerial
    sPartyAdd.pcName = pwcName
    sPartyAdd.byRace = byRace
    sPartyAdd.byClass = byClass
    sPartyAdd.byLevel = byLevel
    sPartyAdd.curLP = curLP
    sPartyAdd.maxLP = maxLP
    sPartyAdd.wCurEP = wCurEP
    sPartyAdd.wMaxEP = wMaxEP
    sPartyAdd.uiWorldTableIndex = uiWorldTableIndex
    sPartyAdd.uiWorldID = uiWorldID
    sPartyAdd.v3Pos.x = fX
    sPartyAdd.v3Pos.y = fY
    sPartyAdd.v3Pos.z = fZ

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPartyMemberAdd
    msg.pData = void(sPartyAdd)
    _SendMsg(msg)

def PartyMemberDel(self, hSerialId) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventPartyMemberDel
    msg.pData = void(hSerialId)
    _SendMsg(msg)

def PartyLeaderChange(self, hSerialId) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventPartyLeaderChange
    msg.pData = void(hSerialId)
    _SendMsg(msg)

def PartyUpdateValue(self, iValueType, hSerial=INVALID_SERIAL_ID */, uiValue=0 */, iValue2=0 */) -> None:
    sPacket: "SNtlEventPartyUpdateValue" = None

    sPacket.iValueType = iValueType
    sPacket.hSerial = hSerial
    sPacket.uiValue = uiValue
    sPacket.iValue2 = iValue2

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPartyUpdateValue
    msg.pData = void(sPacket)
    _SendMsg(msg)

def PartyMemberLocation(self, uiSerial, uiWorldID, uiWorldTbl, vCurLoc) -> None:
    sPacket: "SNtlEventPartyMemberLocation" = None

    sPacket.uiSerial = uiSerial
    sPacket.uiWorldID = uiWorldID
    sPacket.uiWorldTbl = uiWorldTbl
    sPacket.vCurLoc = vCurLoc

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPartyMemberLocation
    msg.pData = void(sPacket)
    _SendMsg(msg)

def SLGuildEvent(self, iMessage, uiParam=0xffffffff */, pData=None */, pExData=None*/) -> None:
    sPacket: "SNtlEventGuild" = None

    sPacket.iMessage = iMessage
    sPacket.uiParam = uiParam
    sPacket.pData = pData
    sPacket.pExData = pExData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSLGuild
    msg.pData = void(sPacket)
    _SendMsg(msg)

def NotifyGuildEvent(self, iMessage, uiParam=0xffffffff */) -> None:
    sPacket: "SNtlEventNotifyGuild" = None

    sPacket.iMessage = iMessage
    sPacket.uiParam = uiParam

    msg: "RWS.CMsg" = None
    msg.Id = g_EventNotifyGuild
    msg.pData = void(sPacket)
    _SendMsg(msg)

def ChangeGuildName(self, hHandle, pwcGuildName) -> None:
    sPacket: "SNtlEventChangleGuildName" = None

    sPacket.hSerialId = hHandle
    sPacket.pwcGuildName = pwcGuildName

    msg: "RWS.CMsg" = None
    msg.Id = g_EventChangeGuildName
    msg.pData = void(sPacket)
    _SendMsg(msg)

def ChangeGuildEmblem(self, hHandle, byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor) -> None:
    sPacket: "SNtlEventChangleGuildEmblem" = None

    sPacket.hHandle = hHandle
    sPacket.byTypeA = byTypeA
    sPacket.byTypeAColor = byTypeAColor
    sPacket.byTypeB = byTypeB
    sPacket.byTypeBColor = byTypeBColor
    sPacket.byTypeC = byTypeC
    sPacket.byTypeCColor = byTypeCColor

    msg: "RWS.CMsg" = None
    msg.Id = g_EventChangeGuildEmblem
    msg.pData = void(sPacket)
    _SendMsg(msg)

def GuildWarehouseEvent(self, byMessage, uiParam=0xffffffff */, uiParam2=0xffffffff */) -> None:
    sPacket: "SNtlGuildWarehouse" = None
    sPacket.byMessage = byMessage
    sPacket.uiParam = uiParam
    sPacket.uiParam2 = uiParam2

    msg: "RWS.CMsg" = None
    msg.Id = g_EventGuildWarehouse
    msg.pData = void(sPacket)
    _SendMsg(msg)

def GuildWarehousePostEvent(self, byMessage, uiParam=0xffffffff */, uiParam2=0xffffffff */) -> None:
    sPacket: "SNtlGuildWarehouse" = None
    sPacket.byMessage = byMessage
    sPacket.uiParam = uiParam
    sPacket.uiParam2 = uiParam2

    msg: "RWS.CMsg" = None
    msg.Id = g_EventGuildWarehouse
    msg.pData = void(sPacket)

    PostMsg(msg, void(sPacket), len(SNtlGuildWarehouse))

def GuildWarehouseNotify(self, byMessage, uiParam=0xffffffff */, uiParam2=0xffffffff */) -> None:
    sPacket: "SNtlGuildWarehouseNotify" = None
    sPacket.byMessage = byMessage
    sPacket.uiParam = uiParam
    sPacket.uiParam2 = uiParam2

    msg: "RWS.CMsg" = None
    msg.Id = g_EventGuildWarehouseNotify
    msg.pData = void(sPacket)
    _SendMsg(msg)

def GuildWarehouseItemInfo(self, byPlace, byItemCount, pData) -> None:
    sPacket: "SNtlGuildWarehouseItemInfo" = None

    sPacket.byPlace = byPlace
    sPacket.byItemCount = byItemCount
    sPacket.pData = pData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventGuildWarehouseItemInfo
    msg.pData = void(sPacket)
    _SendMsg(msg)

def GuildWarehouseItemMove(self, hSrcItem, hDestItem, bySrcPlace, bySrcPos, byDestPlace, byDestPos) -> None:
    sPacket: "SNtlGuildWarehouseItemMove" = None

    sPacket.hSrcItem = hSrcItem
    sPacket.hDestItem = hDestItem
    sPacket.bySrcPlace = bySrcPlace
    sPacket.bySrcPos = bySrcPos
    sPacket.byDestPlace = byDestPlace
    sPacket.byDestPos = byDestPos

    msg: "RWS.CMsg" = None
    msg.Id = g_EventGuildWarehouseItemMove
    msg.pData = void(sPacket)
    _SendMsg(msg)

def GuildWarehouseItemStackMove(self, hSrcItem, hDestItem, bySrcPlace, bySrcPos, byDestPlace, byDestPos, byStackCount, byStackCount2) -> None:
    sPacket: "SNtlGuildWarehouseItemStackMove" = None

    sPacket.hSrcItem = hSrcItem
    sPacket.hDestItem = hDestItem
    sPacket.bySrcPlace = bySrcPlace
    sPacket.bySrcPos = bySrcPos
    sPacket.byDestPlace = byDestPlace
    sPacket.byDestPos = byDestPos
    sPacket.bySrcStackCount = byStackCount
    sPacket.byDestStackCount = byStackCount2

    msg: "RWS.CMsg" = None
    msg.Id = g_EventGuildWarehouseItemStackMove
    msg.pData = void(sPacket)
    _SendMsg(msg)

def DojoEvent(self, byDojoEvent, uiParam=0xffffffff */, pExData=None */, pExData2=None */, pExData3=None */) -> None:
    sPacket: "SNtlEventDojo" = None

    sPacket.byDojoEvent = byDojoEvent
    sPacket.uiParam = uiParam
    sPacket.pExData = pExData
    sPacket.pExData2 = pExData2
    sPacket.pExData3 = pExData3

    msg: "RWS.CMsg" = None
    msg.Id = g_EventDojo
    msg.pData = void(sPacket)
    _SendMsg(msg)

def DojoEventNotify(self, byDojoEvent, uiParam=0xffffffff */, pExData=None */, pExData2=None */, pExData3=None */) -> None:
    sPacket: "SNtlEventDojo" = None

    sPacket.byDojoEvent = byDojoEvent
    sPacket.uiParam = uiParam
    sPacket.pExData = pExData
    sPacket.pExData2 = pExData2
    sPacket.pExData3 = pExData3

    msg: "RWS.CMsg" = None
    msg.Id = g_EventDojoNotify
    msg.pData = void(sPacket)
    _SendMsg(msg)

def ScrambleDefaultInfo(self, uiDojoTableIndex, uiDefenceGuildID, uiOffenceGuildID, pwcDefenceGuildName, pwcOffenceGuildName, pDefenceGuildEmblem, pOffenceGuildEmblem) -> None:
    sPacket: "SNtlEventScrambleDefaultInfo" = None

    sPacket.uiDojoTableIndex = uiDojoTableIndex
    sPacket.uiDefenceGuildID = uiDefenceGuildID
    sPacket.uiOffenceGuildID = uiOffenceGuildID
    sPacket.pwcDefenceGuildName = pwcDefenceGuildName
    sPacket.pwcOffenceGuildName = pwcOffenceGuildName
    sPacket.pDefenceGuildEmblem = pDefenceGuildEmblem
    sPacket.pOffenceGuildEmblem = pOffenceGuildEmblem

    msg: "RWS.CMsg" = None
    msg.Id = g_EventScrambleDefaultInfo
    msg.pData = void(sPacket)
    _SendMsg(msg)

def ScrambleDefaultInfoNotify(self, uiDojoTableIndex, uiDefenceGuildID, uiOffenceGuildID, pwcDefenceGuildName, pwcOffenceGuildName, pDefenceGuildEmblem, pOffenceGuildEmblem) -> None:
    sPacket: "SNtlEventScrambleDefaultInfo" = None

    sPacket.uiDojoTableIndex = uiDojoTableIndex
    sPacket.uiDefenceGuildID = uiDefenceGuildID
    sPacket.uiOffenceGuildID = uiOffenceGuildID
    sPacket.pwcDefenceGuildName = pwcDefenceGuildName
    sPacket.pwcOffenceGuildName = pwcOffenceGuildName
    sPacket.pDefenceGuildEmblem = pDefenceGuildEmblem
    sPacket.pOffenceGuildEmblem = pOffenceGuildEmblem

    msg: "RWS.CMsg" = None
    msg.Id = g_EventScrambleDefaultInfoNotify
    msg.pData = void(sPacket)
    _SendMsg(msg)

def DojoState(self, uiDojoTableIndex, byDojoState, ui64time) -> None:
    sPacket: "SNtlEventDojoMessage" = None

    sPacket.uiDojoTableIndex = uiDojoTableIndex
    sPacket.byDojoState = byDojoState
    sPacket.ui64time = ui64time

    msg: "RWS.CMsg" = None
    msg.Id = g_EventDojoState
    msg.pData = void(sPacket)
    _SendMsg(msg)

def DojoStateNotify(self, uiDojoTableIndex, byDojoState, ui64time) -> None:
    sPacket: "SNtlEventDojoMessage" = None

    sPacket.uiDojoTableIndex = uiDojoTableIndex
    sPacket.byDojoState = byDojoState
    sPacket.ui64time = ui64time

    msg: "RWS.CMsg" = None
    msg.Id = g_EventDojoStateNotify
    msg.pData = void(sPacket)
    _SendMsg(msg)

def HTBRPStock(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventHTBRPStock
    msg.pData = None
    _SendMsg(msg)

def HTBRPResult(self, iAttackPoint, iDefenderPoint, bWin, bAttacker) -> None:
    sPacket: "SNtlEventHTPRpResult" = None

    sPacket.iAttackPoint = iAttackPoint
    sPacket.iDefenderPoint = iDefenderPoint
    sPacket.bWin = bWin
    sPacket.bAttacker = bAttacker

    msg: "RWS.CMsg" = None
    msg.Id = g_EventHTBRPResult
    msg.pData = void(sPacket)
    _SendMsg(msg)

def HelpHintEvent(self, uiHelpHint) -> None:
    sHelpHint: "SNtlEventHelpHint" = None

    sHelpHint.uiHelpHint = uiHelpHint

    msg: "RWS.CMsg" = None
    msg.Id = g_EventHelpHint
    msg.pData = void(sHelpHint)
    _SendMsg(msg)

def BindEvent(self, byBindType, uiWorldID, uiBindObjectTblIdx) -> None:
    sBind: "SNtlEventBind" = None
    sBind.byBindType = byBindType
    sBind.BindedWorldID = uiWorldID
    sBind.uiBindObjectTblIdx = uiBindObjectTblIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventBind
    msg.pData = sBind
    _SendMsg(msg)

def BindNotify(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventBindNotify
    msg.pData = None
    _SendMsg(msg)

def SobGetState(self, hSerialId, byServerState, byClientState, chClientState) -> None:
    sSobGetState: "SNtlEventSobGetState" = None
    sSobGetState.hSerialId = hSerialId
    sSobGetState.byServerState = 0
    sSobGetState.byClientState = 0
    sSobGetState.chClientState = ""

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobGetState
    msg.pData = void(sSobGetState)
    _SendMsg(msg)

    byServerState = sSobGetState.byServerState
    byClientState = sSobGetState.byClientState
    chClientState = sSobGetState.chClientState

def SobGetFightingMode(self, hSerialId, bFightingMode) -> None:
    sSobGetFightingMode: "SNtlEventSobGetFightingMode" = None
    sSobGetFightingMode.hSerialId = hSerialId
    sSobGetFightingMode.bFightingMode = 0

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobGetFightingMode
    msg.pData = void(sSobGetFightingMode)
    _SendMsg(msg)

    bFightingMode = sSobGetFightingMode.bFightingMode

def SobGetAirMode(self, hSerialId, bAirMode) -> None:
    sSobGetAirMode: "SNtlEventSobGetAirMode" = None
    sSobGetAirMode.hSerialId = hSerialId
    sSobGetAirMode.bAirMode = 0

    msg: "RWS.CMsg" = None
    msg.Id = g_EventSobGetFightingMode
    msg.pData = void(sSobGetAirMode)
    _SendMsg(msg)

    bAirMode = sSobGetAirMode.bAirMode


def ReloadTS(self) -> None:
    sReloadTS: "sNtlEventReloadTS" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventReloadTS
    msg.pData = void(sReloadTS)
    _SendMsg(msg)

def RegQuest_Nfy(self, sTSKey, bNewRegister, bQuestShare, uiQuestAreaName, uiQuestState, uiQuestTitle, uiQuestGoal, eQuestSortType) -> None:
    sRegQuestNfy: "SNtlEventRegQuest_Nfy" = None
    sRegQuestNfy.sTSKey = sTSKey
    sRegQuestNfy.bNewRegister = bNewRegister
    sRegQuestNfy.bQuestShare = bQuestShare
    sRegQuestNfy.uiQuestAreaName = uiQuestAreaName
    sRegQuestNfy.uiQuestState = uiQuestState
    sRegQuestNfy.uiQuestTitle = uiQuestTitle
    sRegQuestNfy.uiQuestGoal = uiQuestGoal
    sRegQuestNfy.eQuestSortType = eQuestSortType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRegQuest_Nfy
    msg.pData = void(sRegQuestNfy)
    _SendMsg(msg)


def UnregQuest_Nfy(self, sTSKey) -> None:
    sUnregQuestNfy: "SNtlEventUnregQuest_Nfy" = None
    sUnregQuestNfy.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventUnregQuest_Nfy
    msg.pData = void(sUnregQuestNfy)
    _SendMsg(msg)

def ShowQuestWindow(self, sTSKey) -> None:
    sShowQuestWindow: "SNtlEventShowQuestWindow" = None
    sShowQuestWindow.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventShowQuestWindow
    msg.pData = void(sShowQuestWindow)
    _SendMsg(msg)


def ShowQuestWindow_Nfy(self, sTSKey, uiQuestAreaName, uiQuestTitle, uiQuestSort, uiQuestGrade, eGradeType, uiQuestGoal, uiQuestContents, psDefaultReward, psSelectReward, uiRewardExp, uiRewardZeni, eEvtInfoType, uEvtInfoData, uiTimeLimit, uiEventType, uiEventID, bIsEventStarter) -> None:

    sShowQuestWindow_Nfy: "SNtlEventShowQuestWindow_Nfy" = None
    sShowQuestWindow_Nfy.sTSKey = sTSKey
    sShowQuestWindow_Nfy.uiQuestAreaName = uiQuestAreaName
    sShowQuestWindow_Nfy.uiQuestTitle = uiQuestTitle
    sShowQuestWindow_Nfy.uiQuestSort = uiQuestSort
    sShowQuestWindow_Nfy.uiQuestGrade = uiQuestGrade
    sShowQuestWindow_Nfy.eGradeType = eGradeType
    sShowQuestWindow_Nfy.uiQuestGoal = uiQuestGoal
    sShowQuestWindow_Nfy.uiQuestContents = uiQuestContents
    sShowQuestWindow_Nfy.uiEventType = uiEventType
    sShowQuestWindow_Nfy.uiEventID = uiEventID
    sShowQuestWindow_Nfy.bIsEventStarter = bIsEventStarter

    sShowQuestWindow_Nfy.uiRewardExp = uiRewardExp
    sShowQuestWindow_Nfy.uiRewardZeni = uiRewardZeni

    if psDefaultReward:
        memcpy( sShowQuestWindow_Nfy.sDefaultReward, psDefaultReward, len(sShowQuestWindow_Nfy.sDefaultReward) )
    else:
        memset( sShowQuestWindow_Nfy.sDefaultReward, 0xff, len(sShowQuestWindow_Nfy.sDefaultReward) )

    if psSelectReward:
        memcpy( sShowQuestWindow_Nfy.sSelectReward, psSelectReward, len(sShowQuestWindow_Nfy.sSelectReward) )
    else:
        memset( sShowQuestWindow_Nfy.sSelectReward, 0xff, len(sShowQuestWindow_Nfy.sSelectReward) )

    sShowQuestWindow_Nfy.eEvtInfoType = eEvtInfoType
    memcpy( sShowQuestWindow_Nfy.uEvtInfoData, uEvtInfoData, len(sShowQuestWindow_Nfy.uEvtInfoData) )
    sShowQuestWindow_Nfy.uiTimeLimit = uiTimeLimit

    msg: "RWS.CMsg" = None
    msg.Id = g_EventShowQuestWindow_Nfy
    msg.pData = void(sShowQuestWindow_Nfy)
    _SendMsg(msg)

def UpdateQuestState_Nfy(self, sTSKey, bOutStateMsg, uiUpdatedQuestFlag, uiQuestState, uiQuestTitle, eEvtInfoType, uEvtInfoData, uiEventType, uiEventID, bIsEventStarter, indicatorTargetPos, indicatorTargetWorldID, indicatorNpcTblidx) -> None:
    sUpdateQuestStateNfy: "SNtlEventUpdateQuestState_Nfy" = None
    sUpdateQuestStateNfy.sTSKey = sTSKey
    sUpdateQuestStateNfy.bOutStateMsg = bOutStateMsg
    sUpdateQuestStateNfy.uiUpdatedQuestFlag = uiUpdatedQuestFlag
    sUpdateQuestStateNfy.uiQuestState = uiQuestState
    sUpdateQuestStateNfy.uiQuestTitle = uiQuestTitle
    sUpdateQuestStateNfy.eEvtInfoType = eEvtInfoType
    memcpy( sUpdateQuestStateNfy.uEvtInfoData, uEvtInfoData, len( uSTOC_EVT_DATA ) )
    sUpdateQuestStateNfy.uiEventType = uiEventType
    sUpdateQuestStateNfy.uiEventID = uiEventID
    sUpdateQuestStateNfy.bIsEventStarter = bIsEventStarter
    sUpdateQuestStateNfy.indicatorTargetPos = indicatorTargetPos
    sUpdateQuestStateNfy.indicatorTargetWorldID = indicatorTargetWorldID
    sUpdateQuestStateNfy.indicatorNpcTblidx = indicatorNpcTblidx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventUpdateQuestState_Nfy
    msg.pData = void(sUpdateQuestStateNfy)
    _SendMsg(msg)

def UpdateQuestProgressInfo_Nfy(self, sTSKey, eEvtInfoType, uEvtInfoData, uiTimeLimit) -> None:
    sUpdateQuestProgressInfoNfy: "SNtlEventUpdateQuestProgressInfo_Nfy" = None
    sUpdateQuestProgressInfoNfy.sTSKey = sTSKey
    sUpdateQuestProgressInfoNfy.eEvtInfoType = eEvtInfoType
    memcpy( sUpdateQuestProgressInfoNfy.uEvtInfoData, uEvtInfoData, len(sUpdateQuestProgressInfoNfy.uEvtInfoData) )
    sUpdateQuestProgressInfoNfy.uiTimeLimit = uiTimeLimit

    msg: "RWS.CMsg" = None
    msg.Id = g_EventUpdateQuestProgressInfo_Nfy
    msg.pData = void(sUpdateQuestProgressInfoNfy)
    _SendMsg(msg)

def GiveUpQuest(self, sTSKey) -> None:
    sGiveUpQuest: "SNtlEventGiveUpQuest" = None
    sGiveUpQuest.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventGiveUpQuest
    msg.pData = void(sGiveUpQuest)
    _SendMsg(msg)

def ShowIndicator(self, sTSKey, bAuto) -> None:
    sShowIndicator: "SNtlEventShowIndicator" = None
    sShowIndicator.sTSKey = sTSKey
    sShowIndicator.bAuto = bAuto

    msg: "RWS.CMsg" = None
    msg.Id = g_EventShowIndicator
    msg.pData = void(sShowIndicator)
    _SendMsg(msg)

def HideIndicator(self, sTSKey) -> None:
    sHideIndicator: "SNtlEventHideIndicator" = None
    sHideIndicator.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventHideIndicator
    msg.pData = void(sHideIndicator)
    _SendMsg(msg)

def ShowIndicator_Nfy(self, sTSKey, uiQState, uiQuestTitle, uiQuestGoal, eEvtInfoType, uEvtInfoData, uiTimeLimit, bAuto, indicatorTargetPos, indicatorTargetWorldID, indicatorNpcTblidx, m_eGradeType) -> None:
    sShowIndicatorNfy: "SNtlEventShowIndicator_Nfy" = None
    sShowIndicatorNfy.sTSKey = sTSKey
    sShowIndicatorNfy.uiQState = uiQState
    sShowIndicatorNfy.uiQuestTitle = uiQuestTitle
    sShowIndicatorNfy.uiQuestGoal = uiQuestGoal
    sShowIndicatorNfy.eEvtInfoType = eEvtInfoType
    sShowIndicatorNfy.uEvtInfoData = uEvtInfoData
    memcpy(sShowIndicatorNfy.uEvtInfoData, uEvtInfoData, len(sShowIndicatorNfy.uEvtInfoData))
    sShowIndicatorNfy.uiTimeLimit = uiTimeLimit
    sShowIndicatorNfy.bAuto = bAuto
    sShowIndicatorNfy.indicatorTargetPos = indicatorTargetPos
    sShowIndicatorNfy.indicatorTargetWorldID = indicatorTargetWorldID
    sShowIndicatorNfy.indicatorNpcTblidx = indicatorNpcTblidx
    sShowIndicatorNfy.m_eGradeType = m_eGradeType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventShowIndicator_Nfy
    msg.pData = void(sShowIndicatorNfy)
    _SendMsg(msg)

def DoQuest(self, sQuestInfo, eEventGenType, uiOwnerID, bTransCameraCtrlRight) -> None:
    sDoQuest: "SNtlEventDoQuest" = None
    sDoQuest.sQuestInfo = sQuestInfo
    sDoQuest.eEventGenType = eEventGenType
    sDoQuest.uiOwnerID = uiOwnerID
    sDoQuest.bTransCameraCtrlRight = bTransCameraCtrlRight

    msg: "RWS.CMsg" = None
    msg.Id = g_EventDoQuest
    msg.pData = void(sDoQuest)
    _SendMsg(msg)

def QuestProposalDialog_Req(self, sTSKey, bDisplaySummary, uiQuestTitle, uiQuestGoal, uiQuestSort, uiQuestGrade, eGradeType, uiQuestContents, psDefaultReward, psSelectReward, uiRewardExp, uiRewardZeni) -> None:
    sQuestProposalDialogReq: "SNtlEventQuestProposalDialog_Req" = None
    sQuestProposalDialogReq.sTSKey = sTSKey
    sQuestProposalDialogReq.bDisplaySummary = bDisplaySummary
    sQuestProposalDialogReq.uiQuestTitle = uiQuestTitle
    sQuestProposalDialogReq.uiQuestGoal = uiQuestGoal
    sQuestProposalDialogReq.uiQuestSort = uiQuestSort
    sQuestProposalDialogReq.uiQuestGrade = uiQuestGrade
    sQuestProposalDialogReq.eGradeType = eGradeType
    sQuestProposalDialogReq.uiQuestContents = uiQuestContents
    sQuestProposalDialogReq.uiRewardExp = uiRewardExp
    sQuestProposalDialogReq.uiRewardZeni = uiRewardZeni

    if psDefaultReward:
        memcpy( sQuestProposalDialogReq.sDefaultReward, psDefaultReward, len(sQuestProposalDialogReq.sDefaultReward) )
    else:
        memset( sQuestProposalDialogReq.sDefaultReward, 0xffffffff, len(sQuestProposalDialogReq.sDefaultReward) )

    if psSelectReward:
        memcpy( sQuestProposalDialogReq.sSelectReward, psSelectReward, len(sQuestProposalDialogReq.sSelectReward) )
    else:
        memset( sQuestProposalDialogReq.sSelectReward, 0xffffffff, len(sQuestProposalDialogReq.sSelectReward) )

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestProposalDialog_Req
    msg.pData = void(sQuestProposalDialogReq)
    _SendMsg(msg)

def QuestProposalDialog_Res(self, bResult, sTSKey) -> None:
    sQuestProposalDialogRes: "SNtlEventQuestProposalDialog_Res" = None
    sQuestProposalDialogRes.bResult = bResult
    sQuestProposalDialogRes.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestProposalDialog_Res
    msg.pData = void(sQuestProposalDialogRes)
    _SendMsg(msg)

def QuestUserSelectDialog_Req(self, sTSKey, uiTargetType, uiTargetTblIdx, uiQuestTitle, uiConv, nBranchCnt, pBranchInfo) -> None:
    sQuestUserSelectDialogReq: "SNtlEventQuestUserSelectDialog_Req" = None
    sQuestUserSelectDialogReq.sTSKey = sTSKey
    sQuestUserSelectDialogReq.uiTargetType = uiTargetType
    sQuestUserSelectDialogReq.uiTargetTblIdx = uiTargetTblIdx
    sQuestUserSelectDialogReq.uiQuestTitle = uiQuestTitle
    sQuestUserSelectDialogReq.uiConv = uiConv
    sQuestUserSelectDialogReq.nBranchCnt = nBranchCnt
    memcpy( sQuestUserSelectDialogReq.asBranchInfo, pBranchInfo, len(sQuestUserSelectDialogReq.asBranchInfo) )

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestUserSelectDialog_Req
    msg.pData = void(sQuestUserSelectDialogReq)
    _SendMsg(msg)

def QuestUserSelectDialog_Res(self, bResult, sTSKey, tcSelID) -> None:
    sQuestUserSelectDialogRes: "SNtlEventQuestUserSelectDialog_Res" = None
    sQuestUserSelectDialogRes.bResult = bResult
    sQuestUserSelectDialogRes.sTSKey = sTSKey
    sQuestUserSelectDialogRes.tcSelID = tcSelID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestUserSelectDialog_Res
    msg.pData = void(sQuestUserSelectDialogRes)
    _SendMsg(msg)

def QuestNarrationUserSelectDialog_Req(self, sTSKey, eProgState, uiConv, nBranchCnt, pBranchInfo) -> None:
    sData: "SNtlEventQuestNarrationUserSelectDialog_Req" = None
    sData.sTSKey = sTSKey
    sData.eProgState = eProgState
    sData.uiConv = uiConv
    sData.nBranchCnt = nBranchCnt
    memcpy( sData.asBranchInfo, pBranchInfo, len(sData.asBranchInfo) )

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestNarrationUserSelectDialog_Req
    msg.pData = void( sData )
    _SendMsg( msg )

def QuestNarrationUserSelectDialog_Res(self, bResult, sTSKey, tcSelID) -> None:
    sData: "SNtlEventQuestNarrationUserSelectDialog_Res" = None
    sData.bResult = bResult
    sData.sTSKey = sTSKey
    sData.tcSelID = tcSelID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestNarrationUserSelectDialog_Res
    msg.pData = void(sData)
    _SendMsg(msg)

def TSFinished(self, byTSType, tID) -> None:
    sData: "SNtlEventTSFinished" = None
    sData.byTSType = byTSType
    sData.tID = tID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSFinished
    msg.pData = void(sData)
    _SendMsg(msg)

def TSSkipContainer(self, tID, tcID) -> None:
    sData: "SNtlEventTSSkipContainer" = None
    sData.tID = tID
    sData.tcID = tcID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSSkipContainer
    msg.pData = void(sData)
    _SendMsg(msg)

def QuestRewardDialog_Req(self, sTSKey, eRewardType, uiLimitTime, uiQuestTitle, uiQuestGoal, uiQuestSort, uiQuestGrade, eGradeType, uiQuestContents, psDefaultReward, psSelectReward, uiRewardExp, uiRewardZeni) -> None:
    sQuestRewardDialogReq: "SNtlEventQuestRewardDialog_Req" = None
    sQuestRewardDialogReq.sTSKey = sTSKey
    sQuestRewardDialogReq.eRewardType = eRewardType
    sQuestRewardDialogReq.uiLimitTime = uiLimitTime
    sQuestRewardDialogReq.uiQuestTitle = uiQuestTitle
    sQuestRewardDialogReq.uiQuestGoal = uiQuestGoal
    sQuestRewardDialogReq.uiQuestSort = uiQuestSort
    sQuestRewardDialogReq.uiQuestGrade = uiQuestGrade
    sQuestRewardDialogReq.eGradeType = eGradeType
    sQuestRewardDialogReq.uiQuestContents = uiQuestContents
    memcpy( sQuestRewardDialogReq.sDefaultReward, psDefaultReward, len(sQuestRewardDialogReq.sDefaultReward) )
    memcpy( sQuestRewardDialogReq.sSelectReward, psSelectReward, len(sQuestRewardDialogReq.sSelectReward) )
    sQuestRewardDialogReq.uiRewardExp = uiRewardExp
    sQuestRewardDialogReq.uiRewardZeni = uiRewardZeni

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestRewardDialog_Req
    msg.pData = void(sQuestRewardDialogReq)
    _SendMsg(msg)

def QuestRewardDialog_Res(self, bResult, sTSKey, nSelRwdIdx) -> None:
    sQuestRewardDialogRes: "SNtlEventQuestRewardDialog_Res" = None
    sQuestRewardDialogRes.bResult = bResult
    sQuestRewardDialogRes.sTSKey = sTSKey
    sQuestRewardDialogRes.nSelRwdIdx = nSelRwdIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestRewardDialog_Res
    msg.pData = void(sQuestRewardDialogRes)
    _SendMsg(msg)

def QuestNarrationDialog_Req(self, sTSKey, eProgState, eOwnerType, uiOwnerIdx, eOwnerState, eDialogDirType, uiDialog, eGUIType, uiMaxLifeTime) -> None:
    sQuestNarrationDialogReq: "SNtlEventQuestNarrationDialog_Req" = None
    sQuestNarrationDialogReq.sTSKey = sTSKey
    sQuestNarrationDialogReq.eProgState = eProgState
    sQuestNarrationDialogReq.eOwnerType = eOwnerType
    sQuestNarrationDialogReq.uiOwnerIdx = uiOwnerIdx
    sQuestNarrationDialogReq.eOwnerState = eOwnerState
    sQuestNarrationDialogReq.eDialogDirType = eDialogDirType
    sQuestNarrationDialogReq.uiDialog = uiDialog
    sQuestNarrationDialogReq.eGUIType = eGUIType
    sQuestNarrationDialogReq.uiMaxLifeTime = uiMaxLifeTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestNarrationDialog_Req
    msg.pData = void(sQuestNarrationDialogReq)
    _SendMsg(msg)

def QuestNarrationDialog_Res(self, bResult, sTSKey) -> None:
    sQuestNarrationDialogRes: "SNtlEventQuestNarrationDialog_Res" = None
    sQuestNarrationDialogRes.bResult = bResult
    sQuestNarrationDialogRes.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestNarrationDialog_Res
    msg.pData = void(sQuestNarrationDialogRes)
    _SendMsg(msg)

def QuestNPCDialog_Req(self, sTSKey, eNPCConvType, uiNPCIdx, uiDesc) -> None:
    sQuestNPCDiagReq: "SNtlEventQuestNPCDialog_Req" = None
    sQuestNPCDiagReq.sTSKey = sTSKey
    sQuestNPCDiagReq.eNPCConvType = eNPCConvType
    sQuestNPCDiagReq.uiNPCIdx = uiNPCIdx
    sQuestNPCDiagReq.uiDesc = uiDesc

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestNPCDialog_Req
    msg.pData = void(sQuestNPCDiagReq)
    _SendMsg(msg)

def QuestNPCDialog_Res(self, sTSKey) -> None:
    sQuestNPCDiagRes: "SNtlEventQuestNPCDialog_Res" = None
    sQuestNPCDiagRes.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestNPCDialog_Res
    msg.pData = void(sQuestNPCDiagRes)
    _SendMsg(msg)

def QuestShare_Nfy(self, sTSKey) -> None:
    sQuestShareNfy: "SNtlEventQuestShare_Nfy" = None
    sQuestShareNfy.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestShare_Nfy
    msg.pData = void(sQuestShareNfy)
    _SendMsg(msg)

def QuestAcceptProposal_Nfy(self, sTSKey) -> None:
    sQuestAcceptProposal_Nfy: "SNtlEventQuestAcceptProposal_Nfy" = None
    sQuestAcceptProposal_Nfy.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestAcceptProposal_Nfy
    msg.pData = void(sQuestAcceptProposal_Nfy)
    _SendMsg(msg)

def QuestAcceptReward_Nfy(self, sTSKey, uiQTitle, bOutStateMsg) -> None:
    sQuestAcceptReward_Nfy: "SNtlEventQuestAcceptReward_Nfy" = None
    sQuestAcceptReward_Nfy.sTSKey = sTSKey
    sQuestAcceptReward_Nfy.uiQTitle = uiQTitle
    sQuestAcceptReward_Nfy.bOutStateMsg = bOutStateMsg

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestAcceptReward_Nfy
    msg.pData = void(sQuestAcceptReward_Nfy)
    _SendMsg(msg)

def QuestAcceptGiveUp_Nfy(self, sTSKey, uiQTitle) -> None:
    sQuestAcceptGiveUp_Nfy: "SNtlEventQuestAcceptGiveUp_Nfy" = None
    sQuestAcceptGiveUp_Nfy.sTSKey = sTSKey
    sQuestAcceptGiveUp_Nfy.uiQTitle = uiQTitle

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestAcceptGiveUp_Nfy
    msg.pData = void(sQuestAcceptGiveUp_Nfy)
    _SendMsg(msg)


def RegisterQuestPosMark(self, QMKey, eTargetType, uiTargetWorldTblIdx, uiTargetTableIdx, fTargetPosX, fTargetPosY, fTargetPosZ, uiTooltipTblIdx) -> None:
    sRegisterQuestPosMark: "SNtlEventRegisterQuestPosMark" = None

    sRegisterQuestPosMark.QMKey = QMKey
    sRegisterQuestPosMark.eTargetType = eTargetType
    sRegisterQuestPosMark.uiTargetWorldTblIdx = uiTargetWorldTblIdx
    sRegisterQuestPosMark.uiTargetTableIdx = uiTargetTableIdx
    sRegisterQuestPosMark.fTargetPosX = fTargetPosX
    sRegisterQuestPosMark.fTargetPosY = fTargetPosY
    sRegisterQuestPosMark.fTargetPosZ = fTargetPosZ
    sRegisterQuestPosMark.uiTooltipTblIdx = uiTooltipTblIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRegisterQuestPosMark
    msg.pData = void(sRegisterQuestPosMark)
    _SendMsg(msg)


def UnregisterQuestPosMark(self, QMKey) -> None:
    sUnregisterQuestPosMark: "SNtlEventUnregisterQuestPosMark" = None

    sUnregisterQuestPosMark.QMKey = QMKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventUnregisterQuestPosMark
    msg.pData = void(sUnregisterQuestPosMark)
    _SendMsg(msg)

def ShowQuestPosMark(self, sTSKey, bShow) -> None:
    sShowPosMark: "SNtlEventShowQuestPosMark" = None

    sShowPosMark.sTSKey = sTSKey
    sShowPosMark.bShow = bShow

    msg: "RWS.CMsg" = None
    msg.Id = g_EventShowQuestPosMark
    msg.pData = void( sShowPosMark )
    _SendMsg( msg )

def QuestObjDialog_Req(self, sTSKey, eObjConvType, uiWorldIdx, uiObjIdx, uiDesc) -> None:
    sObjDlg: "SNtlEventQuestObjDialog_Req" = None

    sObjDlg.sTSKey = sTSKey
    sObjDlg.eObjConvType = eObjConvType
    sObjDlg.uiWorldIdx = uiWorldIdx
    sObjDlg.uiObjIdx = uiObjIdx
    sObjDlg.uiDesc = uiDesc

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestObjDialog_Req
    msg.pData = void( sObjDlg )
    _SendMsg( msg )

def QuestObjDialog_Res(self, sTSKey) -> None:
    sObjDlg: "SNtlEventQuestObjDialog_Res" = None

    sObjDlg.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestObjDialog_Res
    msg.pData = void( sObjDlg )
    _SendMsg( msg )

def TutorialNfy(self, uiMessage, bShow=True */, uiParam=0xffffffff */) -> None:
    sTutorialNfy: "SNtlEventTutorialNfy" = None

    sTutorialNfy.uiMessage = uiMessage
    sTutorialNfy.bShow = bShow
    sTutorialNfy.uiParam = uiParam

    msg: "RWS.CMsg" = None
    msg.Id = g_EventShowTutorialNfy
    msg.pData = void( sTutorialNfy )
    _SendMsg( msg )

def RemovingTMQQuest_Nfy(self, tRmvTSId) -> None:
    sData: "SNtlEventTSRemovingTMQQuest_Nfy" = None

    sData.tRmvTSId = tRmvTSId

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSRemovingTMQQuest_Nfy
    msg.pData = void( sData )
    _SendMsg( msg )

def TSPCDialog_Nfy(self, uiMessage) -> None:
    sPCDialog: "SNtlEventTSPCDialog_Nfy" = None

    sPCDialog.uiMessage = uiMessage

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSPCDialog_Nfy
    msg.pData = void( sPCDialog )
    _SendMsg( msg )


def TSMudosaTeleport_Req(self, sTSKey) -> None:
    data: "SNtlEventTSMudosaTeleport_Req" = None

    data.sTSKey = sTSKey

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSMudosaTeleport_Req
    msg.pData = void( data )
    _SendMsg( msg )

def TSMudosaTeleport_Res(self, sTSKey, byMudosaIndex, bCancel) -> None:
    data: "SNtlEventTSMudosaTeleport_Res" = None

    data.sTSKey = sTSKey
    data.byMudosaIndex = byMudosaIndex
    data.bCancel = bCancel

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSMudosaTeleport_Res
    msg.pData = void( data )
    _SendMsg( msg )



def TSItemUse(self, pItemAction) -> None:
    if GetNtlSLGlobal().GetSobAvatar().GetSerialID() != pItemAction.handle:
        return

    sItemUse: "SNtlEventTSItemUse" = None

    sItemUse.pItemAction = pItemAction

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSItemUse
    msg.pData = void( sItemUse )
    _SendMsg( msg )

def TSItemGet(self, uiItemIdx) -> None:
    sItemGet: "SNtlEventTSItemGet" = None

    sItemGet.uiItemIdx = uiItemIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSItemGet
    msg.pData = void( sItemGet )
    _SendMsg( msg )

def TSItemEquip(self, uiItemIdx) -> None:
    sItemEquip: "SNtlEventTSItemEquip" = None

    sItemEquip.uiItemIdx = uiItemIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSItemEquip
    msg.pData = void( sItemEquip )
    _SendMsg( msg )

def TSScoutUse(self, uiItemIdx, uiTargetClassID, uiTargetIdx) -> None:
    sScoutUse: "SNtlEventTSScoutUse" = None

    sScoutUse.uiItemIdx = uiItemIdx
    sScoutUse.uiTargetClassID = uiTargetClassID
    sScoutUse.uiTargetIdx = uiTargetIdx

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSScoutUse
    msg.pData = void( sScoutUse )
    _SendMsg( msg )

def TSSkillUse_Guard(self, hSource) -> None:
    # TS skill use �̺�Ʈ�� �ƹ�Ÿ�� ��ü�� ��츸 �����Ѵ�
    if GetNtlSLGlobal().GetSobAvatar().GetSerialID() != hSource:
        return

    sSkillUse: "SNtlEventTSSkillUse" = None

    sSkillUse.uiSkillType = eEVENT_SKILL_TYPE_GUARD
    sSkillUse.uiSkillIdx = 0xffffffff
    sSkillUse.byRpBonusType = DBO_RP_BONUS_TYPE_INVALID
    memset( sSkillUse.arhTargetHandle, 0xffffffff, len( sSkillUse.arhTargetHandle ) )

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSSkillUse
    msg.pData = void( sSkillUse )
    _SendMsg( msg )

def TSSkillUse_Dash(self, hSource) -> None:
    # TS skill use �̺�Ʈ�� �ƹ�Ÿ�� ��ü�� ��츸 �����Ѵ�
    if GetNtlSLGlobal().GetSobAvatar().GetSerialID() != hSource:
        return

    sSkillUse: "SNtlEventTSSkillUse" = None

    sSkillUse.uiSkillType = eEVENT_SKILL_TYPE_DASH
    sSkillUse.uiSkillIdx = 0xffffffff
    sSkillUse.byRpBonusType = DBO_RP_BONUS_TYPE_INVALID
    memset( sSkillUse.arhTargetHandle, 0xffffffff, len( sSkillUse.arhTargetHandle ) )

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSSkillUse
    msg.pData = void( sSkillUse )
    _SendMsg( msg )

def TSSkillUse_Charging(self, hSource) -> None:
    # TS skill use �̺�Ʈ�� �ƹ�Ÿ�� ��ü�� ��츸 �����Ѵ�
    if GetNtlSLGlobal().GetSobAvatar().GetSerialID() != hSource:
        return

    sSkillUse: "SNtlEventTSSkillUse" = None

    sSkillUse.uiSkillType = eEVENT_SKILL_TYPE_CHARGING
    sSkillUse.uiSkillIdx = 0xffffffff
    sSkillUse.byRpBonusType = DBO_RP_BONUS_TYPE_INVALID
    memset( sSkillUse.arhTargetHandle, 0xffffffff, len( sSkillUse.arhTargetHandle ) )

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSSkillUse
    msg.pData = void( sSkillUse )
    _SendMsg( msg )

def TSSkillUse_Type(self, hSource, uiSkillType) -> None:
    # tw: the air jump / air dash / air accel states raise the TS skill use with only the type
    if GetNtlSLGlobal().GetSobAvatar().GetSerialID() != hSource:
        return

    sSkillUse: "SNtlEventTSSkillUse" = None

    sSkillUse.uiSkillType = uiSkillType
    sSkillUse.uiSkillIdx = 0xffffffff
    sSkillUse.byRpBonusType = DBO_RP_BONUS_TYPE_INVALID
    memset( sSkillUse.arhTargetHandle, 0xffffffff, len( sSkillUse.arhTargetHandle ) )

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSSkillUse
    msg.pData = void( sSkillUse )
    _SendMsg( msg )

def TSSkillUse_Skill(self, hSource, pSkillStuff, pAttackData) -> None:
    # TS skill use �̺�Ʈ�� �ƹ�Ÿ�� ��ü�� ��츸 �����Ѵ�
    if GetNtlSLGlobal().GetSobAvatar().GetSerialID() != hSource:
        return

    sSkillUse: "SNtlEventTSSkillUse" = None

    sSkillUse.uiSkillType = eEVENT_SKILL_TYPE_SKILLIDX
    sSkillUse.uiSkillIdx = pSkillStuff.uiSkillTblId
    sSkillUse.byRpBonusType = pSkillStuff.byRpBonusType

    for i in range(0, NTL_MAX_NUMBER_OF_SKILL_TARGET):
        if i < pAttackData.GetAttackStuffCount():
            sSkillUse.arhTargetHandle[i] = pAttackData.GetAttackStuff( i ).hDefenderSerialId
        else:
            sSkillUse.arhTargetHandle[i] = INVALID_SERIAL_ID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSSkillUse
    msg.pData = void( sSkillUse )
    _SendMsg( msg )

def TSSkillUse_HTB(self, hSource, hTarget, uiSkillTblId) -> None:
    # TS skill use �̺�Ʈ�� �ƹ�Ÿ�� ��ü�� ��츸 �����Ѵ�
    if GetNtlSLGlobal().GetSobAvatar().GetSerialID() != hSource:
        return

    sSkillUse: "SNtlEventTSSkillUse" = None

    sSkillUse.uiSkillIdx = uiSkillTblId
    sSkillUse.byRpBonusType = DBO_RP_BONUS_TYPE_INVALID

    memset( sSkillUse.arhTargetHandle, 0xffffffff, len( sSkillUse.arhTargetHandle ) )
    sSkillUse.arhTargetHandle[0] = hTarget

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSSkillUse
    msg.pData = void( sSkillUse )
    _SendMsg( msg )

def TSRankBattle(self, uiRBTblIdx, eRBCondFlag) -> None:
    sRankBattle: "SNtlEventTSRankBattle" = None

    sRankBattle.uiRBTblIdx = uiRBTblIdx
    sRankBattle.eRBCondFlag = eRBCondFlag

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSRankBattle
    msg.pData = void( sRankBattle )
    _SendMsg( msg )

def TSColTriggerObject(self, hTriggerObject) -> None:
    sObj: "SNtlEventTSColTriggerObject" = None

    sObj.hTriggerObject = hTriggerObject

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSColTriggerObject
    msg.pData = void( sObj )
    _SendMsg( msg )

def TSBindStone(self) -> None:
    sData: "SNtlEventTSBindStone" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSBindStone
    msg.pData = void( sData )
    _SendMsg( msg )

def TSSearchQuest(self) -> None:
    sData: "SNtlEventTSSearchQuest" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSSearchQuest
    msg.pData = void( sData )
    _SendMsg( msg )

def TSItemUpgrade(self) -> None:
    sData: "SNtlEventTSItemUpgrade" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSItemUpgrade
    msg.pData = void( sData )
    _SendMsg( msg )

def TSTeleport(self) -> None:
    sData: "SNtlEventTSTeleport" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSTeleport
    msg.pData = void( sData )
    _SendMsg( msg )

def TSBudokai(self) -> None:
    sData: "SNtlEventTSBudokai" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSBudokai
    msg.pData = void( sData )
    _SendMsg( msg )

def TSSlotMachine(self) -> None:
    sData: "SNtlEventTSSlotMachine" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSSlotMachine
    msg.pData = void( sData )
    _SendMsg( msg )

def TSHoipoiMix(self) -> None:
    sData: "SNtlEventTSHoipoiMix" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSHoipoiMix
    msg.pData = void( sData )
    _SendMsg( msg )

def TSPrivateShop(self) -> None:
    sData: "SNtlEventTSPrivateShop" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSPrivateShop
    msg.pData = void( sData )
    _SendMsg( msg )

def TSFreeBattle(self) -> None:
    sData: "SNtlEventTSFreeBattle" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSFreeBattle
    msg.pData = void( sData )
    _SendMsg( msg )

def TSItemIdentity(self) -> None:
    sData: "SNtlEventTSItemIdentity" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSItemIdentity
    msg.pData = void( sData )
    _SendMsg( msg )

def TSUseMail(self) -> None:
    sData: "SNtlEventTSUseMail" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSUseMail
    msg.pData = void( sData )
    _SendMsg( msg )

def TSParty(self) -> None:
    sData: "SNtlEventTSParty" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSParty
    msg.pData = void( sData )
    _SendMsg( msg )

def TSClickSideIcon(self, bySideIconType) -> None:
    sData: "SNtlEventTSClickSideIcon" = None
    sData.bySideIconType = bySideIconType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSClickSideIcon
    msg.pData = void(sData)
    _SendMsg(msg)

def TSLevelCheck(self) -> None:
    sData: "SNtlEventTSLevelCheck" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSLevelCheck
    msg.pData = void(sData)
    _SendMsg(msg)

def TSQuest(self) -> None:
    sData: "SNtlEventTSQuest" = None

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSQuest
    msg.pData = void(sData)
    _SendMsg(msg)

def TSDialogOpen(self, byDialogOpenType) -> None:
    sData: "SNtlEventTSDialogOpen" = None
    sData.byDialogOpenType = byDialogOpenType

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTSDialogOpen
    msg.pData = void(sData)
    _SendMsg(msg)

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# trigger direct event
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def QuestTriggerDirectForward(self, pDirect) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestDirectForward
    msg.pData = void(pDirect)
    _SendMsg(msg)

def QuestTriggerDirectEcho(self, pDirect) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestDirectEcho
    msg.pData = void(pDirect)
    _SendMsg(msg)

def QuestMark(self, hSerialId, byMarkType, pQuestInfo) -> None:
    sQuestMark: "SNtlEventQuestMark" = None
    sQuestMark.hSerialId = hSerialId
    sQuestMark.byMarkType = byMarkType
    sQuestMark.pQuestInfo = pQuestInfo

    msg: "RWS.CMsg" = None
    msg.Id = g_EventQuestMark
    msg.pData = void(sQuestMark)
    _SendMsg(msg)


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# trigger object
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def TObjectUpdateState(self, hSerialId, tblIdx, byMainState, bySubState, uiStateTime) -> None:
    TObjUpdateState: "SNtlEventTObjectUpdateState" = None

    TObjUpdateState.hSerialId = hSerialId
    TObjUpdateState.tblIdx = tblIdx
    TObjUpdateState.byMainState = byMainState
    TObjUpdateState.bySubState = bySubState
    TObjUpdateState.uiStateTime = uiStateTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTObjectUpdateState
    msg.pData = void(TObjUpdateState)
    _SendMsg(msg)


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#
# 트占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트 占쏙옙카占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#---------------------------------------------------------
# Char Ready
def CharReady(self, arg1) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventCharReady
    msg.pData = None
    _SendMsg(msg)

def ChangeWorldConceptState(self, eWorldConcept, uiState) -> None:
    worldConceptState: "SNtlEventWorldConceptState" = None
    worldConceptState.eWorldConcept = eWorldConcept
    worldConceptState.uiState = uiState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventChangeWorldConceptState
    msg.pData = void(worldConceptState)
    _SendMsg(msg)

# SideIcon : HintIcon
def RegSideHintIcon(self, uiEventType, uiTableIndex) -> None:
    sSideHint: "SNtlEventRegSideHintIcon" = None
    sSideHint.uiEventType = uiEventType
    sSideHint.uiTableIndex = uiTableIndex

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRegSideHintIcon
    msg.pData = void(sSideHint)
    _SendMsg(msg)

# PrivateShop
def PrivateShopState(self, uiEventType, uiPrivateShopState, pPrivateShopData, IsAvatarPrivateShop) -> None:
    sPrivateShopState: "SNtlEventPrivateShopState" = None
    sPrivateShopState.uiEventType = uiEventType
    sPrivateShopState.uiPrivateShopState = uiPrivateShopState
    sPrivateShopState.pPrivateShopData = pPrivateShopData
    sPrivateShopState.IsAvatarPrivateShop = IsAvatarPrivateShop

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopState
    msg.pData = void(sPrivateShopState)
    _SendMsg(msg)

def PrivateShopStateVisitor(self, uiEventType, pPrivateShopData) -> None:
    sPrivateShopStateVisitor: "SNtlEventPrivateShopStateVisitor" = None
    sPrivateShopStateVisitor.uiEventType = uiEventType
    sPrivateShopStateVisitor.pPrivateShopData = pPrivateShopData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopStateVisitor
    msg.pData = void(sPrivateShopStateVisitor)
    _SendMsg(msg)

def PrivateShopItem(self, uiEventType, pPrivateShopItemData) -> None:
    sPrivateShopItem: "SNtlEventPrivateShopItem" = None
    sPrivateShopItem.uiEventType = uiEventType
    sPrivateShopItem.sPrivateShopItemData = *pPrivateShopItemData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopItem
    msg.pData = void(sPrivateShopItem)
    _SendMsg(msg)

def PrivateShopItemSelect(self, uiPrivateShopPos, uiItemState) -> None:
    sPrivateShopItemSelect: "SNtlEventPrivateShopItemSelect" = None
    sPrivateShopItemSelect.uiPrivateShopPos = uiPrivateShopPos
    sPrivateShopItemSelect.uiItemState = uiItemState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopItemSelect
    msg.pData = void(sPrivateShopItemSelect)
    _SendMsg(msg)

def PrivateShopItemDataInfo(self, hOwnerSerial, pPrivateShopItemData) -> None:
    sPrivateShopItemDataInfo: "SNtlEventPrivateShopItemDataInfo" = None
    sPrivateShopItemDataInfo.hOwnerSerial = hOwnerSerial
    sPrivateShopItemDataInfo.sPrivateShopItemData = *pPrivateShopItemData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopItemDataInfo
    msg.pData = void(sPrivateShopItemDataInfo)
    _SendMsg(msg)

def PrivateShopItemState(self, auiStateData, IStateCount) -> None:
    sPrivateShopItemState: "SNtlEventPrivateShopItemState" = None
    sPrivateShopItemState.iStateCount = IStateCount

    memcpy(sPrivateShopItemState.auiItemState, auiStateData, len(RwUInt8) * NTL_MAX_PRIVATESHOP_INVENTORY)

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopItemState
    msg.pData = void(sPrivateShopItemState)
    _SendMsg(msg)

def PrivateShopItemBuying(self, hOwnerSerial, bIsBuyAvatar, asPrivateShopItemData, uiBuyCount) -> None:
    sPrivateShopItemBuying: "SNtlEventPrivateShopItemBuying" = None
    sPrivateShopItemBuying.hOwnerSerial = hOwnerSerial
    sPrivateShopItemBuying.uiBuyCount = uiBuyCount
    sPrivateShopItemBuying.bIsBuyAvatar = bIsBuyAvatar

    memcpy(sPrivateShopItemBuying.asPrivateShopItemData, asPrivateShopItemData, len(sPRIVATESHOP_ITEM_DATA) * NTL_MAX_BUY_SHOPPING_CART)

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopItemBuying
    msg.pData = void(sPrivateShopItemBuying)
    _SendMsg(msg)

def PrivateShopNameTag(self, hOwnerSerial, bIsOwnerEmpty, uiPrivateShopState, pwcPrivateShopName) -> None:
    sPrivateShopNameTag: "SNtlEventPrivateShopNameTag" = None
    sPrivateShopNameTag.hOwnerSerial = hOwnerSerial
    sPrivateShopNameTag.bIsOwnerEmpty = bIsOwnerEmpty
    sPrivateShopNameTag.uiPrivateShopState = uiPrivateShopState
    sPrivateShopNameTag.pwcPrivateShopName = pwcPrivateShopName

    msg: "RWS.CMsg" = None
    msg.Id = g_EventPrivateShopNameTag
    msg.pData = void(sPrivateShopNameTag)
    _SendMsg(msg)

def SLTMQEnterRes(self) -> None:
    SEND_MSG(g_EventTMQEnterRes, None)

def SLTMQEvent(self, uiEventType, uiTargetHandle=0xffffffff */, uiValue=0xffffffff */, pExData=None */) -> None:
    sTMQEvent: "SNtlEventTMQ" = None
    sTMQEvent.uiEventType = uiEventType
    sTMQEvent.hTargetHandle = uiTargetHandle
    sTMQEvent.uiValue = uiValue
    sTMQEvent.pExData = pExData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTMQ
    msg.pData = void(sTMQEvent)
    _SendMsg(msg)

def SLTMQNotify(self, uiEventType, uiValue=0xffffffff */) -> None:
    sTMQEvent: "SNtlEventTMQNotify" = None
    sTMQEvent.uiEventType = uiEventType
    sTMQEvent.uiValue = uiValue

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTMQNotify
    msg.pData = void(sTMQEvent)
    _SendMsg(msg)

def NightEffect(self, bOn) -> None:
    Data: "SNtlEventNightEffect" = None
    Data.bOn = bOn

    SEND_MSG(g_EventNightEffect, Data)

def DBCNarration(self, pszTextureName, pwszText, eNarrationState) -> None:
    data: "SNtlEventDBCNarration" = None
    data.pszTextureName = pszTextureName
    data.pwszText = pwszText
    data.eNarrationState = eNarrationState

    SEND_MSG(g_EventDBCNarration, data)

def DBCNarrationEnd(self) -> None:
    SEND_MSG(g_EventDBCNarrationEnd, None)

def DBCCheck_Res(self, wResultCode, uiAltarID) -> None:
    data: "SNtlEventDBC_Res" = None
    data.uiAltarID = uiAltarID
    data.wResultCode = wResultCode

    SEND_MSG(g_EventDBCCheck_Res, data)

def DBCReward_Res(self, wResultCode, uiAltarID) -> None:
    data: "SNtlEventDBC_Res" = None
    data.uiAltarID = uiAltarID
    data.wResultCode = wResultCode

    SEND_MSG(g_EventDBCReward_Res, data)

def DBCCollect_Nfy(self, wResultCode, uiAltarID) -> None:
    data: "SNtlEventDBC_Res" = None
    data.uiAltarID = uiAltarID
    data.wResultCode = wResultCode

    SEND_MSG(g_EventDBCCollect_Nfy, data)

def DBCSchedule_Info(self, bIsAlive, byEventType, nStartTime, nEndTime, dwMainTerm, dwSubTerm, byTermType) -> None:
    data: "SNtlEventDBCSchedule_Info" = None
    data.bIsAlive = bIsAlive
    data.byEventType = byEventType
    data.nStartTime = nStartTime
    data.nEndTime = nEndTime
    data.dwMainTerm = dwMainTerm
    data.dwSubTerm = dwSubTerm
    data.byTermType = byTermType

    SEND_MSG(g_EventDBCShedule_Info, data)

def DBCScatter(self) -> None:
    SEND_MSG(g_EventDBCScatter, None)

#void CNtlSLEventGenerator::RBBoardUpdate(RwUInt32 tblidx, RwUInt16 wTotalPage, RwUInt16 wCurPage, RwUInt8 byRoomCount, RwUInt8 byRoomType, void* pRoomList)
#{
#	SNtlEventRBBoardUpdate sRBBoardUpdate;
#	sRBBoardUpdate.tblidx = tblidx;
#	sRBBoardUpdate.wTotalPage = wTotalPage;
#	sRBBoardUpdate.wCurPage = wCurPage;
#	sRBBoardUpdate.byRoomCount = byRoomCount;
#	sRBBoardUpdate.byRoomType = byRoomType;
#	sRBBoardUpdate.pRoomList = pRoomList;
#
#	RWS::CMsg msg;
#	msg.Id = g_EventRBBoardUpdate;
#	msg.pData = reinterpret_cast<void*>(&sRBBoardUpdate);
#	_SendMsg(msg);
#}
#
#void CNtlSLEventGenerator::RBRoomInfo(RwUInt8 byRoomMode, void* pRoomInfo)
#{
#	SNtlEventRBRoomInfo sRBRoomInfo;
#	sRBRoomInfo.byRoomMode = byRoomMode;
#	sRBRoomInfo.pRoomInfo = pRoomInfo;
#
#	RWS::CMsg msg;
#	msg.Id = g_EventRBRoomInfo;
#	msg.pData = reinterpret_cast<void*>(&sRBRoomInfo);
#	_SendMsg(msg);
#}
#
#void CNtlSLEventGenerator::RBRoomEvent(RwInt32 type, RwUInt32 tblidx, RwUInt32 roomidx)
#{
#	SNtlEventRBRoom sRBRoom;
#	sRBRoom.type = type;
#	sRBRoom.tblidx = tblidx;
#	sRBRoom.roomidx = roomidx;
#
#	RWS::CMsg msg;
#	msg.Id = g_EventRBRoom;
#	msg.pData = reinterpret_cast<void*>(&sRBRoom);
#	_SendMsg(msg);
#}
#
#void CNtlSLEventGenerator::RBMatchEvent(RwInt32 type, void* pReadyData /* = NULL */, RwUInt8 byDataCount /* = 0 */)
#{
#	SNtlEventRBMatch sRBMatch;
#	sRBMatch.type = type;
#	sRBMatch.pReadyData = pReadyData;
#	sRBMatch.byDataCount = byDataCount;
#
#	RWS::CMsg msg;
#	msg.Id = g_EventRBMatch;
#	msg.pData = reinterpret_cast<void*>(&sRBMatch);
#	_SendMsg(msg);
#}

def RBBoardInfo(self, byBattleMode, uiRemainTime, byArenaCount, pArenaInfo) -> None:
    sData: "SNtlEventRBBoardInfo" = None
    sData.byBattleMode = byBattleMode
    sData.uiRemainTime = uiRemainTime
    sData.byArenaCount = byArenaCount
    sData.pArenaInfo = pArenaInfo

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBBoardInfo
    msg.pData = void( sData )
    _SendMsg( msg )

def RBJoin(self, bRes, hBoardObject, tblidx, uiRemainTime, byArenaCount, pArenaInfo) -> None:
    sData: "SNtlEventRBJoin" = None
    sData.eType = SNtlEventRBJoin.STATE_JOIN
    sData.bRes = bRes
    sData.hBoardObject = hBoardObject
    sData.tblidx = tblidx
    sData.uiRemainTime = uiRemainTime
    sData.byArenaCount = byArenaCount
    sData.pArenaInfo = pArenaInfo

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBJoin
    msg.pData = void( sData )
    _SendMsg( msg )

def RBJoinFail(self) -> None:
    sData: "SNtlEventRBJoin" = None
    sData.eType = SNtlEventRBJoin.STATE_JOINFAIL

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBJoin
    msg.pData = void( sData )
    _SendMsg( msg )

def RBLeave(self) -> None:
    sData: "SNtlEventRBJoin" = None
    sData.eType = SNtlEventRBJoin.STATE_LEAVE

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBJoin
    msg.pData = void( sData )
    _SendMsg( msg )

def RBCancled(self) -> None:
    sData: "SNtlEventRBJoin" = None
    sData.eType = SNtlEventRBJoin.STATE_CANCELED

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBJoin
    msg.pData = void( sData )
    _SendMsg( msg )

def RBStart(self, wResultCode) -> None:
    sData: "SNtlEventRBJoin" = None
    sData.eType = SNtlEventRBJoin.STATE_START
    sData.wResultCode = wResultCode

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBJoin
    msg.pData = void( sData )
    _SendMsg( msg )

def RBBattleStateUpdate(self, byBattleState, byStage) -> None:
    sRBBattleStateUpdate: "SNtlEventRBBattleStateUpdate" = None
    sRBBattleStateUpdate.byBattleState = byBattleState
    sRBBattleStateUpdate.byStage = byStage

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBBattleStateUpdate
    msg.pData = void(sRBBattleStateUpdate)
    _SendMsg(msg)

def RBBattleTeamInfo(self, wStraightWinCount, wPerfectWinCount, byCount, pMemberList, wcOwnerPartyName, wcChallengerPartyName, uiOwnerPartyNameSize, uiChallengerPartyNameSize) -> None:
    sRBTeamInfo: "SNtlEventRBBattleTeamInfo" = None
    memset( sRBTeamInfo, 0, len( SNtlEventRBBattleTeamInfo ) )
    sRBTeamInfo.byCount = byCount
    sRBTeamInfo.pMemberList = pMemberList
    sRBTeamInfo.wStraightWinCount = wStraightWinCount
    sRBTeamInfo.wPerfectWinCount = wPerfectWinCount
    if wcOwnerPartyName:
        memcpy_s( sRBTeamInfo.wcOwnerPartyName, len(sRBTeamInfo.wcOwnerPartyName), wcOwnerPartyName, uiOwnerPartyNameSize )

    if wcChallengerPartyName:
        memcpy_s( sRBTeamInfo.wcChallengerPartyName, len(sRBTeamInfo.wcChallengerPartyName), wcChallengerPartyName, uiChallengerPartyNameSize )

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBBattleTeamInfo
    msg.pData = void( sRBTeamInfo )
    _SendMsg(msg)

def RBBattlePlayerState(self, hSerial, byState) -> None:
    sRBPlayerState: "SNtlEventRBBattlePlayerState" = None
    sRBPlayerState.hSerial = hSerial
    sRBPlayerState.byState = byState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBBattlePlayerState
    msg.pData = void(sRBPlayerState)
    _SendMsg(msg)

def RBBattleKillScoreUpdate(self, byOwnerKillScore, byChallengerKillScore) -> None:
    sRBKillScoreUpdate: "SNtlEventRBBattleKillScoreUpdate" = None
    sRBKillScoreUpdate.byOwnerKillScore = byOwnerKillScore
    sRBKillScoreUpdate.byChallengerKillScore = byChallengerKillScore

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBBattleKillScoreUpdate
    msg.pData = void(sRBKillScoreUpdate)
    _SendMsg(msg)

def RBBattleStageFinish(self, byBattleResult, pStageScoreData) -> None:
    sRBStageFinish: "SNtlEventRBBattleStageFinish" = None
    sRBStageFinish.byBattleResult = byBattleResult
    sRBStageFinish.pStageScoreData = pStageScoreData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBBattleStageFinish
    msg.pData = void(sRBStageFinish)
    _SendMsg(msg)

def RBBattleMatchFinish(self, pMatchResult) -> None:
    sRBMatchFinish: "SNtlEventRBBattleMatchFinish" = None
    sRBMatchFinish.pMatchResult = pMatchResult

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBBattleMatchFinish
    msg.pData = void(sRBMatchFinish)
    _SendMsg(msg)

def RBBattleEnd(self, byWinner) -> None:
    sRBBattleEnd: "SNtlEventRBBattleEnd" = None
    sRBBattleEnd.byWinner = byWinner

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBBattleEnd
    msg.pData = void(sRBBattleEnd)
    _SendMsg(msg)

def RBTotalScoreUpdate(self, byBattleMode, pTotalScoreData) -> None:
    sRBTotalScoreUpdate: "SNtlEventRBTotalScoreUpdate" = None
    sRBTotalScoreUpdate.byBattleMode = byBattleMode
    sRBTotalScoreUpdate.pTotalScoreData = pTotalScoreData

    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBTotalScoreUpdate
    msg.pData = void(sRBTotalScoreUpdate)
    _SendMsg(msg)

def RBForcedEnd(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventRBForcedEnd
    msg.pData = None
    _SendMsg(msg)

# MailSystem
def MailStart(self, hSerialID, bIsAway, bSucceeded) -> None:
    sEvent: "SNtlEventMailStart" = None
    sEvent.hSerial = hSerialID
    sEvent.bIsAway = bIsAway

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailStart
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailLoadInfo(self, pMailProfile) -> None:
    sEvent: "SNtlEventMailLoadInfo" = None
    memcpy(sEvent.sMailProfile, pMailProfile, len(sMAIL_PROFILE))

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailLoadInfo
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailLoadData(self, pMailProfile) -> None:
    sEvent: "SNtlEventMailLoadData" = None
    memcpy(sEvent.sMailProfile, pMailProfile, len(sMAIL_PROFILE))

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailLoadData
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailSend(self, hSerialID, pwcTargetName) -> None:
    sEvent: "SNtlEventMailSend" = None
    sEvent.hSerialID = hSerialID
    sEvent.pwcTargetName= pwcTargetName

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailSend
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailRead(self, hSerialID, mailID, endTime) -> None:
    sEvent: "SNtlEventMailRead" = None
    sEvent.hSerialID = hSerialID
    sEvent.mailID = mailID
    sEvent.endTime = endTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailRead
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailDel(self, hSerialID, mailID) -> None:
    sEvent: "SNtlEventMailDel" = None
    sEvent.hSerialID = hSerialID
    sEvent.mailID = mailID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailDel
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailReturn(self, hSerialID, mailID) -> None:
    sEvent: "SNtlEventMailReturn" = None
    sEvent.hSerialID = hSerialID
    sEvent.mailID = mailID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailReturn
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailReload(self, hSerialID, pmailID, uiMailCount, uiUnreadMailCountNormal, uiUnreadMailCountManager) -> None:
    sEvent: "SNtlEventMailReload" = None
    sEvent.hSerialID = hSerialID
    sEvent.pmailID = pmailID
    sEvent.uiMailCount = uiMailCount
    sEvent.uiUnreadMailCountNormal = uiUnreadMailCountNormal
    sEvent.uiUnreadMailCountManager = uiUnreadMailCountManager

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailReload
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailReloadNfy(self, pmailID, uiMailCount, uiUnreadMailCountNormal, uiUnreadMailCountManager) -> None:
    sEvent: "SNtlEventMailReloadNfy" = None
    sEvent.pmailID = pmailID
    sEvent.uiMailCount = uiMailCount
    sEvent.uiUnreadMailCountNormal = uiUnreadMailCountNormal
    sEvent.uiUnreadMailCountManager = uiUnreadMailCountManager

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailReloadNfy
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailLoad(self, hSerialID) -> None:
    sEvent: "SNtlEventMailLoad" = None
    sEvent.hSerialID = hSerialID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailLoad
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailItemReceive(self, hSerialID, mailID) -> None:
    sEvent: "SNtlEventMailItemReceive" = None
    sEvent.hSerialID = hSerialID
    sEvent.mailID = mailID

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailItemReceive
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailLock(self, hSerialID, mailID, bIsLock, endTime) -> None:
    sEvent: "SNtlEventMailLock" = None
    sEvent.hSerialID = hSerialID
    sEvent.mailID = mailID
    sEvent.bIsLock = bIsLock
    sEvent.endTime = endTime

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailLock
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailCloseNfy(self) -> None:
    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailCloseNfy
    msg.pData = None
    _SendMsg(msg)

def MailSystemNfy(self, uiNotifyType, uiNotifyValue) -> None:
    sEvent: "SNtlEventMailSystemNfy" = None
    sEvent.uiNotifyType = uiNotifyType
    sEvent.uiNotifyValue = uiNotifyValue

    msg: "RWS.CMsg" = None
    msg.Id = g_EventMailSystemNfy
    msg.pData = void(sEvent)
    _SendMsg(msg)

def MailMultiDel(self, hObject, byCount, pMailID) -> None:
    sResult: "SNtlEventMailMultiDelRes" = None
    sResult.hObject = hObject
    sResult.byCount = byCount
    memcpy( sResult.aMailID, pMailID, len( MAILID ) * byCount )

    SEND_MSG( g_EventMailMultiDelRes, sResult )

def AuctionHouseListRes(self, uiPage, uiMaxPage, byListNum, byPage) -> None:
    sResult: "SNtlEventAuctionHouseListRes" = None
    sResult.uiPage = uiPage
    sResult.uiMaxPage = uiMaxPage
    sResult.byListNum = byListNum
    sResult.byPage = byPage

    SEND_MSG(g_EventAuctionHouseListRes, sResult)

def AuctionHouseListData(self, pItemData) -> None:
    sResult: "SNtlEventAuctionHouseListData" = None
    sResult.pItemData = pItemData

    SEND_MSG(g_EventAuctionHouseListData, sResult)

def AuctionHouseSellRes(self, byPlace, byPosition, byCount) -> None:
    sResult: "SNtlEventAuctionHouseSellRes" = None
    sResult.byPlace = byPlace
    sResult.byPosition = byPosition
    sResult.byCount = byCount

    SEND_MSG(g_EventAuctionHouseSellRes, sResult)

def AuctionHouseSellCancelRes(self, nItem) -> None:
    sResult: "SNtlEventAuctionHouseSellCancelRes" = None
    sResult.nItem = nItem

    SEND_MSG(g_EventAuctionHouseSellCancelRes, sResult)

def AuctionHouseBuyRes(self, nItem) -> None:
    sResult: "SNtlEventAuctionHouseBuyRes" = None
    sResult.nItem = nItem

    SEND_MSG(g_EventAuctionHouseBuyRes, sResult)

def CharAway(self, bIsAway) -> None:
    sEvent: "SNtlEventCharAway" = None
    sEvent.bIsAway = bIsAway

    msg: "RWS.CMsg" = None
    msg.Id = g_EventCharAway
    msg.pData = void(sEvent)
    _SendMsg(msg)

def TMQCleintState(self, eWorldConcept, uiState) -> None:
    data: "SNtlEventTMQServerState" = None
    data.eWorldConcept = eWorldConcept
    data.uiState = uiState

    msg: "RWS.CMsg" = None
    msg.Id = g_EventTMQCleintState
    msg.pData = void(data)
    _SendMsg(msg)

def ShowToolTip(self, bShow, nX, nY, wstrText) -> None:
    data: "SNtlEventToolTip" = None
    data.bShow = bShow
    data.nX = nX
    data.nY = nY
    data.wstrText = wstrText

    msg: "RWS.CMsg" = None
    msg.Id = g_EventToolTip
    msg.pData = void(data)
    _SendMsg(msg)

#--------------------------------------------
# ActionMap
def ActionMapLoadInfo(self, byCount, pasData) -> None:
    data: "SNtlEventActionMapLoadInfo" = None
    data.byCount = byCount
    memcpy( data.asData, pasData, len(sSHORTCUT_DATA) * byCount )
    SEND_MSG(g_EventActionMapLoadInfo, data)

def ActionMapUpdateRes(self, bSuccess) -> None:
    data: "SNtlEventActionMapUpdateRes" = None
    data.bSuccess = bSuccess
    SEND_MSG(g_EventActionMapUpdateRes, data)

def ActionMapClientNotify(self, byType, wParam1=0xFFFF*/, wParam2=0xFFFF */) -> None:
    data: "SNtlEventActionMapClientNotify" = None
    data.byType = byType
    data.wParam1 = wParam1
    data.wParam2 = wParam2
    SEND_MSG(g_EventActionMapClientNotify, data)

def PortalInfoRes(self, byCount, paPortalID) -> None:
    data: "SNtlEventPortalInfoRes" = None
    data.byCount = byCount
    data.paPortalID = paPortalID
    SEND_MSG(g_EventPortalInfoRes, data)

def PortalAddReq(self, hNPCSerialID) -> None:
    data: "SNtlEventPortalAddReq" = None
    data.hNPCSerailID = hNPCSerialID
    SEND_MSG(g_EventPortalAddReq, data)

def PortalAddRes(self, portalID) -> None:
    data: "SNtlEventPortalAddRes" = None
    data.portalID = portalID
    SEND_MSG(g_EventPortalAddRes, data)

def PortalRes(self, byPoint) -> None:
    data: "SNtlEventPortalRes" = None
    data.byPoint = byPoint
    SEND_MSG(g_EventPortalRes, data)

def OperateObjectTimeBar(self, bShow, uiPlayTime) -> None:
    data: "SNtlEventOperateObjectTimeBar" = None
    data.bShow = bShow
    data.uiPlayTime = uiPlayTime
    SEND_MSG(g_EventOperateObjectTimeBar, data)

def UIConfigReload(self) -> None:
    SEND_MSG(g_EventUIConfigReload, None)

def SLUDEnterRes(self) -> None:
    SEND_MSG(g_EventUDEnterRes, None)

def SLDirection_Nfy(self, bCreate, vLoc) -> None:
    data: "SNtlEventDirectionNfy" = None
    data.bCreate = bCreate
    data.vLoc = vLoc
    SEND_MSG(g_EventDirectionNfy, data)

def BroadMsgNfy_TSBeg(self, eUIDirType, eUIShowHideType, eUIBalloonShapeType, eUISpeechDirType, eOwnerCondition, eOwnerType, uiOwnerTblIdx, uiQTblIdx, fDisplayTime) -> None:
    sBroadMsgData: "sBROAD_MSG_DATA" = None

    sBroadMsgData.eUIDirType = eUIDirType
    sBroadMsgData.eUIShowHideType = eUIShowHideType
    sBroadMsgData.eUIBalloonShapeType = eUIBalloonShapeType
    sBroadMsgData.eUISpeechDirType = eUISpeechDirType
    sBroadMsgData.eOwnerCondition = eOwnerCondition
    sBroadMsgData.eOwnerType = eOwnerType
    sBroadMsgData.uiOwnerTblIdx = uiOwnerTblIdx
    sBroadMsgData.fDisplayTime = fDisplayTime

    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
    pQuestText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( uiQTblIdx ) )
    if pQuestText:
        sBroadMsgData.wstrSpeech = pQuestText.wstrText

    data: "SNtlEventBroadMsgBegNfy" = None
    data.byMsgType = eBROAD_MSG_TYPE_TS
    data.defMsgDataList.push_back( sBroadMsgData )

    SEND_MSG( g_EventBroadMsgBegNfy, data )

def BroadMsgNfy_TSEnd(self) -> None:
    data: "SNtlEventBroadMsgEndNfy" = None
    data.byMsgType = eBROAD_MSG_TYPE_TS

    SEND_MSG( g_EventBroadMsgEndNfy, data )

def BroadMsgNfy_Emergency(self, wstrSpeech) -> None:
    sBroadMsgData: "sBROAD_MSG_DATA" = None

    # ���� ���̺��� ���� ���� ���� �ʿ� ( ����� �ϵ��ڵ� )
    #////////////////////////////////////////////////////////////////////////
    sBroadMsgData.eUIDirType = eBROAD_MSG_UI_DIR_TYPE_WARNING
    sBroadMsgData.eUIShowHideType = eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_FADE_SLIDE
    sBroadMsgData.eUIBalloonShapeType = eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_STAR
    sBroadMsgData.eUISpeechDirType = eBROAD_MSG_UI_SPEECH_DIR_TYPE_NORMAL
    sBroadMsgData.eOwnerCondition = eBROAD_MSG_OWNER_CONDITION_1
    sBroadMsgData.eOwnerType = eBROAD_MSG_OWNER_TYPE_NPC
    sBroadMsgData.uiOwnerTblIdx = 0
    sBroadMsgData.fDisplayTime = 5
    #////////////////////////////////////////////////////////////////////////

    sBroadMsgData.wstrSpeech = wstrSpeech

    data: "SNtlEventBroadMsgBegNfy" = None
    data.byMsgType = eBROAD_MSG_TYPE_EMERGENCY
    data.defMsgDataList.push_back( sBroadMsgData )

    SEND_MSG( g_EventBroadMsgBegNfy, data )

def BroadMsgNfy_MiniNarration(self, uiMiniNarrationTblIdx) -> None:
    pQuestNarrationTbl = API_GetTableContainer().GetQuestNarrationTable()
    pData = pQuestNarrationTbl.FindData( uiMiniNarrationTblIdx )
    if None == pData or pData.bType == False:
        return

    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
    pQuestText = None

    sBroadMsgData: "sBROAD_MSG_DATA" = None


    data: "SNtlEventBroadMsgBegNfy" = None
    data.byMsgType = eBROAD_MSG_TYPE_MINI_NARRATION

    sQNData: "sQUEST_NARRATION_DATASET" = None
    for i in range(0, pData.byNumber):
        memcpy( sQNData, pData.asData[i], len( sQUEST_NARRATION_DATASET ) )

        sBroadMsgData.eUIDirType = (sQNData.byUIDirection == 255 ? eBROAD_MSG_UI_DIR_TYPE_NORMAL : sQNData.byUIDirection)
        sBroadMsgData.eUIShowHideType = (sQNData.byUIShowHideDirection == 255 ? eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_NORMAL : sQNData.byUIShowHideDirection)
        sBroadMsgData.eUIBalloonShapeType = (sQNData.byUiType == 255 ? eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_NORMAL : sQNData.byUiType)
        sBroadMsgData.eUISpeechDirType = (sQNData.byDirection == 255 ? eBROAD_MSG_UI_SPEECH_DIR_TYPE_NORMAL : sQNData.byDirection)
        sBroadMsgData.eOwnerCondition = (sQNData.byCondition == 255 ? eBROAD_MSG_OWNER_CONDITION_1 : sQNData.byCondition)
        sBroadMsgData.eOwnerType = (sQNData.byOwnerType == 255 ? eBROAD_MSG_OWNER_TYPE_NPC : sQNData.byOwnerType)
        sBroadMsgData.uiOwnerTblIdx = sQNData.dwOwner
        sBroadMsgData.fDisplayTime = (pData.byTime == 255 ? FLT_MAX : pData.byTime)

        pQuestText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( sQNData.dwDialog ) )

        if pQuestText:
            sBroadMsgData.wstrSpeech = pQuestText.wstrText
        else:
            sBroadMsgData.wstrSpeech.clear()

        data.defMsgDataList.push_back( sBroadMsgData )

    SEND_MSG( g_EventBroadMsgBegNfy, data )

def RpBonusSetupRes(self, skillid, bySlotIndex, byRpbonusType, bRpBonusAutoMode) -> None:
    data: "SNtlEventRpBonusSetupRes" = None
    data.skillId = skillid
    data.bySlotIndex = bySlotIndex
    data.byRpBonusType = byRpbonusType
    data.bRpBonusAutoMode = bRpBonusAutoMode

    SEND_MSG( g_EventRpBonusSetupRes, data)

def FriendAddRes(self, wResultCode, wchName, uiTargetID) -> None:
    data: "SNtlEventFriendAddRes" = None
    data.wResultCode = wResultCode
    data.uiTargetID = uiTargetID
    NTL_SAFE_WCSCPY(data.wchName, wchName)

    SEND_MSG(g_EventFriendAdd_Res, data)

def FriendDelRes(self, wResultCode, uiTargetID) -> None:
    data: "SNtlEventFriendDelRes" = None
    data.wResultCode = wResultCode
    data.uiTargetID = uiTargetID

    SEND_MSG(g_EventFriendDel_Res, data)

def FriendMoveRes(self, wReslutCode, uiTargetID) -> None:
    data: "SNtlEventFriendMoveRes" = None
    data.wResultCode = wReslutCode
    data.uiTargetID = uiTargetID

    # Character name (required for blacklist)
    NTL_SAFE_WCSCPY(data.wchName, GetNtlSLGlobal().GetSobAvatar().GetFriendList().GetMemberbyKey(uiTargetID).wszMemberName)

    SEND_MSG(g_EventFriendMove_Res, data)

def FriendListInfo(self, byCount, paInfo) -> None:
    data: "SNtlEventFriendListInfo" = None
    ZeroMemory(data, len(SNtlEventFriendListInfo))
    data.byCount = byCount
    memcpy(data.asInfo, paInfo, len(sFRIEND_FULL_INFO) * byCount)

    SEND_MSG(g_EventFriendList_Info, data)

def BlackListAddRes(self, wResultCode, wchName, uiTargetID) -> None:
    data: "SNtlEventBlackListAddRes" = None
    data.wResultCode = wResultCode
    data.uiTargetID = uiTargetID
    NTL_SAFE_WCSCPY(data.wchName, wchName)

    SEND_MSG(g_EventBlackListAdd_Res, data)

def BlackListDelRes(self, wResultCode, uiTargetID) -> None:
    data: "SNtlEventBlackListDelRes" = None
    data.wResultCode = wResultCode
    data.uiTargetID = uiTargetID

    SEND_MSG(g_EventBlackListDel_Res, data)

def FriendInfo(self, pInfo, bIsFirst) -> None:
    data: "SNtlEventFriendInfo" = None
    memcpy(data.sInfo, pInfo, len(sFRIEND_INFO))
    data.bIsFirst = bIsFirst

    SEND_MSG(g_EventFriendInfo, data)

def FriendInfoChange(self, uiTargetID, byChangeType, dwChangeValue) -> None:
    data: "SNtlEventFriendInfoChange" = None
    data.targetID = uiTargetID
    data.byChangeType = byChangeType
    data.dwChangeValue = dwChangeValue

    SEND_MSG(g_EventFriendInfoChange, data)

def FriendInfoNotify(self, nNotifyType, uiTargetID) -> None:
    data: "SNtlEventFriendInfoNotify" = None
    data.nNotifyMsg = nNotifyType
    data.targetID = uiTargetID

    SEND_MSG(g_EventFriendInfoNotify, data)



def KnockDownNfy(self) -> None:
    SEND_MSG(g_EventKnockDownNfy, None)

def KnockDownWakeUpNfy(self) -> None:
    SEND_MSG(g_EventKnockDownWakeUpNfy, None )

def BlockingNfy(self, bStartOrEnd, dwCoolingTime) -> None:
    data: "SNtlEventBlockingNfy" = None
    data.bStartOrEnd = bStartOrEnd
    data.dwCoolingTime = dwCoolingTime

    SEND_MSG(g_EventBlockingNfy, data)

def ChargingNfy(self, bStartOrEnd) -> None:
    data: "SNtlEventChargingNfy" = None
    data.bStartOrEnd = bStartOrEnd

    SEND_MSG(g_EventChargingNfy, data)

def CommuTargetSelect(self, targetID, hSerialId, wchName, type) -> None:
    data: "SNtlEventCommuTargetSelect" = None
    data.uiCharID = targetID
    data.uiSerialID = hSerialId
    wcscpy_s(data.wchName, NTL_MAX_SIZE_CHAR_NAME + 1, wchName)
    data.eTargetType = type

    SEND_MSG(g_EventCommuTargetSelect, data)

def CommuTargetRelease(self, hSerialId) -> None:
    data: "SNtlEventCommuTargetRelease" = None
    data.uiSerialID = hSerialId

    SEND_MSG(g_EventCommuTargetRelease, data)

def PopoNotify(self, pwcTitle, pwcBuffer, bImmediate=False*/, fLifeTime=0.0 */) -> None:
    data: "SNtlEventPopoNotify" = None
    data.pwcTitle = pwcTitle
    data.pwcBuffer = pwcBuffer
    data.bImmediate = bImmediate
    data.fLifeTime = fLifeTime

    SEND_MSG(g_EventPopoNotify, data)

def SobTransform(self, hSerialId, aspectState) -> None:
    data: "SNtlEventTransform" = None
    data.hSerialId = hSerialId
    data.sApsectState = aspectState

    SEND_MSG(g_EventTransform, data)

def SobMobTransform(self, hSerialId, tblTransformMobId) -> None:
    data: "SNtlEventMobTransform" = None
    data.hSerialId = hSerialId
    data.tblTransformMobID = tblTransformMobId

    SEND_MSG(g_EventMobTransform, data)

def BotCaution_Nfy(self, hSerialId) -> None:
    data: "SNtlEventBotCaution_Nfy" = None
    data.hSerialId = hSerialId

    SEND_MSG(g_EventBotCaution_Nfy, data)

def ScouterEvent(self, iType, uiSerailID=0 */, iUserData2=0 */, iUserData3=0 */, iUserData4=0 */, iUserData5=0 */, iUserData6=0 */, iUserData7=0 */, iUserData8=0 */) -> None:
    packet: "SDboEventScouter" = None

    packet.iType = iType
    packet.uiUserData = uiSerailID
    packet.iUserData2 = iUserData2
    packet.iUserData3 = iUserData3
    packet.iUserData4 = iUserData4
    packet.iUserData5 = iUserData5
    packet.iUserData6 = iUserData6
    packet.iUserData7 = iUserData7
    packet.iUserData8 = iUserData8

    SEND_MSG(g_EventScouter, packet)

def PartyShareTargetRes(self, wResultCode) -> None:
    data: "SNtlEventPartyShareTargetRes" = None
    data.wResultCode = wResultCode

    SEND_MSG(g_EventPartyShareTargetRes, data)

def PartyShareTargetNfy(self, aShareTargetInfos) -> None:
    data: "SNtlEventPartyShareTargetNfy" = None
    memcpy(data.sharetargetInfo, aShareTargetInfos, len(sSHARETARGET_INFO) * NTL_MAX_SHARETARGET_COUNT)

    SEND_MSG(g_EventPartyShareTargetNfy, data)

def ShareTargetMarking(self, hSerialId, bySlot) -> None:
    data: "SNtlEventShareTargetSelect" = None
    data.hSerialId = hSerialId
    data.bySlot = bySlot

    SEND_MSG(g_EventShareTargetSelect, data)

def ShareTargetRelease(self, hSerialId) -> None:
    data: "SNtlEventShareTargetRelease" = None
    data.hSerialId = hSerialId

    SEND_MSG(g_EventShareTargetRelease, data)

def AvatarTargetStateChange(self) -> None:
    SEND_MSG(g_EventAvatarTargetStateChange, None)

def SobOnBus(self, hSerialId, bRideOn, hBusSerialId) -> None:
    data: "SNtlEventSobOnBus" = None
    data.hSerialId = hSerialId
    data.bRideOn = bRideOn
    data.hBusSerialId = hBusSerialId

    SEND_MSG(g_EventSobOnBus, data)

def SobOnVehicle(self, hSerialId, bRideOn, hDriverId, uiVehicleTblIdx) -> None:
    data: "SNtlEventSobOnVehicle" = None
    data.hSerialId = hSerialId
    data.bRideOn = bRideOn
    data.hDriverId = hDriverId
    data.uiVehicleTblIdx = uiVehicleTblIdx

    SEND_MSG(g_EventSobOnVehicle, data)

def BusMove(self, byMessage, hSerialId, idxBusTable, pV3Pos, pV3Dir) -> None:
    data: "SNtlEventBusMove" = None
    data.byMessage = byMessage
    data.hBus = hSerialId
    data.idxBusTable = idxBusTable
    data.pV3Pos = pV3Pos
    data.pV3Dir = pV3Dir

    SEND_MSG(g_EventBusMove, data)

def SobVehicleStart(self, hDriver, hVehicleItem, tblVehicleItem) -> None:
    data: "SNtlEventSobVehicleStart" = None
    data.hSerialId = hDriver
    data.hVehicleItem = hVehicleItem
    data.tblVehicleItem = tblVehicleItem

    SEND_MSG(g_EventSobVehicleStart, data)

def SobRideOnOffVehicle(self, hSerialId, bRideOn, uiVehicleTblIdx) -> None:
    data: "SNtlEventSobRideOnOffVehicle" = None
    data.hSerialId = hSerialId
    data.bRideOn = bRideOn
    data.uiVehicleTblIdx = uiVehicleTblIdx

    SEND_MSG(g_EventSobRideOnOffVehicle, data)

def SobVehicleEngine(self, hSerialId, byMessage, uiParam=0xffffffff*/) -> None:
    data: "SNtlEventSobVehicleEngine" = None
    data.hSerialId = hSerialId
    data.byMessage = byMessage
    data.uiParam = uiParam

    SEND_MSG(g_EventSobVehicleEngine, data)

def SobVehicleStunt(self, hSerialId) -> None:
    data: "SNtlEventSobVehicleStunt" = None
    data.hSerialId = hSerialId

    SEND_MSG(g_EventSobVehicleStunt, data)

def SobAfterEffectRemainTimeNfy(self, dwTimeRemaining) -> None:
    data: "SNtlEventAfterEffectRemainTimeNfy" = None
    data.dwTimeRemaining = dwTimeRemaining

    SEND_MSG(g_EventAfterEffectRemainTimeNfy, data)

def TLDefaultSkin(self, pFontName, rgbFontBackColor, rgbFontColor, nFontSize, uiFontAllign, vFontOffset, vMsgLayerOffset, vOkOffset, vIMGOffset) -> None:
    data: "SNtlEventTLDefaultSkin" = None
    data.pFontName = pFontName
    data.rgbFontBackColor = rgbFontBackColor
    data.rgbFontColor = rgbFontColor
    data.nFontSize = nFontSize
    data.uiFontAllign = uiFontAllign
    data.vFontOffset = vFontOffset
    data.vMsgLayerOffset = vMsgLayerOffset
    data.vOkOffset = vOkOffset
    data.vIMGOffset = vIMGOffset

    SEND_MSG( g_EventTLDefaultSkin, data )

def TLGuideMsg_ShowHide(self, uiTextTblIdx, fFadeInOutTime, bShow) -> None:
    data: "SNtlEventTLGuideMsg_ShowHide" = None
    data.uiTextTblIdx = uiTextTblIdx
    data.fFadeInOutTime = fFadeInOutTime
    data.bShow = bShow

    SEND_MSG( g_EventTLGuideMsg_ShowHide, data )

def TLGuideMsg_ChangeColor(self, uiTextTblIdx, fFadeInOutTime, rgbFontBackColor, rgbFontColor) -> None:
    data: "SNtlEventTLGuideMsg_ChangeColor" = None
    data.uiTextTblIdx = uiTextTblIdx
    data.fFadeInOutTime = fFadeInOutTime
    data.rgbFontBackColor = rgbFontBackColor
    data.rgbFontColor = rgbFontColor

    SEND_MSG( g_EventTLGuideMsg_ChangeColor, data )

def TLGuideIMG_ShowHide(self, pIMGName, fFadeInOutTime, bShow, fSizeRate=1. */) -> None:
    data: "SNtlEventTLGuideIMG_ShowHide" = None
    data.pIMGName = pIMGName
    data.fFadeInOutTime = fFadeInOutTime
    data.bShow = bShow
    data.fSizeRate = fSizeRate

    SEND_MSG( g_EventTLGuideIMG_ShowHide, data )

def TLGuideIMGOk_ShowHide(self, fFadeInOutTime, bShow) -> None:
    data: "SNtlEventTLGuideIMGOk_ShowHide" = None
    data.fFadeInOutTime = fFadeInOutTime
    data.bShow = bShow

    SEND_MSG( g_EventTLGuideIMGOk_ShowHide, data )

def TLUIIndicator_ShowHide(self, uiTLIndicatorType, pcFlashName, vFocusOffPos, bShow) -> None:
    data: "SNtlEventTLUIIndicator_ShowHide" = None
    data.uiTLIndicatorType = uiTLIndicatorType
    data.pcFlashName = pcFlashName
    data.vFocusOffPos = vFocusOffPos
    data.bShow = bShow

    SEND_MSG( g_EventTLUIIndicator_ShowHide, data )

def TLMouseInputLockUnlock(self, uiMouseInputType, bLock) -> None:
    data: "SNtlEventTLMouseInputLockUnlock" = None
    data.uiMouseInputType = uiMouseInputType
    data.bLock = bLock

    SEND_MSG( g_EventTLMouseInputLockUnlock, data )

def TLKeyboardInputLockUnlock(self, uiKeyboardInputType, bLock) -> None:
    data: "SNtlEventTLKeyboardInputLockUnlock" = None
    data.uiKeyboardInputType = uiKeyboardInputType
    data.bLock = bLock

    SEND_MSG( g_EventTLKeyboardInputLockUnlock, data )

def TLActionMapBackup(self) -> None:
    data: "SNtlEventTLActionMapBackup" = None

    SEND_MSG( g_EventTLActionMapBackup, data )

def TLActionMapRestore(self) -> None:
    data: "SNtlEventTLActionMapRestore" = None

    SEND_MSG( g_EventTLActionMapRestore, data )

def TLExcuteQuest(self, tQuestID) -> None:
    data: "SNtlEventTLExcuteQuest" = None
    data.tQuestID = tQuestID

    SEND_MSG( g_EventTLExcuteQuest, data )

def TLAttackLockUnlock(self, uiAttackType, bLock) -> None:
    data: "SNtlEventTLAttackLockUnlock" = None
    data.uiAttackType = uiAttackType
    data.bLock = bLock

    SEND_MSG( g_EventTLAttackLockUnlock, data )

def TLPlayCamera_TBLIDX(self, uiCameraType, uiTblIdx) -> None:
    data: "SNtlEventTLPlayCamera" = None
    data.uiCameraType = uiCameraType
    data.uiTblIdx = uiTblIdx

    SEND_MSG( g_EventTLPlayCamera, data )

def TLMinimap(self, bShow) -> None:
    data: "SNtlEventTLMinimap" = None
    data.bShow = bShow

    SEND_MSG( g_EventTLMinimap, data )

def TLNotifyLockUnlock(self, byLockType, byIndex, bLock) -> None:
    data: "SNtlEventTLLockUnlcok" = None
    data.byLockType = byLockType
    data.byIndex = byIndex
    data.bLock = bLock

    SEND_MSG( g_EventTLNotifyLockUnlock, data )

def TLPlayCamera_POS(self, uiCameraType, vTargetPos) -> None:
    data: "SNtlEventTLPlayCamera" = None
    data.uiCameraType = uiCameraType
    data.vTargetPos = vTargetPos

    SEND_MSG( g_EventTLPlayCamera, data )

def TLCondition(self, uiCondType, uiParam1=0xffffffff*/) -> None:
    data: "SNtlEventTLCondition" = None
    data.uiCondType = uiCondType
    data.uiParam1 = uiParam1

    SEND_MSG( g_EventTLCondition, data )

def SobCondConfused(self, bAffect, hSubject, hTargetSerialId) -> None:
    data: "SNtlEventCondConfused" = None
    data.bAffect = bAffect
    data.hSubject = hSubject
    data.hTargetSerialId = hTargetSerialId

    SEND_MSG(g_EventSobCondConfused, data)

def SobCondTerror(self, bAffect, hSubject, hAttackerSerialId) -> None:
    data: "SNtlEventCondTerror" = None
    data.bAffect = bAffect
    data.hSubject = hSubject
    data.hAttackerSerialId = hAttackerSerialId

    SEND_MSG(g_EventSobCondTerror, data)

def TLDisableMinimap(self) -> None:
    SEND_MSG(g_EventTLDisableMinimap, None)

def TLDisableDialogMoveOption(self, bDiableDialogMoveOption) -> None:
    data: "SNtlEventTLDisableDialogMoveOption" = None
    data.bDiableDialogMoveOption = bDiableDialogMoveOption

    SEND_MSG(g_EventTLDisableDialogMoveOption, data)

def TLEnableSkip(self, bEnableSkip) -> None:
    data: "SNtlEventTLEnableSkip" = None
    data.bEnableSkip = bEnableSkip

    SEND_MSG(g_EventTLEnableSkip, data)

def MinorMatchStateUpdate(self, byMatchState, byStage, dwRemainTime, bEnterState) -> None:
    data: "SNtlEventMinorMatchStateUpdate" = None
    data.byMatchState = byMatchState
    data.byStage = byStage
    data.dwRemainTime = dwRemainTime
    data.bEnterState = bEnterState

    SEND_MSG( g_EventMinorMatchStateUpdate, data )

def MinorMatchTeamInfo(self, byMatchIndex, byTeamCount, wTeamInfo_var, pData) -> None:
    data: "SNtlEventMinorMatchTeamInfo" = None
    data.byMatchIndex = byMatchIndex
    data.byTeamCount = byTeamCount
    data.wTeamInfo_var = wTeamInfo_var
    data.pData = pData

    SEND_MSG( g_EventMinorMatchTeamInfo, data )

def MinorMatchPlayerState(self, hPlayer, byPcState) -> None:
    data: "SNtlEventMinorMatchPlayerState" = None
    data.hPlayer = hPlayer
    data.byPcState = byPcState

    SEND_MSG( g_EventMinorMatchPlayerState, data )

def MinorMatchUpdateScore(self, wTeamType, byScore, hSlayer, hFainter) -> None:
    data: "SNtlEventMinorMatchUpdateScore" = None
    data.wTeamType = wTeamType
    data.byScore = byScore
    data.hSlayer = hSlayer
    data.hFainter = hFainter

    SEND_MSG( g_EventMinorMatchUpdateScore, data )

def MinorMatchTeamScore(self, byCount, pTeamScore) -> None:
    data: "SNtlEventMinorMatchTeamScore" = None
    data.byCount = byCount
    memcpy( data.aTeamScore, pTeamScore, len( sMATCH_MINORMATCH_TEAM_SCORE ) * byCount )

    SEND_MSG( g_EventMinorMatchTeamScore, data )

def MinorMatchSelection(self, wWinnerTeam, byTeamCount, pSelection) -> None:
    data: "SNtlEventMinorMatchSelection" = None
    data.wWinnerTeam = wWinnerTeam
    data.byTeamCount = byTeamCount
    memcpy( data.aSelection, pSelection, len( sMINORMATCH_SELECTION_DATA ) * byTeamCount )

    SEND_MSG( g_EventMinorMatchSelection, data )

def MinorMatchStageFinish(self, byStageResult, wStageWinner) -> None:
    data: "SNtlEventMinorMatchStageFinish" = None
    data.byStageResult = byStageResult
    data.wStageWinner = wStageWinner

    SEND_MSG( g_EventMinorMatchStageFinish, data )

def MinorMatchMatchFinish(self, byMatchResult, wMatchWinner, byKillCount) -> None:
    data: "SNtlEventMinorMatchMatchFinish" = None
    data.byMatchResult = byMatchResult
    data.wMatchWinner = wMatchWinner
    data.byKillCount = byKillCount

    SEND_MSG( g_EventMinorMatchMatchFinish, data )

def MajorMatchStateUpdate(self, byMatchState, byStage, dwRemainTime, bEnterState) -> None:
    data: "SNtlEventMajorMatchStateUpdate" = None
    data.byMatchState = byMatchState
    data.byStage = byStage
    data.dwRemainTime = dwRemainTime
    data.bEnterState = bEnterState

    SEND_MSG( g_EventMajorMatchStateUpdate, data )

def MajorMatchTeamInfo(self, byMatchDepth, byMatchIndex, byTeamCount, wTeamInfo_var, pData) -> None:
    data: "SNtlEventMajorMatchTeamInfo" = None
    data.byMatchDepth = byMatchDepth
    data.byMatchIndex = byMatchIndex
    data.byTeamCount = byTeamCount
    data.wTeamInfo_var = wTeamInfo_var
    data.pData = pData

    SEND_MSG( g_EventMajorMatchTeamInfo, data )

def MajorMatchPlayerState(self, hPlayer, byPcState) -> None:
    data: "SNtlEventMajorMatchPlayerState" = None
    data.hPlayer = hPlayer
    data.byPcState = byPcState

    SEND_MSG( g_EventMajorMatchPlayerState, data )

def MajorMatchUpdateScore(self, pStageScore) -> None:
    data: "SNtlEventMajorMatchUpdateScore" = None
    data.pStageScore = pStageScore

    SEND_MSG( g_EventMajorMatchUpdateScore, data )

def MajorMatchStageFinish(self, pStageScore, wStageWinner, byStageResult, bIsObserver) -> None:
    data: "SNtlEventMajorMatchStageFinish" = None
    data.pStageScore = pStageScore
    data.wStageWinner = wStageWinner
    data.byStageResult = byStageResult
    data.bIsObserver = bIsObserver

    SEND_MSG( g_EventMajorMatchStageFinish, data )

def MajorMatchMatchFinish(self, pStageScore, wMatchWinner, byMatchResult) -> None:
    data: "SNtlEventMajorMatchMatchFinish" = None
    data.pStageScore = pStageScore
    data.wMatchWinner = wMatchWinner
    data.byMatchResult = byMatchResult

    SEND_MSG( g_EventMajorMatchMatchFinish, data )

def FinalMatchStateUpdate(self, byMatchState, byStage, dwRemainTime, bEnterState) -> None:
    data: "SNtlEventFinalMatchStateUpdate" = None
    data.byMatchState = byMatchState
    data.byStage = byStage
    data.dwRemainTime = dwRemainTime
    data.bEnterState = bEnterState

    SEND_MSG( g_EventFinalMatchStateUpdate, data )

def FinalMatchTeamInfo(self, byMatchDepth, byMatchIndex, byTeamCount, wTeamInfo_var, pData) -> None:
    data: "SNtlEventFinalMatchTeamInfo" = None
    data.byMatchDepth = byMatchDepth
    data.byMatchIndex = byMatchIndex
    data.byTeamCount = byTeamCount
    data.wTeamInfo_var = wTeamInfo_var
    data.pData = pData

    SEND_MSG( g_EventFinalMatchTeamInfo, data )

def FinalMatchPlayerState(self, hPlayer, byPcState) -> None:
    data: "SNtlEventFinalMatchPlayerState" = None
    data.hPlayer = hPlayer
    data.byPcState = byPcState

    SEND_MSG( g_EventFinalMatchPlayerState, data )

def FinalMatchUpdateScore(self, pStageScore) -> None:
    data: "SNtlEventFinalMatchUpdateScore" = None
    data.pStageScore = pStageScore

    SEND_MSG( g_EventFinalMatchUpdateScore, data )

def FinalMatchStageFinish(self, pStageScore, wStageWinner, byStageResult, bIsObserver) -> None:
    data: "SNtlEventFinalMatchStageFinish" = None
    data.pStageScore = pStageScore
    data.wStageWinner = wStageWinner
    data.byStageResult = byStageResult
    data.bIsObserver = bIsObserver

    SEND_MSG( g_EventFinalMatchStageFinish, data )

def FinalMatchMatchFinish(self, pStageScore, wMatchWinner, byMatchResult) -> None:
    data: "SNtlEventFinalMatchMatchFinish" = None
    data.pStageScore = pStageScore
    data.wMatchWinner = wMatchWinner
    data.byMatchResult = byMatchResult

    SEND_MSG( g_EventFinalMatchMatchFinish, data )

def AwardInfo(self, paTeamNameIndex, pData) -> None:
    data: "SNtlEventAwardInfo" = None
    data.paTeamNameIndex = paTeamNameIndex
    data.pData = pData

    SEND_MSG( g_EventAwardInfo, data )

def BudokaiStateInfoNfy(self, wSeasonCount, tmDefaultOpen, pStateInfo, pMatchStateInfo, pJoinInfo) -> None:
    data: "sNtlEventBudokaiStateInfoNfy" = None
    .ZeroMemory( data, len(sNtlEventBudokaiStateInfoNfy) )
    data.wSeasonCount = wSeasonCount
    data.tmDefaultOpenTime = tmDefaultOpen
    .CopyMemory(data.sStateInfo, pStateInfo, len(sBUDOKAI_UPDATE_STATE_INFO))
    .CopyMemory(data.aMatchStateInfo, pMatchStateInfo, len(sBUDOKAI_UPDATE_MATCH_STATE_INFO)*MAX_BUDOKAI_MATCH_TYPE)
    .CopyMemory(data.sJoinInfo, pJoinInfo, len(sBUDOKAI_JOIN_INFO) )

    SEND_MSG(g_EventBudokaiStateInfoNfy, data)

def BudokaiUpdateStateNfy(self, pStateInfo) -> None:
    data: "sNtlEventBudokaiUpdateStateNfy" = None
    .ZeroMemory( data, len( sNtlEventBudokaiUpdateStateNfy ) )
    .CopyMemory(data.sStateInfo, pStateInfo, len(sBUDOKAI_UPDATE_STATE_INFO) )

    SEND_MSG(g_EventBudokaiUpdateStateNfy, data)

def BudokaiUpdateMatchStateNfy(self, byMatchType, pStateInfo) -> None:
    data: "sNtlEventBudokaiUpdateMatchStateNfy" = None
    .ZeroMemory( data, len( sNtlEventBudokaiUpdateMatchStateNfy ) )
    data.byMatchType = byMatchType
    .CopyMemory(data.sStateInfo, pStateInfo, len(sBUDOKAI_UPDATE_MATCH_STATE_INFO) )

    SEND_MSG( g_EventBudokaiUpdateMatchStateNfy, data )

def BudokaiJoinIndividualRes(self, wResultCode, wJoinId, bDojoRecommender) -> None:
    data: "SNtlEventBudokaiJoinIndividualRes" = None
    data.wResultCode = wResultCode
    data.wJoinId = wJoinId
    data.bDojoRecommender = bDojoRecommender

    SEND_MSG( g_EventBudokaiJoinIndividualRes, data )

def BudokaiJoinTeamInfoRes(self, wResultCode, byMemberCount, pPointInfo) -> None:
    data: "SNtlEventBudokaiJoinTeamInfoRes" = None
    data.wResultCode = wResultCode
    data.byMemberCount = byMemberCount
    .CopyMemory( data.asPointInfo, pPointInfo, len( sBUDOKAI_TEAM_POINT_INFO ) * byMemberCount )

    SEND_MSG( g_EventBudokaiJoinTeamInfoRes, data )

def BudokaiLeaveIndividualRes(self, wResultCode) -> None:
    data: "SNtlEventBudokaiLeaveIndividualRes" = None
    data.wResultCode = wResultCode

    SEND_MSG( g_EventBudokaiLeaveIndividualRes, data )

def BudokaiJoinTeamRes(self, wResultCode, hTroublePC, fTotalRankPoint, wJoinId, pTeamName, byMemberCount, pPointInfo) -> None:
    data: "SNtlEventBudokaiJoinTeamRes" = None
    .ZeroMemory( data, len( SNtlEventBudokaiJoinTeamRes ) )
    data.wResultCode = wResultCode
    data.hTroublePc = hTroublePC
    data.fTotalRankPoint = fTotalRankPoint
    data.wJoinId = wJoinId
    .CopyMemory( data.wszTeamName, pTeamName, len(WCHAR) * (NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1) )
    data.byMemberCount = byMemberCount
    .CopyMemory( data.aTeamInfo, pPointInfo, len( sBUDOKAI_TEAM_POINT_INFO ) * byMemberCount )


    SEND_MSG( g_EventBudokaiJoinTeamRes, data )

def BudokaiJoinTeamNfy(self, fTotalRankPoint, wJoinId, pTeamName, byMemberCount, pPointInfo) -> None:
    data: "SNtlEventBudokaiJoinTeamNfy" = None
    .ZeroMemory( data, len( SNtlEventBudokaiJoinTeamNfy ) )
    data.fTotalRankPoint = fTotalRankPoint
    data.wJoinId = wJoinId
    .CopyMemory( data.wszTeamName, pTeamName, len(WCHAR) * (NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1) )
    data.byMemberCount = byMemberCount
    .CopyMemory( data.aTeamInfo, pPointInfo, len( sBUDOKAI_TEAM_POINT_INFO ) * byMemberCount )

    SEND_MSG( g_EventBudokaiJoinTeamNfy, data )

def BudokaiLeaveTeamRes(self, wResultCode) -> None:
    data: "SNtlEventBudokaiLeaveTeamRes" = None
    data.wResultCode = wResultCode

    SEND_MSG( g_EventBudokaiLeaveTeamRes, data )

def BudokaiLeaveTeamNfy(self) -> None:
    SEND_MSG( g_EventBudokaiLeaveTeamNfy, None )

def BudokaiLeaveTeamMemberRes(self, wResultCode) -> None:
    data: "SNtlEventBudokaiLeaveTeamMemberRes" = None
    data.wResultCode = wResultCode

    SEND_MSG( g_EventBudokaiLeaveTeamMemberRes, data )

def BudokaiLeaveTeamMemberNfy(self, pwcMemberName) -> None:
    data: "SNtlEventBudokaiLeaveTeamMemberNfy" = None
    data.pwcMemberName = pwcMemberName

    SEND_MSG( g_EventBudokaiLeaveTeamMemberNfy, data )

def BudokaiJoinInfoRes(self, wResultCode, byMatchType, pIndividualInfo, pTeamInfo) -> None:
    data: "SNtlEventBudokaiJoinInfoRes" = None
    data.wResultCode = wResultCode
    data.byMatchType = byMatchType

    if byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
        .CopyMemory( data.sIndividualInfo, pIndividualInfo, len( sBUDOKAI_REGISTER_INDIVIDUAL_INFO ) )
    elif byMatchType == BUDOKAI_MATCH_TYPE_TEAM:
        .CopyMemory( data.sTeamInfo, pTeamInfo, len( sBUDOKAI_REGISTER_TEAM_INFO ) )

def BudokaiMudosaInfoRes(self, wResultCode, byMudosaCount, paMudosaInfo) -> None:
    data: "SNtlEventBudokaiMudosaInfoRes" = None
    data.wResultCode = wResultCode
    data.byMudosaCount = byMudosaCount

    memset( data.aMudosaInfo, 0, len( sBUDOKAI_MUDOSA_INFO ) * BUDOKAI_MAX_MUDOSA_INFO_COUNT )

    for i in range(0, byMudosaCount):
        memcpy( data.aMudosaInfo[i], paMudosaInfo[i], len( sBUDOKAI_MUDOSA_INFO ) )

    SEND_MSG( g_EventBudokaiMudosaInfoRes, data )

def BotHelpMe_Nfy(self, hSerialId, bisRequester) -> None:
    data: "SNtlEventBotHelpMe_Nfy" = None
    data.hSerialId = hSerialId
    data.bIsRequester = bisRequester

    SEND_MSG(g_EventBotHelpMe_Nfy, data)

def ActionScreenShot(self, strFileName) -> None:
    data: "SNtlEventScreenShot" = None
    data.strFileName = strFileName

    SEND_MSG(g_EventScreenShot, data)

def ActionSkillSelectMode(self, bSelect, hSerialId) -> None:
    CNtlSLGlobal.m_bSelectSkillMode = bSelect

    data: "SNtlEventSkillSelectMode" = None
    data.bSelect = bSelect

    if bSelect:
        CNtlSLGlobal.m_hSelectSkillModeHandle = hSerialId
        data.hSerialId = hSerialId
    else:
        data.hSerialId = CNtlSLGlobal.m_hSelectSkillModeHandle
        CNtlSLGlobal.m_hSelectSkillModeHandle = hSerialId

    SEND_MSG(g_EventSkillSelectMode, data)

def BudokaiJoinStateNfy(self, byMatchType, byJoinState, byJoinResult) -> None:
    data: "SNtlEventBudokaiJoinStateNfy" = None
    data.byMatchType = byMatchType
    data.byJoinState = byJoinState
    data.byJoinResult = byJoinResult

    SEND_MSG( g_EventBudokaiJoinStateNfy, data )

def BudokaiJoinStateRes(self, wResultCode, byMatchType, byJoinState, byJoinResult) -> None:
    data: "SNtlEventBudokaiJoinStateRes" = None
    data.wResultCode = wResultCode
    data.byMatchType = byMatchType
    data.byJoinState = byJoinState
    data.byJoinResult = byJoinResult

    SEND_MSG( g_EventBudokaiJoinStateRes, data )

def BudokaiNoticeNfy(self, byNoticeType, tblidxNotice, pData) -> None:
    sData: "SNtlEventBudokaiNoticeNfy" = None
    sData.byNoticeType = byNoticeType
    sData.tblidxNotice = tblidxNotice
    sData.pData = pData

    SEND_MSG( g_EventBudokaiNoticeNfy, sData )

def CinematicGuiCommand(self, szCommand, bShow) -> None:
    sData: "SNtlEventCinematicGuiCommand" = None
    sData.szCommand = szCommand
    sData.bShow = bShow

    SEND_MSG( g_EventCinematicGuiCommand, sData )

def DialogEvent(self, nType) -> None:
    sData: "SNtlEventDialogMove" = None
    sData.nType = nType

    SEND_MSG( g_EventDialogMove, sData )

def GambleAniStart(self, hGambleNpc) -> None:
    sData: "SNtlEventGambleAniStart" = None
    sData.hSerialId = hGambleNpc

    SEND_MSG( g_EventGambleAniStart, sData )

    # Test
    #	GambleAniEnd( hGambleNpc );

def GambleAniEnd(self, hGambleNpc) -> None:
    sData: "SNtlEventGambleAniEnd" = None
    sData.hGambleNpc = hGambleNpc

    SEND_MSG( g_EventGambleAniEnd, sData )

def GameServerChangeOut(self) -> None:
    SEND_MSG( g_EventGameServerChangeOut, None )

def GameServerChangeIn(self) -> None:
    SEND_MSG( g_EventGameServerChangeIn, None )

def GameServerChannelChanged(self) -> None:
    SEND_MSG( g_EventGameServerChannelChanged, None )

def CameraObserver(self, eType, nIndex) -> None:
    data: "SNtlEventCameraObserver" = None
    data.eType = eType
    data.nIndex = nIndex

    SEND_MSG(g_EventCameraObserver, data)

def GameChatOption(self, byData1, byData2, byData3) -> None:
    data: "SNtlEventGameChatOption" = None
    data.byData1 = byData1
    data.byData2 = byData2
    data.byData3 = byData3

    SEND_MSG( g_EventGameChatOption, data )

def TenkaichiMarking(self, hSerialID, byType) -> None:
    data: "SNtlEventTenkaichiMarking" = None
    data.hSerialId = hSerialID
    data.byType = byType

    SEND_MSG(g_EventTenkaichiMarking, data)

def SobEventTitleEffect(self, hSerialID, bCreate, pchBone, pchEffect) -> None:
    data: "SNtlEventTitleEffect" = None
    data.hSerialId = hSerialID
    data.bCreate = bCreate
    data.pchBone = pchBone
    data.pchEffect = pchEffect

    SEND_MSG(g_EventSobEventTitleEffect, data)

def BudokaiProgressMessageNfy(self, byMsgId) -> None:
    data: "SNtlEventBudokaiProgressMessageNfy" = None
    data.byMsgId = byMsgId

    SEND_MSG( g_EventBudokaiProgressMessageNfy, data )

def SobTargetMarkSelect(self, hSerialId) -> None:
    data: "SNtlEventSobTargetMarkSelect" = None
    data.hSerialId = hSerialId

    Logic_SetTargetMarkingID(hSerialId)

    SEND_MSG(g_EventSobTargetMarkSelect, data)

def SobTargetMarkRelease(self, hSerialId) -> None:
    data: "SNtlEventSobTargetMarkRelease" = None
    data.hSerialId = hSerialId

    Logic_SetTargetMarkingID(INVALID_SERIAL_ID)

    SEND_MSG(g_EventSobTargetMarkRelease, data)

def SobPushingNfy(self, hSerialId, byAttackResult, wAttackResultValue, vDestPos) -> None:
    data: "SNtlEventSobPushingNfy" = None
    data.hSerialId = hSerialId
    data.byAttackResult = byAttackResult
    data.wAttackResultValue = wAttackResultValue
    data.vDestPos = vDestPos

    SEND_MSG(g_EventSobPushingNfy, data)

def SobGuardCrush(self, hSerialId) -> None:
    data: "SNtlEventSobGuardCrush" = None
    data.hSerialId = hSerialId

    SEND_MSG(g_EventSobGuardCrush, data)

def SobMovePatternSync(self, hSerialId, bySyncUnitId) -> None:
    data: "SNtlEventSobMovePatternSync" = None
    data.hSerialId = hSerialId
    data.bySyncUnitId = bySyncUnitId

    SEND_MSG(g_EventSobMovePatternSync, data)

def SobAirJump(self, hSerialId, byMoveDirection, vDir) -> None:
    sSobMove: "SNtlEventSobAirJump" = None
    sSobMove.hSerialId = hSerialId
    sSobMove.vDir = vDir
    sSobMove.byMoveDirection = byMoveDirection

    SEND_MSG(g_EventSobAirJump, sSobMove)

def SobAirAccel(self, hSerialId, byMoveFlag, byMoveDirection, vLoc, vDir) -> None:
    sSobMove: "SNtlEventSobAirAccel" = None
    sSobMove.hSerialId = hSerialId
    sSobMove.vLoc = vLoc
    sSobMove.vDir = vDir
    sSobMove.byMoveFlag = byMoveFlag
    sSobMove.byMoveDirection = byMoveDirection

    SEND_MSG(g_EventSobAirAccel, sSobMove)

def ChangeCharName(self, charid, wchCharName, wchOldCharName) -> None:
    data: "SNtlEventChangeCharName" = None
    data.charid = charid
    wcscpy_s(data.wchCharName, NTL_MAX_SIZE_CHAR_NAME + 1, wchCharName)
    wcscpy_s(data.wchOldCharName, NTL_MAX_SIZE_CHAR_NAME + 1, wchOldCharName)

    SEND_MSG(g_EventChangeCharName, data)

def ChangeNickName(self, hSerialID, nicknameTblidx) -> None:
    data: "SNtlEventChangeNickName" = None
    data.hSerialID = hSerialID
    data.nicknameTblidx = nicknameTblidx

    SEND_MSG(g_EventChangeNickName, data)

def ChangeClassAuthorityChanged(self, bCanChangeClass) -> None:
    data: "SNtlEventChangeClassAuthorityChanged" = None
    data.bCanChangeClass = bCanChangeClass

    SEND_MSG( g_EventChangeClassAuthorityChangedNfy, data )

def SobCondHidingKi(self, bAffect, hSubject) -> None:
    data: "SNtlEventCondHidingKi" = None
    data.bAffect = bAffect
    data.hSerialID = hSubject

    SEND_MSG(g_EventSobCondHindingKi, data)

def DynamicObjectUpdateState(self, hSerial, pBrief, pState) -> None:
    data: "SNtlEventDynamicObjectUpdateState" = None
    data.uiHandle = hSerial
    data.pBrief = pBrief
    data.pState = pState

    SEND_MSG( g_EventDynamicObjectUpdateState, data )

def HoipoiMixRecipeReg(self, idxRecipeTbl) -> None:
    sData: "SNtlEventHoipoiMixRecipeRegNfy" = None
    sData.idxRecipeTbl = idxRecipeTbl

    SEND_MSG( g_EventHoipoiMixRecipeRegNfy, sData )


def HoipoiMixItemRecipeInfo(self, wCount, pRecipeData) -> None:
    sData: "SNtlEventHoipoiMixItemRecipeInfo" = None
    sData.wCount = wCount
    sData.pRecipeData = pRecipeData

    SEND_MSG( g_EventHoipoiMixItemRecipeInfo, sData )

def HoipoiMixItemMakeExp(self, dwCurExp, byCurLevel, dwExpGained) -> None:
    sData: "SNtlEventHoipoiMixItemMakeExpNfy" = None
    sData.dwCurExp = dwCurExp
    sData.byCurLevel = byCurLevel
    sData.dwExpGained = dwExpGained

    SEND_MSG( g_EventHoipoiMixItemMakeExpNfy, sData )

def HoipoiMixInfoUpdate(self, byType, dwData) -> None:
    sData: "SNtlEventHoipoiMixInfoUpdate" = None
    sData.byType = byType
    sData.dwData = dwData

    SEND_MSG( g_EventHoipoiMixInfoUpdate, sData )

def SobChangeAdult(self, hSerialId, bAdult) -> None:
    data: "SNtlEventSobChangeAdult" = None
    data.hSerialId = hSerialId
    data.bAdult = bAdult

    SEND_MSG(g_EventSobChangeAdult, data)

def EventSobCharTitleSelectNfy(self, hHandle, uiTitle) -> None:
    data: "SDboEventCharTitleSelectNfy" = None
    data.hSerialId = hHandle
    data.uiTitle = uiTitle

    SEND_MSG(g_EventCharTitleSelectNfy, data)

def EnableAir(self, bFlag) -> None:
    sData: "SNtlEventEnableAir" = None
    sData.bFlag = bFlag

    SEND_MSG(g_EventEnableAir, sData)

def SobSetAp(self, nAp, nMaxAp) -> None:
    sData: "SNtlEventSetAp" = None
    sData.nAp = nAp
    sData.nMaxAp = nMaxAp

    SEND_MSG(g_EventSetAp, sData)

def SobTransformCandy(self, hSerialId, bTransform) -> None:
    data: "SNtlEventTransformCandy" = None
    data.hSerialId = hSerialId
    data.bTransform = bTransform

    SEND_MSG(g_EventTransformCandy, data)


def SobTransformRollingAttack(self, hSerialId, bTransform) -> None:
    data: "SNtlEventTransformRollingAttack" = None
    data.hSerialId = hSerialId
    data.bTransform = bTransform

    SEND_MSG(g_EventTransformRollingAttack, data)

def CharRefreshBattleAttributeModifier(self, hSerial, fHonestOffenceModifier, fHonestDefenceModifier, fStrangeOffenceModifier, fStrangeDefenceModifier, fWildOffenceModifier, fWildDefenceModifier, fEleganceOffenceModifier, fEleganceDefenceModifier, fFunnyOffenceModifier, fFunnyDefenceModifier) -> None:
    data: "SNtlEventCharRefreshBattleAttributeModifier" = None
    data.hSerialID = hSerial
    data.fHonestOffenceModifier = fHonestOffenceModifier
    data.fHonestDefenceModifier = fHonestDefenceModifier
    data.fStrangeOffenceModifier = fStrangeOffenceModifier
    data.fStrangeDefenceModifier = fStrangeDefenceModifier
    data.fWildOffenceModifier = fWildOffenceModifier
    data.fWildDefenceModifier = fWildDefenceModifier
    data.fEleganceOffenceModifier = fEleganceOffenceModifier
    data.fEleganceDefenceModifier = fEleganceDefenceModifier
    data.fFunnyOffenceModifier = fFunnyOffenceModifier
    data.fFunnyDefenceModifier = fFunnyDefenceModifier

    SEND_MSG(g_EventCharRefreshBattleAttributeModifier, data)

def NPCCommuExit(self) -> None:
    SEND_MSG(g_EventNPCCommuExit, None)

def CharRankPointResetNfy(self) -> None:
    SEND_MSG(g_EventCharRankPointResetNfy, None )

def SobTransformSequela(self, hSerialId) -> None:
    data: "SNtlEventSobTransfromSequela" = None
    data.hSerialId = hSerialId

    SEND_MSG(g_EventSobTransformSequela, data)

def SobCinematicScale(self, hSerialId, fScale, fTime) -> None:
    data: "SNtlEventSobCinematicScale" = None
    data.hSerialId = hSerialId
    data.fScale = fScale
    data.fTime = fTime

    SEND_MSG(g_EventCinematicScale, data)

def QuickSlotGuiMode(self, bExpand1, bExpand2) -> None:
    data: "SNtlEventQuickSlotGuiMode" = None
    data.bExpand1 = bExpand1
    data.bExpand2 = bExpand2

    SEND_MSG( g_EventQuickSlotGuiMode, data )

def QuickSlotLockMode(self, bLock) -> None:
    data: "SNtlEventQuickSlotLockMode" = None
    data.bLock = bLock

    SEND_MSG( g_EventQuickSlotLockMode, data )

def MobDie(self, uiSerialID) -> None:
    data: "SNtlEventMobDie" = None
    data.m_hSerialID = uiSerialID

    SEND_MSG( g_EventMobDie, data )

def ActionFuncSitAndStand(self) -> None:
    SEND_MSG(g_EventActionFuncSitAndStand, None)
def ActionFuncBasicAttack(self) -> None:
    SEND_MSG(g_EventActionFuncBasicAttack, None)
def ActionFuncAssist(self) -> None:
    SEND_MSG(g_EventActionFuncAssist, None)
def ActionFuncGetItem(self) -> None:
    SEND_MSG(g_EventActionFuncGetItem, None)

def ESCinNarrationMode(self) -> None:
    SEND_MSG(g_EventESCinNarrationMode, None)

def SobUpdateLPStatusNfy(self, hSerialId, bEmergency) -> None:
    data: "SNtlEventSobUpdateLPStatusNfy" = None
    data.hSerialId = hSerialId
    data.bEmergency = bEmergency

    SEND_MSG(g_EventSobUpdateLPStatusNfy, data)

def SobSendAttackEnd(self, hSerialId) -> None:
    data: "SNtlEventSobSendAttackEnd" = None
    data.hSerialId = hSerialId

    SEND_MSG(g_EventSobSendAttackEnd, data)
