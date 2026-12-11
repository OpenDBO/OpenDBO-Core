# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsAlgoStageFailed.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsAlgoStageFailed.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsAlgoStageFailed import *  # noqa: F403 (it is fine)
from WorldPlayControlFactory import *  # noqa: F403 (it is fine)
from WorldPlayScriptManager import *  # noqa: F403 (it is fine)


def __init__(self, pOwner):
    def CScriptAlgoStage(arg0, pOwner, arg2, arg3):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    #printf("CWpsAlgoStageFailed::OnEnter GetStageNumber %u GetScriptID %u\n", GetStageNumber(), GetOwner()->GetScriptID());

    if CreateVariableMap():
        CWorldPlayControlFactory factory(GetOwner())
        if not g_pWorldPlayScriptManager.AttachScript(self, factory, GetOwner().GetScriptID(), GetStageNumber()):
            m_status = SYSTEMERROR
    else:
        ERR_LOG(LOG_SCRIPT, "false == CreateVariableMap()")
        m_status = SYSTEMERROR


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    nStatus = UpdateSubControlList(dwTickDiff, fMultiple)
    nStatus = UpdateSubControlQueue(dwTickDiff, fMultiple)

    if nStatus == COMPLETED or nStatus == SYSTEMERROR:  #end script
        m_status = COMPLETED
        #	NTL_PRINT(PRINT_APP, "Stage-Failed status %u", nStatus);

        GetOwner().QuestFailed()
        GetOwner().Stop()

    return m_status
