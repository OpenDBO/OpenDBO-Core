# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsScriptAlgoCondition_CCBD_pattern.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsScriptAlgoCondition_CCBD_pattern.cpp` (165 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsScriptAlgoCondition_CCBD_pattern import *  # noqa: F403 (it is fine)
from WpsNodeCondition_CCBD_pattern import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from WpsAlgoStage import *  # noqa: F403 (it is fine)
from WorldPlayScriptManager import *  # noqa: F403 (it is fine)
from WorldPlayControlFactory import *  # noqa: F403 (it is fine)
from NtlCCBD import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CWpsAlgoCondition(pObject, arg1, arg2):
        m_scriptnodeID = INVALID_DWORD
        m_dwTimeLimit = INVALID_DWORD


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CWpsNodeCondition_CCBD_pattern(pControlScriptNode)
    if pCond:
        m_byIndex = pCond.m_byIndex
        m_titleIdx = pCond.m_titleIdx
        m_subTitleIdx = pCond.m_subTitleIdx
        m_bUseTimeLimit = pCond.m_bUseTimeLimit

        m_scriptnodeID = pCond.GetNodeIndex()

        m_bPacketSent = False
        m_bTimeLimitStarted = False
        m_bStartTimeLimit = False
        m_dwTimeLimitBeginTime = 10000

        if m_bUseTimeLimit:
            m_dwTimeLimit = CCBD_TIME_LIMIT_IN_MS  # 4 minutes

        pStage = CWpsAlgoStage(m_pParent)
        if pStage:
            pStage.AddCCBDPattern(m_byIndex, self)
        else:
            print("GetOwner()->GetController()->GetCurrentStage() == NULL \n")

        return True

    return False

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #Dont execute the shit here because this function must be called from "CCBD exec pattern"
    return m_status


def Update(self, dwTickDiff, fMultiple) -> "int":
    #executed inside "CCBD exec pattern"

    if m_bStartTimeLimit == False and m_bUseTimeLimit:
        m_dwTimeLimitBeginTime = UnsignedSafeDecrease<DWORD>(m_dwTimeLimitBeginTime, dwTickDiff)
        if m_dwTimeLimitBeginTime == 0:
            m_bStartTimeLimit = True

    if m_bTimeLimitStarted:
        m_dwTimeLimit = UnsignedSafeDecrease<DWORD>(m_dwTimeLimit, dwTickDiff)

    if m_bPacketSent == False:
        m_bPacketSent = True
        #	NTL_PRINT(PRINT_APP, "CWpsScriptAlgoCondition_CCBD_pattern::Update() %u, m_titleIdx %u, m_byIndex %u\n", GetOwner()->GetCCBDStage(), m_titleIdx, m_byIndex);
        CNtlPacket packet(len(sGU_BATTLE_DUNGEON_STATE_UPATE_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_BATTLE_DUNGEON_STATE_UPATE_NFY
        res.subTitleTblidx = m_subTitleIdx
        res.titleTblidx = m_titleIdx
        res.byStage = GetOwner().GetCCBDStage()

        if m_bStartTimeLimit:
            res.dwLimitTime = m_dwTimeLimit

        GetOwner().GetWorld().Broadcast(packet)

    if m_bStartTimeLimit and m_bTimeLimitStarted == False:
        CNtlPacket packet2(len(sGU_BATTLE_DUNGEON_LIMIT_TIME_START_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_BATTLE_DUNGEON_LIMIT_TIME_START_NFY
        res2.dwLimitTime = m_dwTimeLimit / 1000  #show in seconds
        GetOwner().GetWorld().Broadcast(packet2)

        m_bTimeLimitStarted = True
        GetOwner().SetCCBDTimeLimit(True)

    status = UpdateSubControlList(dwTickDiff, fMultiple)  #Update CONDITIONS. returns completed if EMPTY

    if status == COMPLETED:
        m_status = UpdateSubControlQueue(dwTickDiff, fMultiple)  #update actions

        if m_status == COMPLETED:  #if finish pattern then re-attach
            pPlayScript = g_pWorldPlayScriptManager.GetWorldPlayScriptNode(GetOwner().GetScriptID(), m_scriptnodeID)
            if pPlayScript == None:
                ERR_LOG(LOG_BOTAI, "can not find 'CWpsScriptAlgoCondition_CCBD_pattern'. script[%u] node index[%u]", GetOwner().GetScriptID(), m_scriptnodeID)
                m_status = FAILED
                return m_status

            if pPlayScript.GetID() != WPS_NODE_CONDITION_CCBD_PATTERN:
                ERR_LOG(LOG_BOTAI, "CControlScriptNode is not 'WPS_NODE_CONDITION_CCBD_PATTERN'. script[%u] node index[%u]", GetOwner().GetScriptID(), m_scriptnodeID)
                m_status = FAILED
                return m_status

            #	ERR_LOG(LOG_GENERAL, "Script %u RESTART WHILE m_scriptnodeID %u", GetOwner()->GetScriptID(), m_scriptnodeID);
            #	printf("Script %u RESET 'CCBD PATTERN' m_scriptnodeID %u\n", GetOwner()->GetScriptID(), m_scriptnodeID);

            pNewPattern = CWpsScriptAlgoCondition_CCBD_pattern(GetOwner())
            pNewPattern.SetParent(GetOwner().GetController().GetCurrentStage())

            CWorldPlayControlFactory factory(GetOwner())
            if not pPlayScript.AttachScript(pNewPattern, factory, True):
                ERR_LOG(LOG_BOTAI, "could not attach script. script[%u] node index[%u]", GetOwner().GetScriptID(), m_scriptnodeID)
                m_status = FAILED
        elif GetOwner().GetCCBDTimeLimit() and m_status == ACTIVATED:
            if m_dwTimeLimit == 0:  # CCBD failed.
                CNtlPacket packet3(len(sGU_BATTLE_DUNGEON_FAIL_NFY))
                res3 = packet3.GetPacketData()
                res3.wOpCode = GU_BATTLE_DUNGEON_FAIL_NFY
                GetOwner().GetWorld().Broadcast(packet3)

                GetOwner().SetCCBDFail(True)  #block further ccbd process & tp out in 10 seconds

    return m_status
