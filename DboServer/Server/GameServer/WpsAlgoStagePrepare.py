# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsAlgoStagePrepare.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsAlgoStagePrepare.cpp` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsAlgoStagePrepare import *  # noqa: F403 (it is fine)


def __init__(self, pOwner):
    def CScriptAlgoStage(pOwner, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    print("CWpsAlgoStagePrepare::OnUpdate \n")
    return m_status
