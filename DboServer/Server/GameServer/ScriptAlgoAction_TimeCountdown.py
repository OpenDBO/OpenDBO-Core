# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_TimeCountdown.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_TimeCountdown.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_TimeCountdown import *  # noqa: F403 (it is fine)
from WPSNodeAction_TimeCountdown import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_TimeCountdown(pControlScriptNode)
    if pAction:
        m_bCountdown = pAction.m_bCountdown

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_TimeCountdown", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_status = COMPLETED
    return m_status
