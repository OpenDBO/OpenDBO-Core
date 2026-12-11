# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_ChangeStage.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_ChangeStage.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_ChangeStage import *  # noqa: F403 (it is fine)
from TQSNodeAction_ChangeStage import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CTQSNodeAction_ChangeStage(pControlScriptNode)
    if pAction:
        m_byNextStage = pAction.m_byNextStage

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to TQSNodeAction_ChangeStage", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if m_byNextStage != 255:
        GetOwner().GetController().ChangeControlStage_Stage(m_byNextStage, SSD_SCRIPT_TYPE_TQS)
    else:
        GetOwner().GetController().ChangeControlStage_End()

    return CHANGED
