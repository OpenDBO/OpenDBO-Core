# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ProcessCircuitIntersections.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ProcessCircuitIntersections.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PROCESS_CIRCUIT_INTERSECTIONS_INCLUDED  (preprocessor? i barely know her)
PROCESS_CIRCUIT_INTERSECTIONS_INCLUDED = True

from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
cCutRegistry = object  # forward declaration (python: "what is a forward declaration")

# returns true if there were intersections (or touch points) and the circuit elements got added to the registry (or deleted)
# otherwise, the registry and circuit are not affected and returns false
bool
def ProcessCircuitIntersections(registry, toAdd): ...

# #endif
