# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMCharControllerUtil.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMCharControllerUtil.cpp` (136 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMCharController import *  # noqa: F403 (it is fine)

#shared
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

#core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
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
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlClock import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

NTL_FSM_ATTACKBEGIN_SEARCH_TIME = 0.03
NTL_FSM_ATTACKEND_SEARCH_TIME = 1.0

def __init__(self):
    m_bAttackBegin = False
    m_fBeginAndEndTime = 0.0
    m_hTargetSerialId = INVALID_SERIAL_ID
    m_byAvatarControlId = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetTargetSerialId(self, hTargetSerialId) -> None:
    if m_hTargetSerialId != hTargetSerialId:
        m_bAttackBegin = False
        API_GetSLPacketGenerator().SendCharAttackEnd(m_byAvatarControlId, GetNtlSLGlobal().GetSobAvatar().GetServerSyncAvatarType())

    m_hTargetSerialId = hTargetSerialId

#//////////////////////////////////////////////////////////////////////////
#  des : attack range를 검사하여 attack begin or end packet을 보낸다.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : delta time.
#//////////////////////////////////////////////////////////////////////////

def Update(self, pActor, fElapsed) -> None:
    # 서버로 attack end protocol을 보낸다.
    if m_hTargetSerialId == INVALID_SERIAL_ID:
        if m_bAttackBegin:
            m_bAttackBegin = False
            API_GetSLPacketGenerator().SendCharAttackEnd(m_byAvatarControlId, pActor.GetServerSyncAvatarType())

        return

    m_fBeginAndEndTime += fElapsed
    if m_bAttackBegin:
        if m_fBeginAndEndTime < NTL_FSM_ATTACKEND_SEARCH_TIME:
            return
    else:
        if m_fBeginAndEndTime < NTL_FSM_ATTACKBEGIN_SEARCH_TIME:
            return

    if not GetNtlWorldConcept().IsEnemyTargetFromAvatarActor(pActor, m_hTargetSerialId):
        if m_bAttackBegin:
            API_GetSLPacketGenerator().SendCharAttackEnd(m_byAvatarControlId, pActor.GetServerSyncAvatarType())
            m_bAttackBegin = False

        return

    pSobObj = GetNtlSobManager().GetSobObject(m_hTargetSerialId)
    if pSobObj == None:
        API_GetSLPacketGenerator().SendCharAttackEnd(m_byAvatarControlId, pActor.GetServerSyncAvatarType())
        m_hTargetSerialId = INVALID_SERIAL_ID
        m_bAttackBegin = False
    else:
        vSub = pSobObj.GetPosition() - pActor.GetPosition()
        vSub.y = 0.0
        fSubDist = RwV3dLength(vSub)

        if m_bAttackBegin:
            if fSubDist > Logic_GetAttackRange(pActor, m_hTargetSerialId) * 1.3 or not pActor.IsFightingMode():
                m_bAttackBegin = False
                API_GetSLPacketGenerator().SendCharAttackEnd(m_byAvatarControlId, pActor.GetServerSyncAvatarType())
        else:
            pTarActor = CNtlSobActor( pSobObj )
            if pActor.IsFightingMode() and (fSubDist - 0.1) <= Logic_GetAttackRange(pActor, m_hTargetSerialId) and not pTarActor.IsDie():
                m_bAttackBegin = True
                API_GetSLPacketGenerator().SendCharAttackBegin(m_byAvatarControlId, pActor.GetServerSyncAvatarType())

    m_fBeginAndEndTime = 0.0
