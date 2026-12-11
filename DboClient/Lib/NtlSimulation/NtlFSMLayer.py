# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMLayer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMLayer.cpp` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlFSMAgent import *  # noqa: F403 (it is fine)
from NtlFSMBase import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pActor = None
    m_pAgent = None
    m_pFSM = None
    m_pState = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Destroy(self) -> None:
    if m_pState:
        DELETE_FSMSTATE_FACTORY(m_pState)
        m_pState = None

    if m_pAgent:
        m_pAgent.Destroy()

        NTL_DELETE( m_pAgent )

def Update(self, fElapsed) -> None:
    #
    if m_pState:
        m_pState.Update(fElapsed)
        if m_pState.IsFinish():
            # state the next state
            uiCurrStateId = m_pState.GetStateId()
            uiNextStateId = m_pState.GetNextStateId()
            if m_pState.GetNextStateId() == NTL_FSMSID_INVALID:
                uiNextStateId = m_pAgent.AcquireNextState(uiCurrStateId)
            #	DBO_WARNING_MESSAGE("uiCurrStateId: " << uiCurrStateId << " uiNextStateId: " << uiNextStateId);
            m_pState = m_pFSM.Transition(m_pActor, m_pState, uiNextStateId)
            NotifyUpdateChangeState(uiCurrStateId, uiNextStateId)
            m_pAgent.EventProc()

    m_pAgent.Update(fElapsed)
    uiNextStateId = m_pAgent.GetNextStateId()
    if uiNextStateId != NTL_FSMSID_INVALID:
        m_pAgent.SetNextStateClear()

        uiCurrStateId = NTL_FSMSID_INVALID
        if m_pState:
            uiCurrStateId = m_pState.GetStateId()
        m_pState = m_pFSM.Transition(m_pActor, m_pState, uiNextStateId)
        NotifyUpdateChangeState(uiCurrStateId, uiNextStateId)
        m_pAgent.EventProc()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMLayer::HandleEvents")

    uiRes = NTL_FSM_EVENTRES_PASS
    uiNotifyParam1 = 0
    uiNotifyParam2 = 0

    # agent의 event 처리.
    uiRes = m_pAgent.HandleEvents(pMsg)
    if uiRes == NTL_FSM_EVENTRES_BLOCK:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif uiRes == NTL_FSM_EVENTRES_CHANGE_STATE:
        if m_pState == None:
            uiNextStateId = m_pAgent.GetNextStateId()
            m_pAgent.SetNextStateClear()
            m_pState = m_pFSM.CreateState(m_pActor, uiNextStateId)
            m_pState.HandleEvents(pMsg)
            m_pState.Enter()
        else:
            # 다음 상태를 state 자신은 모르는 경우. agent한테 물어본다.
            uiCurrStateId = m_pState.GetStateId()
            uiNextStateId = m_pAgent.GetNextStateId()

            m_pState = m_pFSM.Transition(m_pActor, m_pState, uiNextStateId)

            # event notify param setting
            uiNotifyParam1 = uiCurrStateId
            uiNotifyParam2 = m_pState.GetStateId()

            # event notify
            NotifyEvents(pMsg, uiRes, uiNotifyParam1, uiNotifyParam2)

            m_pAgent.SetNextStateClear()
    else:
        # state의 event 처리.
        if m_pState:
            uiRes = m_pState.HandleEvents(pMsg)

            # 다음 상태를 state 자신은 모르는 경우. agent한테 물어본다.
            uiCurrStateId = m_pState.GetStateId()
            uiNextStateId = m_pState.GetNextStateId()

            if uiRes == NTL_FSM_EVENTRES_CHANGE_STATE:
                if m_pState.GetNextStateId() == NTL_FSMSID_INVALID:
                    uiNextStateId = m_pAgent.AcquireNextState(uiCurrStateId)

                m_pState = m_pFSM.Transition(m_pActor, m_pState, uiNextStateId)

            # event notify param setting
            uiNotifyParam1 = uiCurrStateId
            uiNotifyParam2 = uiNextStateId

            # event notify
            NotifyEvents(pMsg, uiRes, uiNotifyParam1, uiNotifyParam2)


    NTL_RETURN(uiRes)

def Dump(self, dump) -> None:
    dump << "\n"
    dump.Dump()

    dump << "=== fsm dump(begin) ===" << "\n"
    dump.Dump()

    m_pAgent.Dump(dump)
    if m_pState:
        m_pState.Dump(dump)

    dump << "\n"
    dump.Dump()

    dump << "=== fsm dump(end) ===" << "\n"
    dump.Dump()

def NotifyUpdateChangeState(self, uiOldStateId, uiNextStateId) -> None:
    m_pAgent.NotifyUpdateChangeState(uiOldStateId, uiNextStateId)

def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None:
    m_pAgent.NotifyEvents(pMsg, uiEventResult, uiParam1, uiParam2)
