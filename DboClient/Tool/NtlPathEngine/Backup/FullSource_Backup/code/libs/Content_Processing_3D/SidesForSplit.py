# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SidesForSplit.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SidesForSplit.cpp` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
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
from SidesForSplit import *  # noqa: F403 (it is fine)
from SideOfPlane import *  # noqa: F403 (it is fine)
from StoreSideOfPlane import *  # noqa: F403 (it is fine)
from BSP3DOperand import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)

# template <int xNZP, int yNZP, int zNZP> void  (duck typing has entered the chat)
def SidesForSplit_3Template(vertices, operands, splitPlane, resultBuffer):
    i: "tSigned32" = None
    for i in range(0, SizeL(operands)):
        assertD(operands[i].vertsAreConsolidated())
        v = operands[i].beginVertex()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            side: "eSideOfPlane" = None
            if v.isOriginalVertex(vertices):
                side = SideOfPlane(splitPlane, v.originalPoint(vertices))
            else:
                side = SideOfPlane_TemplatedSpecialCases<xNZP, yNZP, zNZP>(splitPlane, v.dynamicPoint(vertices))
            StoreSideOfPlane(resultBuffer, side)
        while (v += 1).valid():
            pass  # TODO(snake): port the rest of this

    # ======== template rigging

    # template <int xNZP, int yNZP> void  (duck typing has entered the chat)
def SidesForSplit_2Template(vertices, operands, splitPlane, resultBuffer):
    zNZP = GetNZP(splitPlane._normal.z())
    if zNZP == -1:
        SidesForSplit_3Template<xNZP, yNZP, -1>(vertices, operands, splitPlane, resultBuffer)
    elif zNZP == 0:
        SidesForSplit_3Template<xNZP, yNZP, 0>(vertices, operands, splitPlane, resultBuffer)
    else:
        SidesForSplit_3Template<xNZP, yNZP, 1>(vertices, operands, splitPlane, resultBuffer)
# template <int xNZP> void  (duck typing has entered the chat)
def SidesForSplit_1Template(vertices, operands, splitPlane, resultBuffer):
    yNZP = GetNZP(splitPlane._normal.y())
    if yNZP == -1:
        SidesForSplit_2Template<xNZP, -1>(vertices, operands, splitPlane, resultBuffer)
    elif yNZP == 0:
        SidesForSplit_2Template<xNZP, 0>(vertices, operands, splitPlane, resultBuffer)
    else:
        SidesForSplit_2Template<xNZP, 1>(vertices, operands, splitPlane, resultBuffer)
void
def SidesForSplit(vertices, operands, splitPlane, resultBuffer):
    PROFILER_SCOPE("SidesForSplit")
    xNZP = GetNZP(splitPlane._normal.x())
    if xNZP == -1:
        SidesForSplit_1Template<-1>(vertices, operands, splitPlane, resultBuffer)
    elif xNZP == 0:
        SidesForSplit_1Template<0>(vertices, operands, splitPlane, resultBuffer)
    else:
        SidesForSplit_1Template<1>(vertices, operands, splitPlane, resultBuffer)
