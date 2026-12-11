# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/AnchorsAndShapesFromMaya.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/GroundExport_Maya/AnchorsAndShapesFromMaya.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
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

from common.STL.vector import *  # noqa: F403 (it is fine)

MDagPath = object  # forward declaration (python: "what is a forward declaration")
cAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")

void
def BuildAnchorsAndShapesFromMaya(toProcess, scale, result): ...
