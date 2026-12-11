# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/common/x86matml.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/common/x86matml.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Purpose : Transform                                                     *
# *

# #ifndef X86MATML_H  (preprocessor? i barely know her)
X86MATML_H = True

#
# Includes

from bamatrix import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern void RWASMCALL _rwX86AsmMatMul(RwMatrix *dstMat, const RwMatrix *matA, const RwMatrix *matB)

    extern void RWASMCALL _rwIntelx86AsmMatrixMultiply(RwMatrix *dstMat, const RwMatrix *matA, const RwMatrix *matB)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* X86MATML_H */
