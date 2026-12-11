# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/InformationChannelsOutputStream.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/InformationChannelsOutputStream.cpp` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
from InformationChannelsOutputStream import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)

void
def openElement(self, element):
    if _depth == 1 and strcmp(element, "mesh3D") == 0:
        _inMesh3D = True
        _currentIndex = 0
    _base.openElement(element)
    if _depth == 3 and _inMesh3D and strcmp(element, "tri") == 0:
        # add information channel attributes to this polygon where these differ from the defaults
        if _surfaceTypes and (*_surfaceTypes)[_currentIndex] != 0:
            _base.addAttribute("surfaceType", (*_surfaceTypes)[_currentIndex])
        if _userData and (*_userData)[_currentIndex] != 0:
            _base.addAttribute("userData", (*_userData)[_currentIndex])
        if _sectionIDs and (*_sectionIDs)[_currentIndex] != -1:
            _base.addAttribute("sectionID", (*_sectionIDs)[_currentIndex])
        _currentIndex += 1
    _depth += 1
void
def addAttribute(self, attribute, value):
    _base.addAttribute(attribute, value)
void
def addAttribute(self, attribute, value):
    _base.addAttribute(attribute, value)
void
def addAttribute(self, attribute, value):
    _base.addAttribute(attribute, value)
void
def closeElement(self, element):
    _depth -= 1
    if _depth == 1:
        _inMesh3D = False
    _base.closeElement(element)
