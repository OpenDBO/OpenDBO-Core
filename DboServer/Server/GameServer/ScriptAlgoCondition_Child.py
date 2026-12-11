# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_Child.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_Child.cpp` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_Child import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CWpsAlgoCondition(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_status = UpdateSubControlQueue(dwTickDiff, fMultiple)  #update actions

    return m_status
