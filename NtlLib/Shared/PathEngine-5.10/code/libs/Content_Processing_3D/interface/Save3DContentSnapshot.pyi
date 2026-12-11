# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/interface/Save3DContentSnapshot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/interface/Save3DContentSnapshot.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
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
