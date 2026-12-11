# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport_Maya/AnchorsAndShapesFromMaya.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport_Maya/AnchorsAndShapesFromMaya.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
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

from common.STL.vector import *  # noqa: F403 (it is fine)

MDagPath = object  # forward declaration (python: "what is a forward declaration")
cAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")

void
def BuildAnchorsAndShapesFromMaya(toProcess, scale, result): ...
