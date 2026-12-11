# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ContextCollisionPreprocess.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ContextCollisionPreprocess.cpp` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)

bool
def testPointCollision_IgnoringOneAgent(self, p, agentToIgnore):
    i: "tSigned32" = None
    for i in range(0, refShapeSet().shapesInFace(p.cell())):
        j = refShapeSet().indexForShapeInFace(p.cell(), i)
        if _ownerAgents[j] == agentToIgnore:
            continue
        if refShapeSet()[j].testPointCollision(p):
            return True
    return False

tSigned32
def getAllAgentsOverlapped(self, p, resultsBuffer):
    numberOverlapped = 0
    i: "tSigned32" = None
    for i in range(0, refShapeSet().shapesInFace(p.cell())):
        j = refShapeSet().indexForShapeInFace(p.cell(), i)
        if refShapeSet()[j].testPointCollision(p):
            *resultsBuffer += 1 = _ownerAgents[j]
            numberOverlapped += 1
    return numberOverlapped

void
def firstCollision(self, startF, line, collides, distanceAlong, collidingLine, collidingShape):
    FirstCollision_AgainstShapeSet(refShapeSet(), startF, line, collides, distanceAlong, collidingLine, collidingShape)
