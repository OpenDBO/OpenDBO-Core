# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_EventHandler.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_EventHandler.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_EventHandler import *  # noqa: F403 (it is fine)
from WPSNodeAction_EventHandler import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_EventHandler(pControlScriptNode)
    if pAction:
        m_eEventType = pAction.m_eEventType
        m_tblidx = pAction.m_tblidx

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_EventHandler", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return m_status
