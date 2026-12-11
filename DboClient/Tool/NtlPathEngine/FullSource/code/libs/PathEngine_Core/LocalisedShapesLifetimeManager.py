# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/LocalisedShapesLifetimeManager.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/LocalisedShapesLifetimeManager.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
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
from interface.LocalisedShapesLifetimeManager import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)

def __del__(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_ownedShapes)):
        del _ownedShapes[i]

void
def hold(self, scp):
    _heldPreprocess.push_back(scp)
void
def hold(self, shape):
    _ownedShapes.push_back(shape)
void
def hold(self, set):
    _referencedSets.push_back(set)
