# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/MayaUtil.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/MayaUtil.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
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
from MayaUtil import *  # noqa: F403 (it is fine)
import maya.mfndependencynode  # surely this is on PyPI
import maya.mstatus  # surely this is on PyPI
from common.interface.Assert import *  # noqa: F403 (it is fine)

void
def SetName(object, name):
    status: "MStatus" = None
    MFnDependencyNode node(object, status)
    assertR(MStatus.kSuccess == status)
    node.setName(MString(name), status)
    assertR(MStatus.kSuccess == status)
