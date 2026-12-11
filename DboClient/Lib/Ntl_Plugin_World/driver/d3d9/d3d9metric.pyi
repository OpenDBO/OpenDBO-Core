# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9metric.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9metric.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d9metric.h                                                    *
# *
# Purpose : D3D9 metrics                                                  *
# *

# #ifndef D3D9METRIC_H  (preprocessor? i barely know her)
D3D9METRIC_H = True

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

    extern void _rwD3D9MetricsReset(void)
    extern RwD3D9Metrics *_rwD3D9MetricsGet(void)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* D3D9METRIC_H */
