# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/Content_Processing_3D_Demo/LoadOperands.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/Content_Processing_3D_Demo/LoadOperands.cpp` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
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
from LoadOperands import *  # noqa: F403 (it is fine)
from OperandsLoader import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParseXML import *  # noqa: F403 (it is fine)
from platform_common.LoadSaveBinary import *  # noqa: F403 (it is fine)

void
def LoadOperands(type, result):
    assertR(result.empty())
    fileName = "..\\resource\\solidObjects\\"
    fileName.append(type)
    fileName.append(".xml")
    buffer: "list" = None
    LoadBinary(fileName.c_str(), buffer)
    if buffer.empty():
        Error("Fatal", "Failed to load operands for a solid object.")
        return
    loader: "cOperandsLoader" = None
    parsedOK = ParseXML(buffer[0], tUnsigned32(buffer.size()), loader)
    if not parsedOK:
        Error("Fatal", "Failed to parse solid object file.")
        return
    result.swap(loader._operands)
    if result.empty():
        Error("Fatal", "Loaded solid object has no operands.")
        return
