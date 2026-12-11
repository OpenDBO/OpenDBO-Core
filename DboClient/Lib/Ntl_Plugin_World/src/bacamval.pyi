# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/bacamval.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/bacamval.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Module  : bacamval.h                                                    *
# *
# Purpose : Camera functions                                              *
# *

# #ifndef RWCAMVAL_H  (preprocessor? i barely know her)
RWCAMVAL_H = True

#
# Includes

from bacamera import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Open closing
    extern void _rwCameraValOpen(void)
    extern void _rwCameraValClose(void)

    # Render
    extern void _rwCameraValRender(RwCamera * camera)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* RWCAMVAL_H */
