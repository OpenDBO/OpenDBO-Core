# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_DirectPlay.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_DirectPlay.cpp` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSNodeAction_DirectPlay import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(TQS_NODE_ACTION_ADD_DIRECT_PLAY, lpszName)
    m_directTblidx = INVALID_TBLIDX
    m_bSynchronize = False
    m_bCanSkip = False
    m_dwWaitTime = DEFAULT_DIRECTION_EXCEPTION_TIME
    m_bEnding = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetParameterMap(self) -> "CTQSNodeAction_DirectPlay.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "id") == 0:
        m_directTblidx = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "time") == 0:
        m_dwWaitTime = pNode.GetValue() * 1000
        return CControlScriptNode.AddParam(pNode)



    print("CTQSNodeAction_DirectPlay: [%s] not exist \n", name)
    return False

def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()
    value = pNode.GetValue()

    if _stricmp(name, "type") == 0:
        if _stricmp(value, "flash") == 0:
            m_eDirectionType = DIRECTION_FLASH
        elif _stricmp(value, "cinematic") == 0:
            m_eDirectionType = DIRECTION_CINEMATIC
        elif _stricmp(value, "play") == 0:
            m_eDirectionType = DIRECTION_PLAY

        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "ending") == 0:
        if _stricmp(value, "true") == 0:
            m_bEnding = True

        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "sync") == 0:
        if _stricmp(value, "true") == 0:
            m_bSynchronize = True

        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "skip") == 0:
        if _stricmp(value, "true") == 0:
            m_bCanSkip = True

        return CControlScriptNode.AddParam(pNode)


    print("CTQSNodeAction_DirectPlay: [%s] not exist \n", name)
    return False
