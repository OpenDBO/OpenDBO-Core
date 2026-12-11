# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_Wait.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_Wait.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TqsAlgoAction_Wait import *  # noqa: F403 (it is fine)
from TQSNodeAction_Wait import *  # noqa: F403 (it is fine)



def __init__(self, pObject):
    def CTqsAlgoAction_Base(pObject, arg1, arg2):
        m_nCondCount = 100000


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pNode = CTQSNodeAction_Wait(pControlScriptNode)
    if pNode:
        m_bOperationAND = pNode.m_bOperationAND
        return True
    return False

def OnEnter(self) -> None:
    if m_nCondCount == 100000:
        m_nCondCount = m_subControlList.GetCount()

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #/info: m_bOperationAND | (and)true = COMPLETE when all conditions done | (or)false = when at least one finished

    nStatus = UpdateSubControlList(dwTickDiff, fMultiple)  #UPDATE CONDITION

    if m_bOperationAND:
        if m_subControlList.GetCount() == 0:
            m_status = COMPLETED
    elif m_nCondCount != m_subControlList.GetCount():
        m_status = COMPLETED

    return m_status
