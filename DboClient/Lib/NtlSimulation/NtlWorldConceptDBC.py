# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptDBC.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptDBC.cpp` (253 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptDBC import *  # noqa: F403 (it is fine)

from NtlSlApi import *  # noqa: F403 (it is fine)
from NtlSlLogic import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPlWorldEntity import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

from TableContainer import *  # noqa: F403 (it is fine)
from DragonBallTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from NtlDragonBall import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from ntlSobTriggerObject import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)

TIME_NIGHT = 3.0
TIME_ALTAR_EFFECT = 2.0
TIME_SPAWN_DRAGON = 2.0
TIME_NARRATION = 5.0
TIME_DESTROY_DRAGON = 4.5
TIME_DESTROY_DB = 2.0

def __init__(self):
    m_uiAltarID = None
    m_eDragonBallKind = DRAGON_BALL_TYPE_NONE
    m_uiRemainTime = 0
    m_bMyDragon = False
    m_bUpdateRemainTime = False
    m_hBGMHandle = INVALID_SOUND_HANDLE

def __del__(self):
    if m_hBGMHandle != INVALID_SOUND_HANDLE:
        GetSoundManager().Stop(m_hBGMHandle)

def IsEnableAction(self, eAction) -> "RwBool":
    match eAction:
        case E_ACTION_MOVE:
            case E_ACTION_PICK_WORLD:
                case E_ACTION_PICK_OBJECT:
                    case E_ACTION_TARGETTING:
                        case E_ACTION_ATTACK:
                            case E_ACTION_CHANGE_HEADING:
                                case E_ACTION_CAMERA_CONTROL:
                                    case E_ACTION_CHARGING:
                                        case E_ACTION_LOOTING:
                                            return False

    return False

def Update(self, fElapsedTime) -> None:
    m_fStateTime += fElapsedTime

    if m_bUpdateRemainTime:
        uiElapsedTime = (fElapsedTime * 1000.0)
        if m_uiRemainTime - uiElapsedTime > 0:
            m_uiRemainTime -= uiElapsedTime
        else:
            m_uiRemainTime = 0
            m_bUpdateRemainTime = False

    match m_iWorldState:
        case WORLD_STATE_ENTER:
            case WORLD_STATE_IDLE:
                break
        case WORLD_DBC_ALTAR_UI:
            break
        case WORLD_DBC_NIGHT_ON:
            if m_fStateTime >= TIME_NIGHT:
                ChangeState(WORLD_DBC_ALTAR_EFFECT)
        break
        case WORLD_DBC_ALTAR_EFFECT:
            if m_fStateTime >= TIME_ALTAR_EFFECT:
                ChangeState(WORLD_DBC_SPAWN_DRAGON)
        break
        case WORLD_DBC_SPAWN_DRAGON:  # 용신이 완전히 등장했을때
            if m_fStateTime >= TIME_SPAWN_DRAGON:
                ChangeState(WORLD_DBC_NARRATION_START)
        break
        case WORLD_DBC_NARRATION_START:
            if m_fStateTime >= TIME_NARRATION:
                # 나레이션을 끈다.
                CNtlSLEventGenerator.DBCNarration("", L"", SNtlEventDBCNarration.DBC_NARRATION_END_ATONCE)
                ChangeState(WORLD_DBC_REWARD_UI)
        break
        case WORLD_DBC_REWARD_UI:
            break
        case WORLD_DBC_NARRATION_END:
            if m_fStateTime >= TIME_NARRATION:
                # 나레이션을 끈다.
                CNtlSLEventGenerator.DBCNarration("", L"", SNtlEventDBCNarration.DBC_NARRATION_END_ATONCE)
                ChangeState(WORLD_DBC_DESTROY_DRAGON)
        break
        case WORLD_DBC_DESTROY_DRAGON:
            if m_fStateTime >= TIME_DESTROY_DRAGON:
                ChangeState(WORLD_DBC_DESTROY_DB)
        break
        case WORLD_DBC_DESTROY_DB:
            if m_fStateTime >= TIME_DESTROY_DB:
                ChangeState(WORLD_DBC_NIGHT_OFF)
        break
        case WORLD_DBC_NIGHT_OFF:
            if m_fStateTime >= TIME_NIGHT:
                ChangeState(WORLD_STATE_EXIT)
        break
        case WORLD_STATE_EXIT:
            CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_DRAGONBALL)
        ChangeState(WORLD_STATE_NONE)
        break



