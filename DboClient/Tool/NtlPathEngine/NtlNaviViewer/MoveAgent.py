# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/NtlNaviViewer/MoveAgent.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/NtlNaviViewer/MoveAgent.cpp` (276 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from MoveAgent import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from Sliding import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI

def TurnAgentUnderMouseControl(testbed, agent_heading) -> None:
    long dx, dy
    testbed.getMouseScreenDelta(dx, dy)
    agent_heading += dx * 0.016
    agent_heading = fmod(agent_heading, 6.2856)

def TurnAgentUnderMouseControl(testbed, agent_heading, camera_elevation) -> None:
    long dx, dy
    testbed.getMouseScreenDelta(dx, dy)
    agent_heading += dx * 0.016
    agent_heading = fmod(agent_heading,6.2856)
    camera_elevation += dy * 0.016
    if camera_elevation > 1.5:
        camera_elevation = 1.5
    else:
        if camera_elevation < -0.5:
            camera_elevation = -0.5

void
def MoveAgentUnderKeyControl(testbed, pathengine, agent, agent_heading, context, speed, precisionX, precisionY):
    sinOf = sin(double(agent_heading))
    cosOf = cos(double(agent_heading))

    dx = precisionX
    dy = precisionY

    # setup the desired movement vector in <dx,dy> from agent heading and a combination of keys pressed
    if testbed.getKeyState("W"):
        # forward
        dx += sinOf * speed
        dy += cosOf * speed
    if testbed.getKeyState("S"):
        # backward (half speed)
        dx -= sinOf * speed / 2
        dy -= cosOf * speed / 2
    if testbed.getKeyState("A"):
        # left (half speed)
        dx -= cosOf * speed / 2
        dy += sinOf * speed / 2
    if testbed.getKeyState("D"):
        # right (half speed)
        dx += cosOf * speed / 2
        dy -= sinOf * speed / 2

    dxL = long(dx)
    dyL = long(dy)

    if dxL == 0 and dyL == 0:
        # no movement after approximation
        precisionX = float(dx)
        precisionY = float(dy)
        return

    current = agent.getPosition()
    target: "cPosition" = None
    target.x = current.x + dxL
    target.y = current.y + dyL

    collisionInfo = agent.firstCollisionTo(context, target.x, target.y, target.cell)
    trys = 0
    while collisionInfo and trys < 2:
        coords = [None] * 4  # was long[4]
        collisionInfo.getCollidingLine(coords)
        del collisionInfo

        SlideAgainst(coords, current.x, current.y, dx, dy)
        dxL = long(dx)
        dyL = long(dy)

        target.x = current.x + dxL
        target.y = current.y + dyL
        collisionInfo = agent.firstCollisionTo(context, target.x, target.y, target.cell)
        trys += 1
    if collisionInfo:
        # failed to find a non-colliding movement vector
        del collisionInfo
        return
    else:
        # succeeded
        precisionX = float(dx - dxL)
        precisionY = float(dy - dyL)
        agent.moveTo(target)
        return

def MoveAgentUnderKeyControl(testbed, pathengine, agent, agent_heading, context, speed) -> None:
    dummyPrecisionX = 0
    dummyPrecisionY = 0
    MoveAgentUnderKeyControl(testbed, pathengine, agent, agent_heading, context, speed, dummyPrecisionX, dummyPrecisionY)

void
def GetMovementVector(testbed, x, y):
    x = 0.0
    y = 0.0
    if testbed.getKeyState("W"):
        # forward
        y += 10.0
    if testbed.getKeyState("S"):
        # backward (half speed)
        y -= 5.
    if testbed.getKeyState("A"):
        # left (half speed)
        x -= 5.
    if testbed.getKeyState("D"):
        # right (half speed)
        x += 5.

void
def MoveAgent(pathengine, context, agent, agentHeading, localX, localY, precisionX, precisionY):
    sinOf = sin(double(agentHeading))
    cosOf = cos(double(agentHeading))
    dx = precisionX + sinOf * localY + cosOf * localX
    dy = precisionY + cosOf * localY - sinOf * localX
    dxL = long(dx)
    dyL = long(dy)

    if dxL == 0 and dyL == 0:
        # no movement after approximation
        precisionX = float(dx)
        precisionY = float(dy)
        return

    current = agent.getPosition()
    target: "cPosition" = None
    target.x = current.x + dxL
    target.y = current.y + dyL

    collisionInfo = agent.firstCollisionTo(context, target.x, target.y, target.cell)
    trys = 0
    while collisionInfo and trys < 2:
        coords = [None] * 4  # was long[4]
        collisionInfo.getCollidingLine(coords)
        del collisionInfo

        SlideAgainst(coords, current.x, current.y, dx, dy)
        dxL = long(dx)
        dyL = long(dy)

        target.x = current.x + dxL
        target.y = current.y + dyL
        collisionInfo = agent.firstCollisionTo(context, target.x, target.y, target.cell)
        trys += 1
    if collisionInfo:
        # failed to find a non-colliding movement vector
        del collisionInfo
    else:
        # succeeded
        precisionX = float(dx - dxL)
        precisionY = float(dy - dyL)
        agent.moveTo(target)

void
def MoveAgent(pathengine, context1, context2, agent, agentHeading, localX, localY, precisionX, precisionY):
    sinOf = sin(double(agentHeading))
    cosOf = cos(double(agentHeading))
    dx = precisionX + sinOf * localY + cosOf * localX
    dy = precisionY + cosOf * localY - sinOf * localX
    dxL = long(dx)
    dyL = long(dy)

    if dxL == 0 and dyL == 0:
        # no movement after approximation
        precisionX = float(dx)
        precisionY = float(dy)
        return

    current = agent.getPosition()
    target: "cPosition" = None
    target.x = current.x + dxL
    target.y = current.y + dyL

    collisionInfo = agent.firstCollisionTo(context1, target.x, target.y, target.cell)
    trys = 0
    while collisionInfo and trys < 2:
        coords = [None] * 4  # was long[4]
        collisionInfo.getCollidingLine(coords)
        del collisionInfo

        SlideAgainst(coords, current.x, current.y, dx, dy)
        dxL = long(dx)
        dyL = long(dy)

        target.x = current.x + dxL
        target.y = current.y + dyL
        collisionInfo = agent.firstCollisionTo(context1, target.x, target.y, target.cell)
        trys += 1
    if collisionInfo:
        # failed to find a non-colliding movement vector
        del collisionInfo
    else:
        if not agent.testCollisionAt(context2, target):
            # succeeded
            precisionX = float(dx - dxL)
            precisionY = float(dy - dyL)
            agent.moveTo(target)
