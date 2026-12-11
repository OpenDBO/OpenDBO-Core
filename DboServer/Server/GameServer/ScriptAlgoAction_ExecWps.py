# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_ExecWps.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_ExecWps.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ExecWps import *  # noqa: F403 (it is fine)
from WPSNodeAction_ExecWps import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_ExecWps(pControlScriptNode)
    if pAction:
        m_wpsTblidx = pAction.m_wpsTblidx

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_ExecWps", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if m_wpsTblidx != INVALID_TBLIDX:
        rbStart = False
        pObj = g_pScriptAlgoManager.CreateWpsObject(m_wpsTblidx, rbStart)
        if pObj:
            pObj.SetWorld(GetOwner().GetWorld())

            if pObj.GetExecuterType() == WORLDPLAY_EXECUTER_STATIC_WORLD or pObj.GetExecuterType() == WORLDPLAY_EXECUTER_DYNAMIC_WORLD:
                pObj.GetWorld().AddScript(pObj)

            pPlayer = GetOwner().GetPlayersFirst()
            while pPlayer:
                pObj.AddPlayer(pPlayer.GetID())
                pPlayer.AddScript(pObj)

                pPlayer = GetOwner().GetPlayersNext()

            if rbStart:
                pObj.Start()

            m_status = COMPLETED
        else:
            m_status = SYSTEMERROR
    else:
        m_status = SYSTEMERROR

    return m_status
