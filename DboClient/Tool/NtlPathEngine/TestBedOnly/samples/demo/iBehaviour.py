# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/iBehaviour.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/iBehaviour.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from iBehaviour import *  # noqa: F403 (it is fine)
from UIController import *  # noqa: F403 (it is fine)
from ChaseBehaviour import *  # noqa: F403 (it is fine)
from RunAwayBehaviour import *  # noqa: F403 (it is fine)
from EngageBehaviour import *  # noqa: F403 (it is fine)
from WanderBehaviour import *  # noqa: F403 (it is fine)
from AgitatedBehaviour import *  # noqa: F403 (it is fine)
from MoveDirectlyTowardsBehaviour import *  # noqa: F403 (it is fine)
from SwitchResetterBehaviour import *  # noqa: F403 (it is fine)
from PackHunterBehaviour import *  # noqa: F403 (it is fine)
from VisitGreenSceneryBehaviour import *  # noqa: F403 (it is fine)
from RescueFromHuntersBehaviour import *  # noqa: F403 (it is fine)
from BoundedBehaviour import *  # noqa: F403 (it is fine)
from LimitedDurationBehaviour import *  # noqa: F403 (it is fine)
from ScriptBehaviours import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)

iBehaviour*
def create_IgnoreDuration(self, element, controlledObject):
    type = element.getAttribute("type")
    if type == "uiControl":
        return cUIController(element, controlledObject)
    if type == "chase":
        return cChaseBehaviour(element, controlledObject)
    if type == "runAway":
        return cRunAwayBehaviour(element, controlledObject)
    if type == "engage":
        return cEngageBehaviour(element, controlledObject)
    if type == "wander":
        return cWanderBehaviour(element, controlledObject)
    if type == "agitated":
        return cAgitatedBehaviour(element, controlledObject)
    if type == "moveDirectlyTowards":
        return cMoveDirectlyTowardsBehaviour(element, controlledObject)
    if type == "switchResetter":
        return cSwitchResetterBehaviour(element, controlledObject)
    if type == "packHunter":
        return cPackHunterBehaviour(element, controlledObject)
    if type == "visitGreenScenery":
        return cVisitGreenSceneryBehaviour(element, controlledObject)
    if type == "rescueFromHunters":
        return cRescueFromHuntersBehaviour(element, controlledObject)
    if type == "bounded":
        return cBoundedBehaviour(element, controlledObject)
    if type == "runScriptOnce":
        return cRunScriptOnceBehaviour(element, controlledObject)
    if type == "repeatScript":
        return cRepeatScriptBehaviour(element, controlledObject)
    if type == "wait":
        return cNullBehaviour
    if type == "null":
        return cNullBehaviour
    attributes = [None] * 3  # was char[3]
    attributes[0] = "type"
    attributes[1] = type.c_str()
    attributes[2] = 0
    Error("NonFatal", "iBehaviour::create() - unknown behaviour type, creating null behaviour.", attributes)
    return cNullBehaviour

iBehaviour*
def create(self, element, controlledObject):
    if element.hasAttribute("duration"):
        return cLimitedDurationBehaviour(element, controlledObject)
    return create_IgnoreDuration(element, controlledObject)
