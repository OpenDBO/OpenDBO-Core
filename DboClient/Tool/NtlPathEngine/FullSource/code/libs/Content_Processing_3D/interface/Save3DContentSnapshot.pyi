# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/interface/Save3DContentSnapshot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/interface/Save3DContentSnapshot.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")
iSolidObjects = object  # forward declaration (python: "what is a forward declaration")
iOutputStream = object  # forward declaration (python: "what is a forward declaration")

void
def Save3DContentSnapshot(meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, format, os): ...
