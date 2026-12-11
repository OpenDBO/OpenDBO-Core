# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2macros.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2macros.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :   p2macros.h                                                  *
# *
# Purpose :   useful macros for nodes (mainly cluster access)             *
# *

# #ifndef P2MACROS_H  (preprocessor? i barely know her)
P2MACROS_H = True


#
# Global Defines

# TODO: have embedded ASSERTs in these macros like:
# (cluster->numUsed < cluster->numAlloced)

# TODO: try and efficiently support clusters with both
# power-of-two strides (can use a shifting macro to index)
# and non-2^N strides - uses multiplication. Check a
# cluster when you first get it to see which MACRO to use

# RWPUBLIC

RxClusterDecCursorByStride = lambda _cluster, _stride: None
((_cluster).currentData = \ (((_cluster).currentData) - \ (_stride)))

RxClusterDecCursor = lambda _cluster: None
def RxClusterDecCursorByStride(_cluster, stride):

    RxClusterIncCursorByStride = lambda _cluster, _stride: None
    ((_cluster).currentData = \ (((_cluster).currentData) + \ (_stride)))

RxClusterIncCursor = lambda _cluster: None
def RxClusterIncCursorByStride(_cluster, stride):

    RxClusterResetCursor = lambda _cluster: None
    ((_cluster).currentData = (_cluster).data)

RxClusterGetCursorData = lambda _cluster, _type: None
((_cluster).currentData)

RxClusterGetIndexedData = lambda _cluster, _type, _index: None
((((_cluster).data) + (_cluster).stride*(_index)))

RxClusterGetFreeIndex = lambda _cluster: ( (_cluster).numUsed += 1 )

RxPipelineClusterAssertAttributeSet = lambda _cluster, _attributeSet: None
def RWASSERT(attributeSet=None and \ rwstrcmp((_cluster).clusterRef.attributeSet, \ (_attributeSet)) == 0):

    RxPipelineNodeParamGetData = lambda _param: None
    ( (_param).dataParam )

RxPipelineNodeParamGetHeap = lambda _param: None
( (_param).heap )


# RWPUBLICEND

# #endif /* P2MACROS_H */
