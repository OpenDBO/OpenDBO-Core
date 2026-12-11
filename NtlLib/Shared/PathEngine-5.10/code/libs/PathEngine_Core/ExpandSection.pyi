# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ExpandSection.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ExpandSection.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef EXPAND_SECTION_INCLUDED  (preprocessor? i barely know her)
EXPAND_SECTION_INCLUDED = True

from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cCircuitsBuilder = object  # forward declaration (python: "what is a forward declaration")

class eSectionType(IntEnum):
    ST_PARALLEL = auto()
    ST_RADIAL = auto()

class eExpansionState(IntEnum):
    ES_UNKNOWN = auto()
    ES_FOLLOWING_EXTERNAL = auto()
    ES_BUILDING_CIRCUIT = auto()

def ExpandSection(sectionType, sectionBoundary, endState, endEdgeOrFace, baseSequenceBegin, baseSequenceEnd, currentState, currentEdgeOrFace, crossedOut, result) -> None: ...

# #endif
