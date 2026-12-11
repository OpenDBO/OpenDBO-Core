# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_RegisterCondition.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_RegisterCondition.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_RegisterCondition import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this



def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #add condition to stage
    while True:  # was: for(CControlState* j = (CControlState *)m_subControlList.GetFirst(); j; j = (CControlState *)m_subControlList.GetFirst())  TODO(snake): figure out what this loop does
        m_subControlList.Remove(j)

        GetParent().AddSubControlList(j, False)

    m_status = COMPLETED
    return m_status
