# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_BroadMessage.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_BroadMessage.cpp` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_BroadMessage import *  # noqa: F403 (it is fine)
from WPSNodeAction_BroadMessage import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)

def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_BroadMessage(pControlScriptNode)
    if pAction:
        m_eExecutionType = pAction.m_eExecutionType
        m_eUIDirType = pAction.m_eUIDirType
        m_eUIShowHideType = pAction.m_eUIShowHideType
        m_eUIBalloonShapeType = pAction.m_eUIBalloonShapeType
        m_eUISpeechDirType = pAction.m_eUISpeechDirType
        m_eOwnerCondition = pAction.m_eOwnerCondition
        m_eOwnerType = pAction.m_eOwnerType
        m_uiOwnerTblIdx = pAction.m_uiOwnerTblIdx
        m_uiQuestTextTblidx = pAction.m_uiQuestTextTblidx
        m_fDisplayTime = pAction.m_fDisplayTime

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_BroadMessage", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    CNtlPacket packet(len(sGU_BROAD_MESSAGE_BEG_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_BROAD_MESSAGE_BEG_NFY
    res.byOwnerCondition = m_eOwnerCondition
    res.byOwnerType = m_eOwnerType
    res.byUIBalloonShapeType = m_eUIBalloonShapeType
    res.byUIDirType = m_eUIDirType
    res.byUIShowHideTypel = m_eUIShowHideType
    res.byUISpeechDirType = m_eUISpeechDirType
    res.fDisplayTime = m_fDisplayTime
    res.uiOwnerTblIdx = m_uiOwnerTblIdx
    res.uiQuestTextTblidx = m_uiQuestTextTblidx
    packet.SetPacketLen(len(sGU_PLAY_BGM))

    if GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_STATIC_WORLD or GetOwner().GetExecuterType() == WORLDPLAY_EXECUTER_DYNAMIC_WORLD:
        GetOwner().GetWorld().Broadcast(packet)
    else:
        pPlayer = GetOwner().GetPlayersFirst()
        while pPlayer:
            pPlayer.SendPacket(packet)

            pPlayer = GetOwner().GetPlayersNext()

    m_status = COMPLETED
    return m_status
