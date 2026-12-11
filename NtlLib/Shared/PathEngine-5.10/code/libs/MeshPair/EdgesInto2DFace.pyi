# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/MeshPair/EdgesInto2DFace.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/MeshPair/EdgesInto2DFace.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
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

# #ifndef EDGES_INTO_2D_FACE_INCLUDED  (preprocessor? i barely know her)
EDGES_INTO_2D_FACE_INCLUDED = True

from ElementsAround2DFace import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cEdgesInto2DFace:
    # public:  (we are all consenting adults here)

    class eEvent(IntEnum):
        NONE = 0
        EDGES = 1
        CORNER = 2
        COMPLETED = 4

    # private:  (we are all consenting adults here)

    list > _elementWindow
    self._containsCornerWindow: "cBitVector" = None
    self._elementsAround: "cElementsAround2DFace" = None
    self._e: "tEdge" = None
    self._completed: "bool" = None

    cEdgesInto2DFace.eEvent
    def rotateWindowAndCheckEvent(self, nextEl, firstEdge, lastEdge): ...

    # public:  (we are all consenting adults here)

    def __init__(self, f, startElement): ...
    def nextEvent(self, firstEdge, lastEdge) -> "eEvent": ...

# #endif
