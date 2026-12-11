# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoStage.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoStage.cpp` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from TqsAlgoStage import *  # noqa: F403 (it is fine)
from TimeQuestControlFactory import *  # noqa: F403 (it is fine)
from TimeQuestScriptManager import *  # noqa: F403 (it is fine)


def __init__(self, byStageNumber, pOwner, controlID, lpszControlName):
    m_byStageNumber(byStageNumber),
def CTqsAlgoBase(pOwner, controlID, lpszControlName):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    if CreateVariableMap():
        CTimeQuestControlFactory factory(GetOwner())
        if not g_pTimeQuestScriptManager.AttachScript(self, factory, GetOwner().GetScriptID(), GetStageNumber()):
            ERR_LOG(LOG_SCRIPT, "FAIL : CTqsAlgoStage::OnEnter GetStageNumber %u GetScriptID %u\n", GetStageNumber(), GetOwner().GetScriptID())
            m_status = SYSTEMERROR
    else:
        ERR_LOG(LOG_SCRIPT, "false == CreateVariableMap()")
        m_status = SYSTEMERROR


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    nStatus = UpdateSubControlList(dwTickDiff, fMultiple)  #UPDATE CONDITION

    if nStatus != CHANGED:  #dont execute when condition is CHANGED (tmq failed)
        nStatus = UpdateSubControlQueue(dwTickDiff, fMultiple)  #UPDATE ACTTION

    return m_status
