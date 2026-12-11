# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/RangeTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Geometry/interface/RangeTree.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef RANGE_TREE_INCLUDED  (preprocessor? i barely know her)
RANGE_TREE_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)

class cRangeTree:
    self.m_total_elements: "tSigned32" = None
    tPoint.T m_range_start, m_range_end
    self.m_values: "list" = None
    self.m_child_nodes: "list" = None
    self.m_element_indices: "list" = None
    self.m_element_data: "list" = None

    def storeSubset(self, subset_begin, subset_end, indices, data) -> None: ...
    def buildSubTree(self, pairs, unique_points_ptr, unique_points) -> "tSigned32": ...
    def querySubTree(self, node, extends_left, extends_right, start, end, results_buffer) -> "tSigned32": ...
    # public:  (we are all consenting adults here)

    def __init__(self, pairs): ...

    def totalNumberOfElements(self) -> "tSigned32": ...
    def query(self, start, end, resultsBuffer) -> "tSigned32": ...

# #endif
