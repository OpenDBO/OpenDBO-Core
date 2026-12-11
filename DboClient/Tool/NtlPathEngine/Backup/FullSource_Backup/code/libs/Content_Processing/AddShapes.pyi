# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/AddShapes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/AddShapes.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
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
