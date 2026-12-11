# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_AllPlayerFaint.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_AllPlayerFaint.cpp` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_AllPlayerFaint import *  # noqa: F403 (it is fine)
from WPSNodeCondition_AllPlayerFaint import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CWpsAlgoCondition(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CWPSNodeCondition_AllPlayerFaint(pControlScriptNode)
    if pCond:
        m_bWpsFail = pCond.m_bWpsFail

        return True

    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return m_status
