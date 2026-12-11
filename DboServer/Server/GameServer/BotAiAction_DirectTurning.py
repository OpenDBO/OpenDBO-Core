# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_DirectTurning.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_DirectTurning.cpp` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_DirectTurning import *  # noqa: F403 (it is fine)
from SPSNodeAction_DirectTurning import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_DIRECT_TURNING, "BOTCONTROL_ACTION_DIRECT_TURNING")
    m_directionTblidx = INVALID_TBLIDX


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_DirectTurning(pControlScriptNode)
    if pAction:
        m_directionTblidx = pAction.m_directionTblidx

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_DirectTurning", pControlScriptNode)
    return False

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this
    #CPacketSender::Send_DirectTurning(v7, pBot, v13->m_directionTblidx);

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    return m_status

def OnObjectMsg(self, pObjMsg) -> "int":
    if pObjMsg.GetID() == OBJMSG_CHAR_TURNING_END:
        pMsg = CObjMsg_CharTurningEnd(pObjMsg)
        if pMsg:
            if m_directionTblidx == pMsg.directTblidx:
                m_status = COMPLETED

    return m_status
