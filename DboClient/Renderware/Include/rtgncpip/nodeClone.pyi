# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeClone.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeClone.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# nodeClone
#
# Data structures for cloning RxPacket's during RxPipeline execution
#
# Copyright (c) Criterion Software Limited

#
# *
# module : nodeClone.h                                                     *
# *
# purpose: see nodeClone.c                                                 *
# *

# #ifndef NODECLONE_H  (preprocessor? i barely know her)
NODECLONE_H = True

#
# Global types


#
# Global ptototypes


# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # Utility functions for cloning packets - into the core eventually
    extern RxPacketCache *RxPacketCacheCreate(RxPacket *packet, RxPipelineNodeInstance *node, RxHeap *heap)
    extern RxPacket *RxPacketCacheClone( RxPacketCache *cache, RxPipelineNodeInstance *node, RwBool lastClone)
    extern void RxPacketCacheDestroy(RxPacketCache *cache, RxHeap *heap)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* NODECLONE_H */
