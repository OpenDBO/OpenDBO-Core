# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/SegmentTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/SegmentTree.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SEGMENT_TREE_INCLUDED  (preprocessor? i barely know her)
SEGMENT_TREE_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)

cSegmentTreePoint = object  # forward declaration (python: "what is a forward declaration")

class cSegmentTreeElement:
    # public:  (we are all consenting adults here)

    tPoint.T start,end
    self.key: "tSigned32" = None

class cSegmentTree:
    self.m_total_segments: "tSigned32" = None
    tPoint.T m_range_start,m_range_end
    self.m_root_index: "tSigned32" = None

    # each non leaf node has a split, 2 children, and a set of keys
    self.m_splits: "list" = None
    self.m_child_indices: "list" = None
    list > m_segment_sets

    # each leaf node has just a set of keys
    list > m_leaf_segment_sets

    def buildSubTree(self, unique_points_ptr, unique_points) -> "tSigned32": ...
    def insertSegment(self, segment, node, range_start, range_end) -> None: ...
    def removeEmptySubtrees(self, node) -> "bool": ...

    def querySubTree(self, node, stabbing_value, results_buffer) -> "tSigned32": ...

    # public:  (we are all consenting adults here)

    def __init__(self, segments): ...

    def totalNumberOfSegments(self) -> "tSigned32": ...
    def query(self, stabbing_value, resultsBuffer) -> "tSigned32": ...

# #endif
