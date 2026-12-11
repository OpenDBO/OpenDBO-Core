# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptTutorial.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptTutorial.cpp` (202 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from TimeQuestTable import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_bDisableMinimap(FALSE)
    ,m_pTLSystem(None)
,m_pConditionCheck(None)
    CNtlWorldConcept.GetInstance().SetHaveTutorialWorldConcept( True )

    m_pConditionCheck = NTL_NEW CDboTLConditionCheck
    if not m_pConditionCheck.Create():
        NtlLogFilePrint( "Creating TL conditon check failed" )
        NTL_DELETE( m_pConditionCheck )

def __del__(self):
    CNtlWorldConcept.GetInstance().SetHaveTutorialWorldConcept( False )

    NTL_DELETE( m_pConditionCheck )
    NTL_DELETE( m_pTLSystem )

def Update(self, fElapsedTime) -> None:
    CNtlWorldConceptController.Update( fElapsedTime )

    if m_pTLSystem:
        m_pTLSystem.Update( fElapsedTime )

    if m_pConditionCheck:
        m_pConditionCheck.Update( fElapsedTime )

def IsEnableAction(self, eAction) -> "RwBool":
    if eAction == E_ACTION_ATTACK:
        return Logic_CanAttack_in_Tutorial( ETL_ATTACK_TYPE_NORMAL_ATTACK )
    if eAction == E_ACTION_PICK_WORLD or eAction == E_ACTION_PICK_OBJECT:
        return CanMouseInput( ETL_MOUSE_INPUT_TYPE_MOVE )

    return True

def HandleEvents(self, pMsg) -> None:
    if m_pTLSystem:
        m_pTLSystem.HandleEvents( pMsg )

    if m_pConditionCheck:
        m_pConditionCheck.HandleEvents( pMsg )

    if pMsg.Id == g_EventTLDisableMinimap:
        m_bDisableMinimap = True

def BeforeLoadingDirect(self) -> None:
    pass  # TODO(snake): port the rest of this

def AfterLoadingDirect(self) -> None:
    pass  # TODO(snake): port the rest of this

def IsBeforeLoadingDirect(self) -> "RwBool":
    return False

def IsAfterLoadingDirect(self) -> "RwBool":
    return False

def CanMouseInput(self, byType) -> "RwBool":
    return m_pConditionCheck.CanMouseInput(byType)

def CanKeybaordInput(self, byType) -> "RwBool":
    return m_pConditionCheck.CanKeybaordInput(byType)

def CanAttack(self, byType) -> "RwBool":
    return m_pConditionCheck.CanAttack(byType)

def IsDisableMinimap(self) -> "RwBool":
    return m_bDisableMinimap

def IsStepSkipping(self) -> "RwBool":
    if m_pTLSystem:
        return m_pTLSystem.IsSkipping()

    return False

def SetTMQState(self, eState) -> None:
    # 서버 상태를 클라이언트 상태로 컨버트
    match eState:
        case TIMEQUEST_GAME_STATE_WAIT:
            m_byTMQState = WORLD_STATE_TMQ_WAIT
            break
        case TIMEQUEST_GAME_STATE_PREPARE:
            m_byTMQState = WORLD_STATE_TMQ_PREPARE
            break
        case TIMEQUEST_GAME_STATE_ARRIVE:
            m_byTMQState = WORLD_STATE_TMQ_ARRIVE
            break
        case TIMEQUEST_GAME_STATE_BEGIN:
            m_byTMQState = WORLD_STATE_TMQ_BEGIN
            break
        case TIMEQUEST_GAME_STATE_STAGE_READY:
            m_byTMQState = WORLD_STATE_TMQ_STAGE_READY
            break
        case TIMEQUEST_GAME_STATE_STAGE_START:
            m_byTMQState = WORLD_STATE_TMQ_STAGE_START
            break
        case TIMEQUEST_GAME_STATE_STAGE_FINISH:
            m_byTMQState = WORLD_STATE_TMQ_STAGE_FINISH
            break
        case TIMEQUEST_GAME_STATE_END:
            m_byTMQState = WORLD_STATE_TMQ_END
            break
        case TIMEQUEST_GAME_STATE_LEAVE:
            m_byTMQState = WORLD_STATE_TMQ_LEAVE
            break
        case TIMEQUEST_GAME_STATE_FAIL:
            m_byTMQState = WORLD_STATE_TMQ_FAIL
            break
        case TIMEQUEST_GAME_STATE_CLOSE:
            m_byTMQState = WORLD_STATE_TMQ_CLOSE
            break
        case _:
            DBO_FAIL("Can not treat server tmq state : " << eState)

    NotifyTMQStateUpdate()

def SetTMQState_from_Cleint(self, byState) -> None:
    m_byTMQState = byState

    NotifyTMQStateUpdate()

def NotifyTMQStateUpdate(self) -> None:
    CNtlSLEventGenerator.TMQCleintState(WORLD_PLAY_TUTORIAL, m_byTMQState)

    match m_byTMQState:
        case WORLD_STATE_TMQ_TERRAIN_READY:
            LoadScript()

            if m_pTLSystem:
                m_pTLSystem.Update( 0. )
        break

def NextStep(self) -> "VOID":
    if m_pTLSystem:
        m_pTLSystem.Skip()

def LoadScript(self) -> "VOID":
    NTL_DELETE( m_pTLSystem )

    m_pTLSystem = NTL_NEW CDboTLSystem
    if not m_pTLSystem.Create():
        NtlLogFilePrint( "Creating TL System failed" )
        NTL_DELETE( m_pTLSystem )
        return

    m_pTLSystem.SetActive( True )
