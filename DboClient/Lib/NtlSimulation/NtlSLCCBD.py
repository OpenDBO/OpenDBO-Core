# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLCCBD.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLCCBD.cpp` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLCCBD import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlCCBD::Create")

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    if not pAvatarInfo:
        NTL_RETURN(False)

    Clear()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlCCBD::Destroy")

    Clear()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CNtlCCBD::HandleEvents")

    if msg.Id == g_EventBattleDungeonStateUpdate:
        pEvent = SNtlEventBattleDungeonStateUpdate(msg.pData)

        m_byStage = pEvent.byStage
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState(msg.pData)

        if pEvent.eWorldConcept != WORLD_PLAY_CCBD:
            NTL_RETURNVOID()

        if pEvent.uiState != WORLD_STATE_EXIT:
            NTL_RETURNVOID()

        Clear()

    NTL_RETURNVOID()

def Clear(self) -> None:
    m_byStage = 0
