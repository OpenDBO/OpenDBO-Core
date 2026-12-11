# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/common/barwasmm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/common/barwasmm.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : barwasmm.h                                                    *
# *
# Purpose : Renderware maths assembler                                    *
# *

# #ifndef RWRWASMM_H  (preprocessor? i barely know her)
RWRWASMM_H = True

#
# Includes

#
# Defines

#
# Global Types

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    def RWASMAPI(arg0):
        _rwFRwDiv(RwFixed nA,RwFixed nB)
    def RWASMAPI(arg0):
        _rwFRwMul(RwFixed nA,RwFixed nB)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RWRWASMM_H */
