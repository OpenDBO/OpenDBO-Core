# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_Drunk.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_Drunk.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_Drunk import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_DRUNK, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    if m_pParent.IsInitialized():
        if m_pParent.GetCharStateID() == CHARSTATE_HTB:
            m_pParent.SendCharStateStanding()

        m_pParent.ChangeAttackProgress(False)
        m_pParent.SetFightMode(False)

        if m_pParent.IsPC():
            (m_pParent).SetAttackTarget(INVALID_HOBJECT)

        if m_pParent.IsSleeping() == False:
            m_pParent.GetStateManager().AddConditionState(CHARCOND_AFTEREFFECT, None, True)
