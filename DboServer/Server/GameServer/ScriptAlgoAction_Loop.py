# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_Loop.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_Loop.cpp` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Loop import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this



def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    status = UpdateSubControlList(dwTickDiff, fMultiple)  #Update CONDITIONS. returns completed if EMPTY

    if status == COMPLETED:
        if UpdateSubControlQueue(dwTickDiff, fMultiple) == COMPLETED:  #Update ACTIONS. returns completed if EMPTY
            #	ERR_LOG(LOG_SCRIPT, "'LOOP' IS COMPLETED");
            m_status = COMPLETED

    return m_status
