# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotState_DestMove.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotState_DestMove.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotState_DestMove import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CCharState(CHARSTATE_DESTMOVE, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    m_pParent.SetMoveDirection(NTL_MOVE_MOUSE_MOVEMENT)

    CCharState.OnEnter()

def OnExit(self) -> None:
    m_pParent.SetMoveDirection(NTL_MOVE_NONE)
    m_pParent.SetMoveFlag(NTL_MOVE_FLAG_INVALID)

    CCharState.OnExit()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CCharState.OnUpdate(dwTickDiff, fMultiple)

    m_pParent.UpdateMove(dwTickDiff, fMultiple)

    if m_pParent.IsPC():  # dont need to do following checks when player
        return 0

    if m_pParent.GetMoveFlag() == NTL_MOVE_FLAG_JUMP:  # dont do following checks while jumping because we might jump over out destination
        return 0

    if not m_pParent.IsMoveComplete():
        return 0

    if m_pParent.GetHaveSecondDestLoc():
        return 0

    if m_pParent.GetStateManager().ChangeCharState(CHARSTATE_STANDING, None, True):
        return 2

    return 0

def OnObjectMsg(self, pObjectMsg) -> "int":
    return 0

def CanTransition(self, stateID) -> "bool":
    return True

def CopyTo(self, pStateDetail) -> "int":
    pStateDetail.sCharStateDestMove.actionPatternIndex = BOTAP_MOVE
    m_pParent.GetDestLoc().CopyTo(pStateDetail.sCharStateDestMove.avDestLoc[0])
    pStateDetail.sCharStateDestMove.bHaveSecondDestLoc = m_pParent.GetHaveSecondDestLoc()
    pStateDetail.sCharStateDestMove.byDestLocCount = m_pParent.GetDestLocCount()
    pStateDetail.sCharStateDestMove.byMoveFlag = m_pParent.GetMoveFlag()
    m_pParent.GetSecondDestLoc().CopyTo(pStateDetail.sCharStateDestMove.vSecondDestLoc)
    return len(sCHARSTATE_DESTMOVE)

def CopyFrom(self, pStateDetail) -> None:
    m_pParent.SetMoveDirection(NTL_MOVE_MOUSE_MOVEMENT)
    m_pParent.SetMoveFlag(pStateDetail.sCharStateDestMove.byMoveFlag)
    m_pParent.SetHaveSecondDestLoc(pStateDetail.sCharStateDestMove.bHaveSecondDestLoc)
    m_pParent.SetSecondDestLoc(pStateDetail.sCharStateDestMove.vSecondDestLoc)
    m_pParent.SetMultipleDestLoc(pStateDetail.sCharStateDestMove.byDestLocCount, pStateDetail.sCharStateDestMove.avDestLoc)
