# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_SendAISEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_SendAISEvent.cpp` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SendAISEvent import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendAISEvent import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_SendAISEvent(pControlScriptNode)
    if pAction:
        m_eObjType = pAction.m_eObjType
        m_targetTblidx = pAction.m_targetTblidx
        m_eventID = pAction.m_eventID

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_SendAISEvent", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return m_status
