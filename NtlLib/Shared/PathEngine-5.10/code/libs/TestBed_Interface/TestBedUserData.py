# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/TestBedUserData.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/TestBedUserData.cpp` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
from TestBedUserData import *  # noqa: F403 (it is fine)
from interface.MeshRenderInfo import *  # noqa: F403 (it is fine)
from GraphicsInterfaceRecorder import *  # noqa: F403 (it is fine)

def __init__(self):
    #    _meshRenderInfo = new cMeshRenderInfo;
    #    _baseCircuitsRecorder = new cGraphicsInterfaceRecorder(gip);
    _meshRenderInfo = 0
    _baseCircuitsRecorder = 0

def __del__(self):
    del _meshRenderInfo
    del _baseCircuitsRecorder
