# -*- coding: utf-8 -*-
"""
DboClient/Client/MrPoPoHandler.py

Python module, lovingly hand-ported from `DboClient/Client/MrPoPoHandler.cpp` (349 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MrPoPoHandler import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSLTBCrowdManager import *  # noqa: F403 (it is fine)
from DumpCommand import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from DragonBallTable import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLOptionManager import *  # noqa: F403 (it is fine)


from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def HandleEvent(self, nMsg, param) -> None:
    # every event acts on the avatar or the game world
    if GetNtlSLGlobal().GetSobAvatar() == None:
        return

    match nMsg:
        case MSG_MRPOPO_COLLECT_DRAGONBALL:
            OnCollectDragonBall(param)
        break
        case MSG_MRPOPO_LEARN_ALL_SKILL:
            OnLearnAllSkill()
        break
        case MSG_MRPOPO_TEST_CROWD:
            OnTestCrowd(param)
        break
        case MSG_MRPOPO_OBSERVER_STATIC:
            CNtlSLEventGenerator.CameraObserver(E_OBSERVER_TYPE_STATIC, param)
        break
        case MSG_MRPOPO_OBSERVER_LUA:
            CNtlSLEventGenerator.CameraObserver(E_OBSERVER_TYPE_NODE, param)
        break
        case MSG_MRPOPO_TEST1:
            g_fTestVal = param
        break
        case MSG_MRPOPO_TEST2:
            g_fTestVal2 = param
        break
        case MSG_MRPOPO_TEST3:
            g_fTestVal3 = param
        break
        case MSG_MRPOPO_ELAPSEDTIME_WEIGHT:
            g_fElapsedWeightValue = param
        break
        case MSG_MRPOPO_DUMP_TO_CONSOLE:
            GetDumpCmdManager().ActiveDumpTarget(CDumpCmdManager.DUMP_TARGET_CONSOLE, param)
        break
        case MSG_MRPOPO_DUMP_TO_GUI:
            GetDumpCmdManager().ActiveDumpTarget(CDumpCmdManager.DUMP_TARGET_GUI, param)
        break
        case MSG_MRPOPO_DUMP_TO_FILE:
            GetDumpCmdManager().ActiveDumpTarget(CDumpCmdManager.DUMP_TARGET_FILE, param)
        break
        case MSG_MRPOPO_DUMP:
            if param == MPP_DUMP_SELF:
                GetDumpCmdManager().OutputSobObj(GetNtlSLGlobal().GetSobAvatar().GetSerialID())
        elif param == MPP_DUMP_TARGET:
            GetDumpCmdManager().OutputSobObj(GetNtlSLGlobal().GetSobAvatar().GetTargetID())
        break
        case MSG_MRPOPO_DUMP_REG:
            GetDumpCmdManager().SetRegisterSerial(GetNtlSLGlobal().GetSobAvatar().GetTargetID())
        break
        case MSG_MRPOPO_DUMP_UNREG:
            GetDumpCmdManager().SetRegisterSerial(INVALID_SERIAL_ID)
        break
        case MSG_MRPOPO_LOWSPEC_CHAR:
            CNtlPLCharacter.SetSkipSimpleMaterial(param)
        break
        case MSG_MRPOPO_LOWSPEC_EFFECT:
            CNtlInstanceEffect.SetLowSpecEnable(param)
        break
        case MSG_MRPOPO_FREECAMERA:
            if param:
                CNtlSLEventGenerator.CameraFree()
        else:
            CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_FREE)
        break
        case MSG_MRPOPO_SCOUTER_RENDER:
            CNtlPLGlobal.m_bRenderScouter = param
        break
        case MSG_MRPOPO_RENDER_MESHSYSTEM:
            CNtlInstanceEffect.SetRenderMeshSystem(param)
        break
        case MSG_MRPOPO_RENDER_DECALSYSTEM:
            CNtlInstanceEffect.SetRenderDecalSystem(param)
        break
        case MSG_MRPOPO_TENKAICHI_MARK:
            OnTenkaichiMark(param)
            break
        case MSG_MRPOPO_TRANSLATE_STATE:
            OnChangeState(param)
            break
        case MSG_MRPOPO_TRANSFORM:
            OnTransform(param)
            break
        case MSG_MRPOPO_STUN:
            OnStun(param)
            break
        case MSG_MRPOPO_TARGET_MARKING:
            OnTargetMarking(param)
            break
        case MSG_MRPOPO_SPEC_TERRAIN_DIST:
            OnTerrainDist(param)
            break
        case MSG_MRPOPO_SPEC_TERRAIN_SHADOW:
            OnTerrainShadow(param)
            break
        case MSG_MRPOPO_SPEC_WATER_SPECULAR:
            OnWaterSpecular(param)
            break
        case MSG_MRPOPO_SPEC_CHAR_DIST:
            OnCharDist(param)
            break
        case MSG_MRPOPO_SPEC_CHAR_EDGE:
            OnCharEdge(param)
            break
        case MSG_MRPOPO_SPEC_CHAR_GRAYCOLOR:
            OnCharGrayColor(param)
            break
        case MSG_MRPOPO_SPEC_EFFECT:
            OnLowEffect(param)
            break
        case MSG_MRPOPO_SPEC_EFFECT_PARTICLE_RATIO:
            OnParticleRatio(param)
            break
        case MSG_MRPOPO_SPEC_EFFECT_MESH:
            OnMeshEffect(param)
            break
        case MSG_MRPOPO_SPEC_EFFECT_DECAL:
            OnDecalEffect(param)
            break
        case MSG_MRPOPO_PUSHING:
            OnPushTest()
            break

def SendServerCommand(self, pwszCommand) -> "RwBool":
    # the game server takes "@" commands, and only in the game
    if pwszCommand == None or pwszCommand[0] != L'@' or GetNtlSLGlobal().GetSobAvatar() == None:
        return False

    # the packet copies it with wcscpy_s, a longer one would hit the invalid parameter handler
    if wcslen(pwszCommand) >= NTL_MAX_LENGTH_OF_CHAT_MESSAGE:
        return False

    return GetDboGlobal().GetGamePacketGenerator().SendServerCommand(pwszCommand)

def OnCollectDragonBall(self, byBallType) -> None:
    # the seven balls of the first dragon ball table row of that type (eDRAGON_BALL_TYPE)
    pTable = API_GetTableContainer().GetDragonBallTable()
    for e in :TABLEIT it = pTable.Begin(); it != pTable.End(); it += 1:
        pData = it.second
        if pData.byBallType != byBallType:
            continue

        wBuf = [None] * 64  # was WCHAR[64]
        for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
            swprintf_s(wBuf, L"@additem %u", pData.aBallTblidx[i])
            SendServerCommand(wBuf)
        return

def OnLearnAllSkill(self) -> None:
    # first grade skills the class can train at this level, the server checks them again
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    byLevel = Logic_GetLevel(pAvatar)
    byClass = Logic_GetPlayerClass(pAvatar)
    pSkillContainer = pAvatar.GetSkillContainer()
    pSkillTable = API_GetTableContainer().GetSkillTable()

    wBuf = [None] * 64  # was WCHAR[64]
    for e in :TABLEIT it = pSkillTable.Begin(); it != pSkillTable.End(); it += 1:
        pData = it.second
        if not pData.bValidity_Able or not pData.bSelfTrain or pData.bDefaultDisplayOff or pData.bySkill_Grade != 1:
            continue

        if pData.byRequire_Train_Level > byLevel or not Dbo_CheckClass(byClass, pData.dwPC_Class_Bit_Flag):
            continue

        if pSkillContainer.GetSkillFromTableId(pData.tblidx):
            continue

        swprintf_s(wBuf, L"@addskill %u", pData.tblidx)
        SendServerCommand(wBuf)

def OnTestCrowd(self, nCrowdType) -> None:
    GetNtlSLCrowdManager().ChangeStep(nCrowdType)

def OnNamekTest(self) -> None:
    pActor = GetNtlSLGlobal().GetSobAvatar()
    if pActor.GetTargetID() != INVALID_SERIAL_ID:
        pTarget = GetNtlSobManager().GetSobObject(pActor.GetTargetID())
        vDir = pTarget.GetPosition() - pActor.GetPosition()
        RwV3dNormalize(vDir, vDir)
        pActor.SetDirection(vDir)

    GetNtlSLGlobal().GetSobAvatar().GetSobProxy().SetBaseAnimation(2001)

def OnTenkaichiMark(self, nType) -> None:
    CNtlSLEventGenerator.TenkaichiMarking(GetNtlSLGlobal().GetSobAvatar().GetSerialID(), nType)

def OnChangeColor(self, nType) -> None:
    hSerialID = GetNtlSLGlobal().GetSobAvatar().GetSerialID()
    event: "SEventColorChange" = None
    event.eType = nType
    event.colorEdge.red = event.colorEdge.green = event.colorEdge.blue = 255
    event.colorBody.red = 208
    event.colorBody.green = 99
    event.colorBody.blue = 208
    event.colorAdd.red = 30
    event.colorAdd.green = 30
    event.colorAdd.blue = 30
    CNtlPLEventGenerator.AnimEventColorChange(hSerialID, event)

def OnChangeState(self, uiStateID) -> None:
    hSerialID = GetNtlSLGlobal().GetSobAvatar().GetSerialID()
    CNtlSLEventGenerator.SobStateTransition(hSerialID, uiStateID)

def OnTransform(self, uiTransformID) -> None:
    hSerialID = GetNtlSLGlobal().GetSobAvatar().GetSerialID()
    state: "sASPECTSTATE" = None
    state.sAspectStateBase.byAspectStateId = uiTransformID
    CNtlSLEventGenerator.SobTransform(hSerialID, state)

def OnStun(self, uiStunType) -> None:
    pActor = GetNtlSLGlobal().GetSobAvatar()

    # none (DBO_STUN_TYPE_INVALID) ends the stun, leaving the state undoes its look
    if uiStunType >= DBO_STUN_TYPE_COUNT:
        CNtlSLEventGenerator.SobStateTransition(pActor.GetSerialID(), NTL_FSMSID_IDLE)
        return

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pBeData.GetCtrlStuff().uExtra.sStun.byStunType = uiStunType

    CNtlSLEventGenerator.SobStateTransition(pActor.GetSerialID(), NTL_FSMSID_STUN)

def OnTargetMarking(self, bSelect) -> None:
    hSerialID = GetNtlSLGlobal().GetSobAvatar().GetSerialID()

    if bSelect:
        CNtlSLEventGenerator.SobTargetMarkSelect(hSerialID)
    else:
        CNtlSLEventGenerator.SobTargetMarkRelease(hSerialID)

def OnPushTest(self) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    vDestPos = pSobAvatar.GetPosition() - pSobAvatar.GetDirection() * 0.3

    CNtlSLEventGenerator.SobPushingNfy(pSobAvatar.GetSerialID(), BATTLE_ATTACK_RESULT_HIT, 99, vDestPos)

def OnTerrainDist(self, uiDist) -> None:
    GetNtlPLOptionManager().SetTerrainFar(uiDist)


def OnTerrainShadow(self, bEnable) -> None:
    GetNtlPLOptionManager().SetTerrainShadow(bEnable)

def OnWaterSpecular(self, bEnable) -> None:
    GetNtlPLOptionManager().SetWaterSpecular(bEnable)

def OnCharDist(self, uiDist) -> None:
    CNtlSobManager.SetOptionOutRange(uiDist)


def OnCharEdge(self, bEnable) -> None:
    if bEnable:
        CNtlPLCharacter.SetSkipEdge(False)
    else:
        CNtlPLCharacter.SetSkipEdge(True)

def OnCharGrayColor(self, bEnable) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # if(bEnable)
    # CNtlPLCharacter::SetSkipSimpleMaterial(TRUE);
    # else
    # CNtlPLCharacter::SetSkipSimpleMaterial(FALSE);


def OnLowEffect(self, bEnable) -> None:
    CNtlInstanceEffect.SetLowSpecEnable(bEnable)

def OnParticleRatio(self, uiRatio) -> None:
    fRatio = uiRatio/10.0

    CNtlInstanceEffect.SetLowSpecRatio(fRatio)

def OnMeshEffect(self, bEnable) -> None:
    CNtlInstanceEffect.SetRenderMeshSystem(bEnable)

def OnDecalEffect(self, bEnable) -> None:
    CNtlInstanceEffect.SetRenderDecalSystem(bEnable)
