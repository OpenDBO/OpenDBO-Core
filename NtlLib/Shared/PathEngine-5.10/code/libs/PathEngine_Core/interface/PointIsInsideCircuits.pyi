# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/PointIsInsideCircuits.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/PointIsInsideCircuits.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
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

from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
import common.stl.list  # surely this is on PyPI

cInternalPosition = object  # forward declaration (python: "what is a forward declaration")

def PointIsInsideCircuits(circuits, ip) -> "bool": ...
def PointIsInsideCircuits(circuits, containedExternalFaces, ip) -> "bool": ...
def PointIsInsideCircuit(circuit, f, p) -> "bool": ...
