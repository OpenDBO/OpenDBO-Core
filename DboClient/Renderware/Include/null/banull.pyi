# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/null/banull.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/null/banull.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : banull.h                                                      *
# *
# Purpose : NULL device header                                            *
# *

# #ifndef RWNULL_H  (preprocessor? i barely know her)
RWNULL_H = True

#
# Includes

#
# Defines

#
# Global Types

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif         /* __cplusplus */

    extern RwDevice * _rwDeviceGetHandle(void)

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# #endif         /* RWNULL_H */
