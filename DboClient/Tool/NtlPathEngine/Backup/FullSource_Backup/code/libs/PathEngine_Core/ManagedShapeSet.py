# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ManagedShapeSet.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ManagedShapeSet.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ManagedShapeSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)

def __del__(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_ownedShapes)):
        del _ownedShapes[i]

void
def clear(self):
    _shapeSet.clear()
    _heldPreprocess.resize(0)
    _ownedShapes.resize(0)

void
def push_back(self, scp):
    _shapeSet.push_back(scp.getExpansion2D())
    _heldPreprocess.push_back(scp)
void
def push_back(self, shape):
    _shapeSet.push_back(shape)
    _ownedShapes.push_back(shape)
void
def push_back(self, set):
    i: "tSigned32" = None
    for i in range(0, set.refShapeSet().size()):
        _shapeSet.push_back(set.refShapeSet()[i])
    _referencedShapeSets.push_back(set)

void
def setCompleted(self):
    _shapeSet.setCompleted()

const cLocalisedConvexShapeSet&
def refShapeSet(self):
    return _shapeSet
