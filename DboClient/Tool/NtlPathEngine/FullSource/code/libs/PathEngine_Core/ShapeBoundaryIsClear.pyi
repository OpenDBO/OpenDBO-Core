# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ShapeBoundaryIsClear.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ShapeBoundaryIsClear.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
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

# #ifndef SHAPE_OVERLAPS_OBSTRUCTED_SPACE_INCLUDED  (preprocessor? i barely know her)
SHAPE_OVERLAPS_OBSTRUCTED_SPACE_INCLUDED = True

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
iPointCollisionTester = object  # forward declaration (python: "what is a forward declaration")
iLineCollisionTester = object  # forward declaration (python: "what is a forward declaration")

#... doesnt need to exclude the agent itself any more (so the parameters could be rationalised a bit)
bool
def ShapeBoundaryIsClear(qc, shapeSet, indexForShapeToTest, basePointCollision, baseLineCollision): ...

# #endif
