# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoObject.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoObject.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoObject import *  # noqa: F403 (it is fine)
from ControlScriptGlobal import *  # noqa: F403 (it is fine)


def __init__(self, tblidx, pTimeQuestTbldat, dwHandle):
    def CScriptAlgoObject(tblidx, dwHandle, arg2):
        m_pTimeQuestTbldat = pTimeQuestTbldat

        Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> None:
    m_pTimeQuest = None


def Start(self) -> None:
    m_scriptAlgoController.ChangeControlStage_Begin()

    CScriptAlgoObject.Start()


def Stop(self, bEnterFailStage=False*/, bRemoveFromWorld=True*/) -> None:
    CScriptAlgoObject.Stop(bEnterFailStage, bRemoveFromWorld)
