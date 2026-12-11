# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Exporter_Common/interface/AnchorsAndShapesFromIMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Exporter_Common/interface/AnchorsAndShapesFromIMesh.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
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

iMesh = object  # forward declaration (python: "what is a forward declaration")
cAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")

void
def AnchorsAndShapesFromIMesh(mesh, anchorHeight, result): ...
