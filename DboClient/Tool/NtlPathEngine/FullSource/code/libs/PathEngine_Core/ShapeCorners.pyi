# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ShapeCorners.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ShapeCorners.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
cCornerProvider = object  # forward declaration (python: "what is a forward declaration")

void
def AddShapeCorners(qc, shape, addTo): ...

void
def AddShapeCorners(qc, shape, boundsMin, boundsMax, addTo): ...
