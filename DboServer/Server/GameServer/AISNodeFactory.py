# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeFactory.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeFactory.cpp` (194 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeFactory import *  # noqa: F403 (it is fine)

from AISNodeState_Comeback import *  # noqa: F403 (it is fine)
from AISNodeState_Fight import *  # noqa: F403 (it is fine)
from AISNodeState_Idle import *  # noqa: F403 (it is fine)
from AISNodeState_NonBattle import *  # noqa: F403 (it is fine)
from AISNodeState_Spawn import *  # noqa: F403 (it is fine)
from AISNodeState_Teleporting import *  # noqa: F403 (it is fine)
from AISNodeState_Wander import *  # noqa: F403 (it is fine)
from AISNodeAction_AddMob import *  # noqa: F403 (it is fine)
from AISNodeAction_ChangeAiBitFlag import *  # noqa: F403 (it is fine)
from AISNodeAction_PointMove import *  # noqa: F403 (it is fine)
from AISNodeAction_Say import *  # noqa: F403 (it is fine)
from AISNodeAction_SendEventToTQS import *  # noqa: F403 (it is fine)
from AISNodeAction_SendEventToWPS import *  # noqa: F403 (it is fine)
from AISNodeAction_SetCharCondition import *  # noqa: F403 (it is fine)
from AISNodeAction_TargetFixAttack import *  # noqa: F403 (it is fine)
from AISNodeAction_UseSkill import *  # noqa: F403 (it is fine)
from AISNodeCondition_HimselfCheck import *  # noqa: F403 (it is fine)
from AISNodeCondition_RecvEventFromTQS import *  # noqa: F403 (it is fine)
from AISNodeCondition_RecvEventFromWPS import *  # noqa: F403 (it is fine)
from AISNodeCondition_Scan import *  # noqa: F403 (it is fine)

import unordered_map  # surely this is on PyPI


dict s_actionMap_0
dict s_conditionMap_0

s_bInitailize_0 = False


def ActionNodeCreator_CAISNodeState_Spawn(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeState_Spawn(lpszNodeName)
def ActionNodeCreator_CAISNodeState_Idle(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeState_Idle(lpszNodeName)
def ActionNodeCreator_CAISNodeState_Fight(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeState_Fight(lpszNodeName)
def ActionNodeCreator_CAISNodeState_NonBattle(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeState_NonBattle(lpszNodeName)
def ActionNodeCreator_CAISNodeState_Teleporting(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeState_Teleporting(lpszNodeName)
def ActionNodeCreator_CAISNodeState_Comeback(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeState_Comeback(lpszNodeName)
def ActionNodeCreator_CAISNodeState_Wander(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeState_Wander(lpszNodeName)
def ActionNodeCreator_CAISNodeAction_AddMob(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeAction_AddMob(lpszNodeName)
def ActionNodeCreator_CAISNodeAction_Say(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeAction_Say(lpszNodeName)
def ActionNodeCreator_CAISNodeAction_PointMove(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeAction_PointMove(lpszNodeName)
def ActionNodeCreator_CAISNodeAction_SetCharCondition(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeAction_SetCharCondition(lpszNodeName)
def ActionNodeCreator_CAISNodeAction_TargetFixAttack(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeAction_TargetFixAttack(lpszNodeName)
def ActionNodeCreator_CAISNodeAction_UseSkill(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeAction_UseSkill(lpszNodeName)
def ActionNodeCreator_CAISNodeAction_ChangeAiBitFlag(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeAction_ChangeAiBitFlag(lpszNodeName)
def ActionNodeCreator_CAISNodeAction_SendEventToWPS(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeAction_SendEventToWPS(lpszNodeName)
def ActionNodeCreator_CAISNodeAction_SendEventToTQS(lpszNodeName) -> "CControlScriptNodeAction":
    return CAISNodeAction_SendEventToTQS(lpszNodeName)
def ConditionNodeCreator_CAISNodeCondition_HimselfCheck(lpszNodeName) -> "CControlScriptNodeCondition":
    return CAISNodeCondition_HimselfCheck(lpszNodeName)
def ConditionNodeCreator_CAISNodeCondition_Scan(lpszNodeName) -> "CControlScriptNodeCondition":
    return CAISNodeCondition_Scan(lpszNodeName)
def ConditionNodeCreator_CAISNodeCondition_RecvEventFromWPS(lpszNodeName) -> "CControlScriptNodeCondition":
    return CAISNodeCondition_RecvEventFromWPS(lpszNodeName)
def ConditionNodeCreator_CAISNodeCondition_RecvEventFromTQS(lpszNodeName) -> "CControlScriptNodeCondition":
    return CAISNodeCondition_RecvEventFromTQS(lpszNodeName)


def Initialize_0() -> None:
    #---- State
    s_actionMap_0["spawn"] = ActionNodeCreator_CAISNodeState_Spawn
    s_actionMap_0["idle"] = ActionNodeCreator_CAISNodeState_Idle
    s_actionMap_0["fight"] = ActionNodeCreator_CAISNodeState_Fight

    s_actionMap_0["teleporting"] = ActionNodeCreator_CAISNodeState_Teleporting

    s_actionMap_0["come back"] = ActionNodeCreator_CAISNodeState_Comeback
    s_actionMap_0["wander"] = ActionNodeCreator_CAISNodeState_Wander

    #---- Action
    s_actionMap_0["add mob"] = ActionNodeCreator_CAISNodeAction_AddMob
    s_actionMap_0["say"] = ActionNodeCreator_CAISNodeAction_Say
    s_actionMap_0["point move"] = ActionNodeCreator_CAISNodeAction_PointMove

    s_actionMap_0["set condition"] = ActionNodeCreator_CAISNodeAction_SetCharCondition
    s_actionMap_0["target fix attack"] = ActionNodeCreator_CAISNodeAction_TargetFixAttack
    s_actionMap_0["use skill"] = ActionNodeCreator_CAISNodeAction_UseSkill
    s_actionMap_0["change ai bitflag"] = ActionNodeCreator_CAISNodeAction_ChangeAiBitFlag
    s_actionMap_0["send event to tqs"] = ActionNodeCreator_CAISNodeAction_SendEventToTQS
    s_actionMap_0["send event to wps"] = ActionNodeCreator_CAISNodeAction_SendEventToWPS

    #---- Condition
    s_conditionMap_0["himself check"] = ConditionNodeCreator_CAISNodeCondition_HimselfCheck
    s_conditionMap_0["scan"] = ConditionNodeCreator_CAISNodeCondition_Scan
    s_conditionMap_0["recv event from wps"] = ConditionNodeCreator_CAISNodeCondition_RecvEventFromWPS
    s_conditionMap_0["recv event from tqs"] = ConditionNodeCreator_CAISNodeCondition_RecvEventFromTQS




def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def CreateControlNodeAction(self, lpszNodeName) -> "CControlScriptNodeAction":
    if not s_bInitailize_0:
        Initialize_0()
        s_bInitailize_0 = True

    it = s_actionMap_0.find(lpszNodeName)
    if it == s_actionMap_0.end():
        print("CAISNodeFactory::CreateControlNodeAction: %s not found \n", lpszNodeName)
        return None

    return it.second(lpszNodeName)

def CreateControlNodeCondition(self, lpszNodeName) -> "CControlScriptNodeCondition":
    if not s_bInitailize_0:
        Initialize_0()
        s_bInitailize_0 = True

    it = s_conditionMap_0.find(lpszNodeName)
    if it == s_conditionMap_0.end():
        print("CAISNodeFactory::CreateControlNodeCondition: %s not found \n", lpszNodeName)

    return it.second(lpszNodeName)
