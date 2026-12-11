# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_WpsFail.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_WpsFail.cpp` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_WpsFail import *  # noqa: F403 (it is fine)

def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this



def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    GetOwner().GetController().ChangeControlStage_Failed()
    m_status = CHANGED
    return CHANGED
