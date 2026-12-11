# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AspectState_Kaioken.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AspectState_Kaioken.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AspectState_Kaioken import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from StatusTransformTable import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CAspectState(ASPECTSTATE_KAIOKEN, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwLastTransformEffect += dwTickDiff

    if m_dwLastTransformEffect >= NTL_EFFECT_APPLY_INTERVAL:
        pPlayer = m_pParent
        m_dwLastTransformEffect = 0

        fMultiplier = (pPlayer.GetTransformGrade() * pPlayer.GetTransformationTbldat().fLP_Consume_Rate) / 100.0

        fLp = pPlayer.GetMaxLP() * fMultiplier
        fEp = pPlayer.GetMaxEP() * fMultiplier

        pPlayer.UpdateCurLpEp(fLp, fEp, False, False)

        if pPlayer.ConsiderLPLow(10.0):  #check percent
            pPlayer.CancelTransformation()

    return True
