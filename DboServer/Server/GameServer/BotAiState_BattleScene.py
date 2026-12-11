# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState_BattleScene.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiState_BattleScene.cpp` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiState_BattleScene import *  # noqa: F403 (it is fine)
from PlayScriptManager import *  # noqa: F403 (it is fine)
from PlayScriptControlFactoy import *  # noqa: F403 (it is fine)

def __init__(self, pBot, tblidxBattleScript, dwBSFlowNodeIndex):
    super().__init__()  # was a C++ initializer list: CBotAiState(pBot, BOTCONTROL_BATTLESCENE, "BOTCONTROL_BATTLESCENE")
    m_tblidxBattleScript = tblidxBattleScript
    m_dwBSFlowNodeIndex = dwBSFlowNodeIndex

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    pControlScript = g_pPlayScriptManager.FindScript(m_tblidxBattleScript)
    if pControlScript == None:
        ERR_LOG(LOG_BOTAI, "can not find battle scene script. script[%u]", m_tblidxBattleScript)
        m_status = FAILED
        return

    pFlow = pControlScript.GetScriptNode(m_dwBSFlowNodeIndex)
    if pFlow == None:
        ERR_LOG(LOG_BOTAI, "can not find 'bs flow' script node. script[%u] node index[%u]", m_tblidxBattleScript, m_dwBSFlowNodeIndex)
        m_status = FAILED
        return

    CPlayScriptControlFactoy factory(GetBot())

    if pFlow.AttachScript(self, factory, False) == False:
        ERR_LOG(LOG_BOTAI, "could not attach script")
        m_status = FAILED


def OnContinue(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnPause(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_status = CComplexState.OnUpdate(dwTickDiff, fMultiple)
    return m_status
