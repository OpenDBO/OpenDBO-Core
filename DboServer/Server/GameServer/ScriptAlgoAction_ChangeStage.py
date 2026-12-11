# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_ChangeStage.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_ChangeStage.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ChangeStage import *  # noqa: F403 (it is fine)
from WPSNodeAction_ChangeStage import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_ChangeStage(pControlScriptNode)
    if pAction:
        m_byNextStage = pAction.m_byNextStage

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_ChangeStage", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return m_status
