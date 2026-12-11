# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/Draw3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/Draw3D.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef DRAW3D_INCLUDED  (preprocessor? i barely know her)
DRAW3D_INCLUDED = True

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Vector3F import *  # noqa: F403 (it is fine)

iGraphicsInterface = object  # forward declaration (python: "what is a forward declaration")
cConvexPoly = object  # forward declaration (python: "what is a forward declaration")

def Draw3DLine(gip, start, end) -> None: ...
def Draw3DCross(gip, p, size) -> None: ...

cPosition = object  # forward declaration (python: "what is a forward declaration")
iShape = object  # forward declaration (python: "what is a forward declaration")

void
def DrawAgentWithPrecision(gip, placedPoly, zAsLong, height, precisionX, precisionY): ...

def DrawAgentArrowWithPrecision(gip, p, direction, z, size, height, precisionX, precisionY) -> None: ...

# #endif
