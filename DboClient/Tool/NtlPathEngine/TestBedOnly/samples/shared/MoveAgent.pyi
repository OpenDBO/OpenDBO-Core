# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/MoveAgent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/MoveAgent.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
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
