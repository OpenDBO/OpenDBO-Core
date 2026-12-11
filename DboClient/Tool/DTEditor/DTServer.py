# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DTServer.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DTServer.cpp` (158 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from DirectApp import *  # noqa: F403 (it is fine)
from DTServer import *  # noqa: F403 (it is fine)

# shared
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketUG import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

# tool
from DTEditorGlobal import *  # noqa: F403 (it is fine)

CDTServer* CDTServer.m_pInstace = None

def __init__(self):
    m_pInstace = self
    m_uiTargetSerialId = INVALID_SERIAL_ID

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CDTServer":
    return m_pInstace

def PacketProcTargetSelect(self, pPacket) -> None:
    pCharTargetSelect = pPacket
    m_uiTargetSerialId = pCharTargetSelect.hTarget

def PacketProcHTBReq(self, pPacket) -> None:
    # 상태를 업데이트 한다.

    pCharHTBSkillReq = pPacket

    RwV3d vLoc, vDir

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    vLoc = pSobAvatar.GetPosition()
    vDir = pSobAvatar.GetDirection()

    pHTBSetTblData = GetActiveHTBTableData()

    sCharState: "sCHARSTATE" = None

    sCharState.sCharStateBase.byStateID = CHARSTATE_HTB
    sCharState.sCharStateBase.vCurLoc.x = vLoc.x
    sCharState.sCharStateBase.vCurLoc.y = vLoc.y
    sCharState.sCharStateBase.vCurLoc.z = vLoc.z
    sCharState.sCharStateBase.vCurDir.x = vDir.x
    sCharState.sCharStateBase.vCurDir.y = vDir.y
    sCharState.sCharStateBase.vCurDir.z = vDir.z
    sCharState.sCharStateBase.dwConditionFlag = 0

    sCharState.sCharStateDetail.sCharStateHTB.hTarget = pCharHTBSkillReq.hTarget
    sCharState.sCharStateDetail.sCharStateHTB.byStepCount = pHTBSetTblData.bySetCount
    sCharState.sCharStateDetail.sCharStateHTB.byCurStep = 0
    sCharState.sCharStateDetail.sCharStateHTB.byResultCount = 0
    sCharState.sCharStateDetail.sCharStateHTB.HTBId = pHTBSetTblData.tblidx

    byResultCount = 0
    for i in range(0, pHTBSetTblData.bySetCount):
        if pHTBSetTblData.aHTBAction[i].skillTblidx != INVALID_TBLIDX:
            sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].byStep = i
            sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.byAttackResult = BATTLE_ATTACK_RESULT_HIT
            sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.effectResult[0].fResultValue = 1
            sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.effectResult[1].fResultValue = 1
            sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.vShift.x = 0.0
            sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.vShift.y = 0.0
            sCharState.sCharStateDetail.sCharStateHTB.aHTBSkillResult[byResultCount].sSkillResult.vShift.z = 1.0

            sCharState.sCharStateDetail.sCharStateHTB.byResultCount += 1
            byResultCount += 1

    CNtlSLEventGenerator.SobServerUpdateState(pSobAvatar.GetSerialID(), sCharState)


    # sansbag...
    pSobObj = GetNtlSobManager().GetSobObject(pCharHTBSkillReq.hTarget)
    vLoc = pSobObj.GetPosition()
    vDir = pSobObj.GetDirection()

    sCharState.sCharStateBase.byStateID = CHARSTATE_SANDBAG
    sCharState.sCharStateBase.vCurLoc.x = vLoc.x
    sCharState.sCharStateBase.vCurLoc.y = vLoc.y
    sCharState.sCharStateBase.vCurLoc.z = vLoc.z
    sCharState.sCharStateBase.vCurDir.x = vDir.x
    sCharState.sCharStateBase.vCurDir.y = vDir.y
    sCharState.sCharStateBase.vCurDir.z = vDir.z

    CNtlSLEventGenerator.SobServerUpdateState(pSobObj.GetSerialID(), sCharState)

def Update(self, fElapsed) -> None:
    it: "ListPacket.iterator" = None
    for it in range(m_listPacket.begin(), m_listPacket.end()):
        PacketProc((*it).nSize, (*it).chData)
        del (*it)

    m_listPacket.clear()


def PacketProc(self, iDataLen, pPacket) -> None:
    pHeader = pPacket
    wOpCode = pHeader.wOpCode

    match wOpCode:
        case UG_CHAR_TARGET_SELECT:
            PacketProcTargetSelect(pPacket)
        break
        case UG_HTB_START_REQ:
            PacketProcHTBReq(pPacket)
        break


def PushPacket(self, iDataLen, pPacket) -> None:
    pPacketData = SPacketData
    pPacketData.nSize = iDataLen
    memcpy(pPacketData.chData, pPacket, iDataLen)

    m_listPacket.push_back(pPacketData)

def DTServerPacketProc(iDataLen, pData) -> "bool":
    CDTServer.GetInstance().PushPacket(iDataLen, pData)

    return True
