# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoAction_ChangeObjectState.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoAction_ChangeObjectState.cpp` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ChangeObjectState import *  # noqa: F403 (it is fine)
from WPSNodeAction_ChangeObjectState import *  # noqa: F403 (it is fine)
from TriggerObject import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)


def __init__(self, pObject):
    def CScriptAlgoAction(pObject, arg1, arg2):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CWPSNodeAction_ChangeObjectState(pControlScriptNode)
    if pAction:
        m_objectTblidx = pAction.m_objectTblidx
        m_mainState = pAction.m_mainState
        m_subStateSet = pAction.m_subStateSet
        m_subStateUnset = pAction.m_subStateUnset

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CWPSNodeAction_ChangeNpcAttribute", pControlScriptNode)
    return False

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    if GetOwner().GetWorld() == None:
        ERR_LOG(LOG_SCRIPT, "Has no world. Script ID %u", GetOwner().GetScriptID())
        m_status = SYSTEMERROR
        return m_status

    pObj = GetOwner().GetWorld().FindStaticObjectByIdx(m_objectTblidx)
    if pObj == None:
        ERR_LOG(LOG_SCRIPT, "World %u has no trigger object %u. Script ID %u", GetOwner().GetWorld().GetIdx(), m_objectTblidx, GetOwner().GetScriptID())
        m_status = SYSTEMERROR
        return m_status

    #printf("obj %u change m_mainState %u m_subStateUnset %u m_subStateSet %u. Script %u \n", m_objectTblidx, m_mainState, m_subStateUnset, m_subStateSet, GetOwner()->GetScriptID());

    byNewSubState = pObj.GetSubState()

    if m_subStateUnset:
        for i in range(0, MAX_TOBJECT_SUBSTATE):
            byFlag = MAKE_BIT_FLAG(i)
            if BIT_FLAG_TEST(m_subStateUnset, byFlag):  #check if flag set
                if BIT_FLAG_TEST(byNewSubState, byFlag):  #check if obj have flag
                    BIT_FLAG_UNSET(byNewSubState, byFlag)  #remove flag

    if m_subStateSet:
        for i in range(0, MAX_TOBJECT_SUBSTATE):
            byFlag = MAKE_BIT_FLAG(i)
            if BIT_FLAG_TEST(m_subStateSet, byFlag):  #check if flag set
                if BIT_FLAG_TEST(byNewSubState, byFlag) == False:  #check if obj dont have flag
                    BIT_FLAG_SET(byNewSubState, byFlag)  #add flag

    byMainState = pObj.GetMainState()
    if m_mainState != INVALID_BYTE:
        byMainState = m_mainState

    pObj.UpdateToObjectState(byMainState, byNewSubState, GetTickCount())
    m_status = COMPLETED

    return m_status
