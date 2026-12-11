# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AspectState_PureMajin.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AspectState_PureMajin.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AspectState_PureMajin import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from StatusTransformTable import *  # noqa: F403 (it is fine)


def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CAspectState(ASPECTSTATE_PURE_MAJIN, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnEnter(self) -> None:
    m_pParent.ChangeModelData(DBO_PURE_MAJIN_MODEL_RESOURCE_NAME)

    CAspectState.OnEnter()

def OnExit(self) -> None:
    pParentPc = m_pParent

    if pParentPc.IsAdult():
        pParentPc.ChangeModelData(pParentPc.GetTbldat().szModel_Adult)
    else:
        pParentPc.ChangeModelData(pParentPc.GetTbldat().szModel_Child)

    CAspectState.OnExit()


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwLastTransformEffect += dwTickDiff

    if m_dwLastTransformEffect >= NTL_EFFECT_APPLY_INTERVAL:
        pPlayer = m_pParent
        m_dwLastTransformEffect = 0

        fMultiplier = pPlayer.GetTransformationTbldat().fEP_Consume_Rate / 100.0

        fEp = pPlayer.GetMaxEP() * fMultiplier

        pPlayer.UpdateCurEP(fEp, False, False)

        if pPlayer.ConsiderEPLow(10.0):  #check percent
            pPlayer.CancelTransformation()

    return True
