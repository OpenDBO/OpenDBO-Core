# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/MayaUtil.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/MayaUtil.cpp` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
