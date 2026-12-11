# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/NtlNaviViewer/MoveAgent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/NtlNaviViewer/MoveAgent.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



iTestBed = object  # forward declaration (python: "what is a forward declaration")
iPathEngine = object  # forward declaration (python: "what is a forward declaration")
iAgent = object  # forward declaration (python: "what is a forward declaration")
iCollisionContext = object  # forward declaration (python: "what is a forward declaration")
iCollisionInfo = object  # forward declaration (python: "what is a forward declaration")

def TurnAgentUnderMouseControl(testbed, agent_heading) -> None: ...
def TurnAgentUnderMouseControl(testbed, agent_heading, camera_elevation) -> None: ...
def MoveAgentUnderKeyControl(testbed, pathengine, agent, agent_heading, context, speed, precisionX, precisionY) -> None: ...
def MoveAgentUnderKeyControl(testbed, pathengine, agent, agent_heading, context, speed) -> None: ...

def GetMovementVector(testbed, x, y) -> None: ...
def MoveAgent(pathengine, context, agent, agentHeading, localX, localY, precisionX, precisionY) -> None: ...
def MoveAgent(pathengine, context1, context2, agent, agentHeading, localX, localY, precisionX, precisionY) -> None: ...
