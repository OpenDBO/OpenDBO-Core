# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_Case.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_Case.cpp` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Case import *  # noqa: F403 (it is fine)
from WPSNodeAction_Case import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_Case(pControlScriptNode)
    if pAction:
        m_nCompareValue = pAction.m_nCompareValue

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_Case", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_status = UpdateSubControlQueue(dwTickDiff, fMultiple)  #UPDATE ACTIONS
    #printf("update case %u \n", m_nCompareValue);
    return m_status
