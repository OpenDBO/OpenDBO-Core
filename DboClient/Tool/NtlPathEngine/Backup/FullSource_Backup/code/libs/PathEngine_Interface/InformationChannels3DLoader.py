# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/InformationChannels3DLoader.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/InformationChannels3DLoader.cpp` (133 lines of C++)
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
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from InformationChannels3DLoader import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from interface.cMesh import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)

void
def processFaceAttributes(self, faceIndex, attributes):
    value: "tSigned32" = None
    valueString: "char" = None

    value = 0
    valueString = GetValueForAttribute(attributes, "surfaceType")
    if valueString == 0:
        valueString = GetValueForAttribute(attributes, "surfacetype")
        if valueString:
            Error("Warning", "Legacy 'surfacetype' face attribute string encountered. This should be 'surfaceType' (capitalisation). " "The attribute will be ignored.")
            valueString = 0
    if valueString:
        value = ValueAsLong(valueString)
    if value:
        if _surfaceTypes == 0:
            # create the channel
            _surfaceTypes = list(_facesIn3DMesh, 0)
        (*_surfaceTypes)[faceIndex] = value

    value = -1
    valueString = GetValueForAttribute(attributes, "sectionID")
    if valueString == 0:
        valueString = GetValueForAttribute(attributes, "terrainlayer")
        if valueString:
            Error("Warning", "Legacy 'terrainlayer' face attribute string encountered. This should be 'sectionID'.  " "The attribute will be ignored.")
            valueString = 0
    if valueString:
        value = ValueAsLong(valueString)
    if value != -1:
        if _sectionIDs == 0:
            # create the channel
            _sectionIDs = list(_facesIn3DMesh, -1)
        (*_sectionIDs)[faceIndex] = value

    value = 0
    valueString = GetValueForAttribute(attributes, "userData")
    if valueString:
        value = ValueAsLong(valueString)
    if value:
        if _userData == 0:
            # create the channel
            _userData = list(_facesIn3DMesh, 0)
        (*_userData)[faceIndex] = value

void
def init(self, attr):
    assertD(_surfaceTypes == 0)
    del _surfaceTypes
    _surfaceTypes = 0
    assertD(_userData == 0)
    del _userData
    _userData = 0
    assertD(_sectionIDs == 0)
    del _sectionIDs
    _sectionIDs = 0
    _currentIndex = 0

iXMLHandler*
def element(self, el, attributes):
    if getDepth() == 0:
        if strcmp(el, "mesh3D") == 0:
            return self
        return 0
    if getDepth() == 1:
        if strcmp(el, "tris") == 0:
            return self
        return 0
    if strcmp(el, "tri") == 0:
        processFaceAttributes(_currentIndex += 1, attributes)
    return 0
