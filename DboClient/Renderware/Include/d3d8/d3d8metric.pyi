# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d8/d3d8metric.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/d3d8/d3d8metric.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d8metric.h                                                    *
# *
# Purpose : D3D8 metrics                                                  *
# *

# #ifndef D3D8METRIC_H  (preprocessor? i barely know her)
D3D8METRIC_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

#
# Global variables (across program)

#
# Function prototypes
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern void _rwD3D8MetricsReset(void)
    extern RwD3D8Metrics *_rwD3D8MetricsGet(void)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* D3D8METRIC_H */
