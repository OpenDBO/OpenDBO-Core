# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/bucket.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/bucket.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bucket.h                                                      *
# *
# Purpose :                                                               *
# *

# #ifndef BUCKET_H  (preprocessor? i barely know her)
BUCKET_H = True

#
# Includes
import rwcore  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    #
    # Defines

    RT2D_STRING_MAX_BUFFER = 64

    #
    # Global Types


    #
    # Function prototypes


    extern RwSList *
    _rt2dByteBucketCreate( void )

    RwBool: "extern" = None
    _rt2dByteBucketDestroy( RwSList * bucket )

    RwInt32: "extern" = None
    _rt2dByteBucketAddData( RwSList * bucket, const void * data, RwInt32 length)

    extern void *
    _rt2dByteBucketGetDataByIndex( RwSList * bucket, RwInt32 idx )

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* BUCKET_H */
