# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtimport/nullkd.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtimport/nullkd.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : nhsscheme.h                                                   *
# *
# Purpose : .                                                             *
# *

# #ifndef NULLKD_H  (preprocessor? i barely know her)
NULLKD_H = True


# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    void: "extern" = None
    _rtWorldImportGuideKDPush(RtWorldImportGuideKDTree *tree, _rtWorldImportGuideKDStack *stack)

    void: "extern" = None
    _rtWorldImportGuideKDPop(_rtWorldImportGuideKDStack *stack)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* RNULLKD_H */
