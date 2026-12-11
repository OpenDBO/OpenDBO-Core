# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/AnchorsAndShapesFromMax.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/AnchorsAndShapesFromMax.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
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

Interface = object  # forward declaration (python: "what is a forward declaration")
cAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")

def BuildAnchorsAndShapesFromMax(ip, prefix, toBuild, scale, negateY) -> None: ...
def BuildAnchorsAndShapesFromMax_AllInScene(ip, toBuild, scale, negateY) -> None: ...
