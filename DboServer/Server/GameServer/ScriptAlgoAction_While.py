# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_While.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_While.cpp` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_While import *  # noqa: F403 (it is fine)
from WPSNodeAction_While import *  # noqa: F403 (it is fine)
from WorldPlayScriptManager import *  # noqa: F403 (it is fine)
from WorldPlayControlFactory import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this



def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_While(pControlScriptNode)
    if pAction:
        m_scriptnodeID = pAction.GetNodeIndex()

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_While", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    nActionStatus = UpdateSubControlQueue(dwTickDiff, fMultiple)  #update actions

    if nActionStatus == COMPLETED:  #CHECK IF "LOOP" HAS BEEN COMPLETED. Then Update condition
        nCondStatus = UpdateSubControlList(dwTickDiff, fMultiple)  #update condition

        #IF ACTION, CONDITION == COMPLETED AND PARENT == "CHILD" THEN RESTART LOOP
        if nActionStatus == COMPLETED and nCondStatus == COMPLETED:
            pPlayScript = g_pWorldPlayScriptManager.GetWorldPlayScriptNode(GetOwner().GetScriptID(), m_scriptnodeID)
            if pPlayScript == None:
                ERR_LOG(LOG_BOTAI, "can not find 'CWPSNodeAction_While'. script[%u] node index[%u]", GetOwner().GetScriptID(), m_scriptnodeID)
                m_status = FAILED
                return m_status

            if pPlayScript.GetID() != WPS_NODE_ACTION_WHILE:
                ERR_LOG(LOG_BOTAI, "CControlScriptNode is not 'WPS_NODE_ACTION_WHILE'. script[%u] node index[%u]", GetOwner().GetScriptID(), m_scriptnodeID)
                m_status = FAILED
                return m_status

            pParent = pPlayScript.GetParent()
            if pParent:
                if pParent.GetID() == WPS_NODE_CONDITION_CHILD:  #ONLY RESTART IF PARENT IS "CHILD"
                    #	ERR_LOG(LOG_GENERAL, "Script %u RESTART WHILE m_scriptnodeID %u", GetOwner()->GetScriptID(), m_scriptnodeID);
                    CWorldPlayControlFactory factory(GetOwner())
                    if not pPlayScript.AttachScript(self, factory, False):
                        ERR_LOG(LOG_BOTAI, "could not attach script. script[%u] node index[%u]", GetOwner().GetScriptID(), m_scriptnodeID)
                        m_status = FAILED

                    return ACTIVATED

        m_status = nCondStatus

    return m_status
