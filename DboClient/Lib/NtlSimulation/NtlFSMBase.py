# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMBase.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMBase.cpp` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMBase import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)

def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlFSM::Destroy" )

    pState: "CNtlFSMStateBase" = None
    it: "MapState.iterator" = None

    for it in range(m_mapState.begin(), m_mapState.end()):
        pState = (*it).second
        pState.Destroy()

        NTL_DELETE( pState )

    m_mapState.clear()

    NTL_RETURNVOID()

def Find(self, uiNewStateId) -> "CNtlFSMStateBase":
    it: "MapState.iterator" = None

    it = m_mapState.find(uiNewStateId)
    if it == m_mapState.end():
        return None
    return (*it).second


def Register(self, pState) -> "RwBool":
    if Find(pState.GetStateId()):
        NTL_ASSERTFAIL("the state name exists always to FSM")
        return False

    m_mapState[pState.GetStateId()] = pState

    return True

def CreateState(self, pActor, uiNewStateId) -> "CNtlFSMStateBase":
    NTL_FUNCTION("CNtlFSMBase::CreateState" )

    pNewState = Find(uiNewStateId)
    NTL_ASSERTE(pNewState)

    pNewState = CREATE_FSMSTATE_FACTORY(pNewState)
    pNewState.SetActor(pActor)

    pActor.NotifyStateEnter(pNewState.GetStateId())

    NTL_RETURN(pNewState)

def Transition(self, pActor, pOldState, uiNewStateId) -> "CNtlFSMStateBase":
    NTL_FUNCTION("CNtlFSMBase::Transition" )

    NTL_PRE(pOldState)
    pOldState.SetNextStateId(uiNewStateId)
    pOldState.Exit()
    pActor.NotifyStateExit(pOldState.GetStateId(),uiNewStateId)
    DELETE_FSMSTATE_FACTORY(pOldState)

    pNewState = Find(uiNewStateId)
    #NTL_ASSERTE(pNewState);

    if not pNewState or uiNewStateId == NTL_FSMSID_INVALID:  # Go to IDLE if you do not have state
        pNewState = Find(NTL_FSMSID_IDLE)

    pNewState = CREATE_FSMSTATE_FACTORY(pNewState)
    pNewState.SetActor(pActor)
    pNewState.Enter()
    pActor.NotifyStateEnter(pNewState.GetStateId())

    NTL_RETURN(pNewState)
