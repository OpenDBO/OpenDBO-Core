# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/AnchorsLoader.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/AnchorsLoader.cpp` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from AnchorsLoader import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)

# TODO organise conversions to and from strings better
void: "static" = None
def PositionFromString(str, position):
    ptr: "char" = None
    position.cell=strtol(str,ptr,10)
    if position.cell==-1:
        assertD(*ptr==0)
        return
    assertD(*ptr==':')
    str=ptr+1
    position.x=strtol(str,ptr,10)
    assertD(*ptr==',')
    str=ptr+1
    position.y=strtol(str,ptr,10)
    assertD(*ptr==0)

iXMLHandler*
def element(self, el, attributes):
    if strcmp(el, "anchor") != 0:
        return 0
    id = GetValueForAttribute(attributes, "id")
    position = GetValueForAttribute(attributes, "position")
    assertR(id)
    assertR(position)
    p: "cPosition" = None
    PositionFromString(position, p)

    orientation = GetValueForAttribute(attributes, "orientation")
    orientationL = 0
    if orientation:
        orientationL = ValueAsLong(orientation)
    _infos.push_back(cAnchorInfo(id, p, orientationL))
    return 0
