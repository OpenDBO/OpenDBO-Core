# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_SystemMessage.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_SystemMessage.cpp` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SystemMessage import *  # noqa: F403 (it is fine)
from WPSNodeAction_SystemMessage import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_SystemMessage(pControlScriptNode)
    if pAction:
        m_eDisplayType = pAction.m_eDisplayType
        m_textTblidx = pAction.m_textTblidx
        m_wMessageLengthInUnicode = pAction.m_wMessageLengthInUnicode
        NTL_SAFE_WCSCPY(m_awchMessage, pAction.m_awchMessage)

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_SystemMessage", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if m_textTblidx != INVALID_TBLIDX:
        CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_SCRIPT_TEXT))
        res = packet.GetPacketData()
        res.wOpCode = GU_SYSTEM_DISPLAY_SCRIPT_TEXT
        res.byDisplayType = m_eDisplayType
        res.textTblidx = m_textTblidx

        if GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_STATIC_WORLD or GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_DYNAMIC_WORLD or GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_OBJECTTRIGGER:
            GetOwner().GetWorld().Broadcast(packet)
        else:
            pPlayer = GetOwner().GetPlayersFirst()
            while pPlayer:
                pPlayer.SendPacket(packet)

                pPlayer = GetOwner().GetPlayersNext()
    else:
        CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_TEXT))
        res = packet.GetPacketData()
        res.wOpCode = GU_SYSTEM_DISPLAY_TEXT
        res.byDisplayType = m_eDisplayType
        res.wMessageLengthInUnicode = m_wMessageLengthInUnicode
        NTL_SAFE_WCSCPY(res.awchMessage, m_awchMessage)

        if GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_STATIC_WORLD or GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_DYNAMIC_WORLD or GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_OBJECTTRIGGER:
            GetOwner().GetWorld().Broadcast(packet)
        else:
            pPlayer = GetOwner().GetPlayersFirst()
            while pPlayer:
                pPlayer.SendPacket(packet)

                pPlayer = GetOwner().GetPlayersNext()

    m_status = COMPLETED
    return m_status
