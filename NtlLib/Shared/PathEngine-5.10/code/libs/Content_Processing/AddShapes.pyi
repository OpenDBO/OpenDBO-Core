# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/AddShapes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/AddShapes.h` (32 lines of C++)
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
# Copyright (c) 2004-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from common.STL.vector import *  # noqa: F403 (it is fine)

iAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")
iMesh = object  # forward declaration (python: "what is a forward declaration")
cPosition = object  # forward declaration (python: "what is a forward declaration")
iPathEngine = object  # forward declaration (python: "what is a forward declaration")

bool
def PrevalidatePinnedShapes(pathEngine, anchorsAndShapes): ...

void
def AddPinnedShapes(pathEngine, anchorsAndShapes, anchorPositions, mesh): ...
