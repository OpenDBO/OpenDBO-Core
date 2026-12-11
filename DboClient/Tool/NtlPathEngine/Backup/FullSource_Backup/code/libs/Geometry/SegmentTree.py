# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/SegmentTree.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/SegmentTree.cpp` (292 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.SegmentTree import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)

from std import *

class ePointType(IntEnum):
    # order is important
    PT_END = auto()
    PT_START = auto()

class cSegmentTreePoint:
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, type, value, key):
        type(type),
    value(value),
    def key(self, key):
        pass  # TODO(snake): port the rest of this

    self.type: "ePointType" = None
    self.value: "tPoint.T" = None
    self.key: "tSigned32" = None

    def __operator__3c__(self, rhs) -> "bool":
        if value < rhs.value:
            return True
        if value > rhs.value:
            return False
        return False
        #        return type < rhs.type;

tSigned32
def buildSubTree(self, unique_points_ptr, unique_points):
    assertD(unique_points > 1)

    if unique_points == 2:
        # leaf node
        leaf_node = SizeL(m_leaf_segment_sets)
        m_leaf_segment_sets.push_back(vector<tSigned32>())
        return -2 - leaf_node

    # split

    index_for_this = SizeL(m_splits)

    split_index = unique_points / 2
    split_value = unique_points_ptr[split_index]
    m_splits.push_back(split_value)

    m_segment_sets.push_back(vector<tSigned32>())

    # reserve space for child indices;
    m_child_indices.resize(m_child_indices.size()+2)

    before = buildSubTree(unique_points_ptr, split_index + 1)
    after = buildSubTree(unique_points_ptr + split_index, unique_points - split_index)

    m_child_indices[index_for_this * 2 + 0] = before
    m_child_indices[index_for_this * 2 + 1] = after

    return index_for_this

void
def insertSegment(self, segment, node, node_range_start, node_range_end):
    if node < 0:
        # leaf node
        leaf_index = -2 - node
        m_leaf_segment_sets[leaf_index].push_back(segment.key)
        return

    starts_before_split = (segment.start < m_splits[node])
    ends_before_split = (segment.end <= m_splits[node])

    if starts_before_split != ends_before_split:
        # check if segment completely overlaps this range
        if segment.start <= node_range_start and segment.end >= node_range_end:
            # yes - in this case, segment is entered here and not in any subtrees
            m_segment_sets[node].push_back(segment.key)
            return

    if starts_before_split:
        insertSegment(segment, m_child_indices[node * 2 + 0], node_range_start, m_splits[node])
    if not ends_before_split:
        insertSegment(segment, m_child_indices[node * 2 + 1], m_splits[node], node_range_end)

bool
def removeEmptySubtrees(self, node):
    if node < 0:
        # leaf node
        leaf_index = -2 - node
        return m_leaf_segment_sets[leaf_index].empty()

    isEmpty = m_segment_sets[node].empty()
    if removeEmptySubtrees(m_child_indices[node * 2 + 0]):
        m_child_indices[node * 2 + 0] = -1
    else:
        isEmpty = False
    if removeEmptySubtrees(m_child_indices[node * 2 + 1]):
        m_child_indices[node * 2 + 1] = -1
    else:
        isEmpty = False
    return isEmpty

def __init__(self, segments):
    m_total_segments = 0

    vector<cSegmentTreePoint> points(segments.size() * 2)
    i: "size_t" = None
    for i in range(0, segments.size()):
        if segments[i].start != segments[i].end:
            m_total_segments += 1
            points[i] = cSegmentTreePoint(PT_START,segments[i].start,segments[i].key)
            points[segments.size() + i] = cSegmentTreePoint(PT_END,segments[i].end,segments[i].key)

    if m_total_segments == 0:
        m_range_start = m_range_end = 0
        return

    sort(points.begin(),points.end())

    vector<tPoint.T> unique_points(points.size())
        actual_size = 0
        i: "size_t" = None
        for i in range(0, points.size()):
            if i == 0 or points[i-1] < points[i]:
                unique_points[actual_size += 1] = points[i].value
        unique_points.resize(actual_size)

    m_root_index = buildSubTree(unique_points.front(), SizeL(unique_points))
    m_range_start = points.front().value
    m_range_end = points.back().value

    for i in range(0, segments.size()):
        if segments[i].start != segments[i].end:
            insertSegment(segments[i], m_root_index, m_range_start, m_range_end)

    all_empty = removeEmptySubtrees(m_root_index)
    assertD(not all_empty)

    ShrinkToFit(m_splits)
    ShrinkToFit(m_child_indices)
    ShrinkToFit(m_segment_sets)
    ShrinkToFit_Compound(m_leaf_segment_sets)

tSigned32
def totalNumberOfSegments(self):
    return m_total_segments

tSigned32
def querySubTree(self, node, stabbing_value, results_buffer):
    results = 0

    if node < 0:
        # leaf node
        leaf_index = -2 - node
            v = m_leaf_segment_sets[leaf_index]
            #            if(!v.empty())
            #            {
            #                memcpy(results_buffer + results, &v.front(), v.size() * sizeof(tSigned32));
            #            }
            #            results += v.size();
            i: "size_t" = None
            for i in range(0, v.size()):
                results_buffer[results += 1] = v[i]
        return results

        v = m_segment_sets[node]
        #        if(!v.empty())
        #        {
        #            memcpy(results_buffer + results, &v.front(), v.size() * sizeof(tSigned32));
        #        }
        #        results += v.size();
        i: "size_t" = None
        for i in range(0, v.size()):
            results_buffer[results += 1] = v[i]

    if stabbing_value < m_splits[node]:
        before_node = m_child_indices[node * 2 + 0]
        if before_node != -1:
            results += querySubTree(before_node, stabbing_value, results_buffer + results)
    else:
        after_node = m_child_indices[node * 2 + 1]
        if after_node != -1:
            results += querySubTree(after_node, stabbing_value, results_buffer + results)

    return results

tSigned32
def query(self, stabbing_value, resultsBuffer):
    #    PROFILER_SCOPE("cSegmentTree::query");
    if stabbing_value < m_range_start or stabbing_value >= m_range_end:
        return 0
    return querySubTree(m_root_index, stabbing_value, resultsBuffer)