def ChangeState(self, iState) -> None:
    CNtlWorldConceptController.ChangeState(iState)

    match iState:
        case WORLD_DBC_NIGHT_ON:
            # 용신 등장시의 배경음악 재생
            pSobAltar = GetNtlSobManager().GetSobObject(GetAltarSerialID())
            vPos = pSobAltar.GetPosition()
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC
            tSoundParam.pcFileName = GSD_JINGLE_DRAGON
            tSoundParam.fXPos = vPos.x
            tSoundParam.fYPos = vPos.y
            tSoundParam.fZPos = vPos.z
            tSoundParam.bLoop = True

            GetSoundManager().Play(tSoundParam)
            m_hBGMHandle = tSoundParam.hHandle

        CNtlPLGlobal.m_fLensFlareForDNRatio = 3.0
        break
        case WORLD_DBC_SPAWN_DRAGON:
            break
        case WORLD_DBC_NARRATION_START:
            pData = API_GetTableContainer().GetDragonBallTable().GetDBTbldat(m_eDragonBallKind)
            if pData:
                # 일러스트
                strIllust = ""
                pDragonTable = API_GetTableContainer().GetNpcTable().FindData(pData.dragonNPCTblidx)
                if pDragonTable:
                    strIllust = pDragonTable.szILLust
                    strIllust += "_0"
                strDialog = API_GetTableContainer().GetTextAllTable().GetDragonTbl().GetText(pData.startDialog)
                CNtlSLEventGenerator.DBCNarration(strIllust.c_str(),strDialog.c_str(), SNtlEventDBCNarration.DBC_NARRATION_START)
        break
        case WORLD_DBC_REWARD_UI:
            break
        case WORLD_DBC_DESTROY_DB:
            CNtlSLEventGenerator.DBCScatter()  #/< 드래곤볼 흩어지는 연출을 카메라 연출을 위해 매니저에게 알려준다.
        break
        case WORLD_DBC_NARRATION_END:
            pData = API_GetTableContainer().GetDragonBallTable().GetDBTbldat(m_eDragonBallKind)
            if pData:
                # 일러스트
                strIllust = ""
                pDragonTable = API_GetTableContainer().GetNpcTable().FindData(pData.dragonNPCTblidx)
                if pDragonTable:
                    strIllust = pDragonTable.szILLust
                    strIllust += "_0"
                strDialog = API_GetTableContainer().GetTextAllTable().GetDragonTbl().GetText(pData.endDialog)
                CNtlSLEventGenerator.DBCNarration(strIllust.c_str(),strDialog.c_str(), SNtlEventDBCNarration.DBC_NARRATION_START)
        break
        case WORLD_DBC_NIGHT_OFF:
            CNtlPLGlobal.m_fLensFlareForDNRatio = 1.0
        GetSoundManager().Stop(m_hBGMHandle)
        m_hBGMHandle = INVALID_SOUND_HANDLE
        break

def ResetRemainTime(self) -> None:
    # 서버와의 시간 씽크를 위해서 약간의 오프셋값을 준다. (정확하게 맞추는것은 불가능하다)
    m_uiRemainTime = DBO_MAX_TIMER_DB_UI_OK - 2000
    m_bUpdateRemainTime = True

def AddDragonBall(self, pItem) -> None:
    m_listDragonBall.push_back(pItem)

def RemoveDragonBall(self, pItem) -> None:
    m_listDragonBall.remove(pItem)

def GetReaminTime(self) -> "RwUInt32":
    m_uiRemainTime = max(0, m_uiRemainTime)

    return m_uiRemainTime
