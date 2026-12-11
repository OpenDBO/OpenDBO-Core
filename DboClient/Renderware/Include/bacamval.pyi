# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/bacamval.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/bacamval.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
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
