# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/BoundaryCrossings2D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/BoundaryCrossings2D.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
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

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)

cAxisFraction = object  # forward declaration (python: "what is a forward declaration")

bool
def LinesCross(line1, line2): ...

bool
def LinesCross(line1, line2): ...

bool
def ElementsPotentiallyCreateConcaveCorner(element1, element1HasConvexCorner, element2, element2HasConvexCorner, atCorner1, atCorner2): ...

class AnonymousEnum42(IntEnum):
    eLazyCornerType
    LCT_CONVEX = auto()
    LCT_NONCONVEX_POINT = auto()
    LCT_NONCONVEX_CROSSING = auto()

#bool
#LineCrossesLazyBoundaryElement(
#               const tLine& elementLine,
#               eLazyCornerType startType,
#               const tPoint& pointBefore,
#               eLazyCornerType endType,
#               const tPoint& pointAfter,
#               const tLine& testLine
#               );

bool
def LineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine): ...
bool
def LineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, atStart, atEnd): ...


bool
def LineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, startFraction, endFraction): ...
bool
def LineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, startFraction, endFraction, atStart, atEnd): ...


bool
def HalfLineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, atStart, atEnd): ...
bool
def BiasedHalfLineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, bias, atStart, atEnd): ...

bool
def InfiniteLineCrossesBoundaryElement(elementLine, lineBefore, lineAfter, testLine, atStart, atEnd): ...
