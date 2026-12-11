# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/SpinCount.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/SpinCount.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SPIN_COUNT_INCLUDED  (preprocessor? i barely know her)
SPIN_COUNT_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

void: "inline" = None
def UpdateSpinCount(baseAxis, spinCount, nextVector):
    assertD(spinCount >= 0)
    if spinCount & 1:
        if baseAxis.side(nextVector) != SIDE_LEFT:
            spinCount += 1
    else:
        if baseAxis.side(nextVector) != SIDE_RIGHT:
            spinCount += 1

# #endif
