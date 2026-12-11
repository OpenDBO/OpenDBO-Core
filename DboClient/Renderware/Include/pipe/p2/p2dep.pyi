# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/p2dep.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/p2dep.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  :   p2dep.h                                                     *
# *
# Purpose :   See p2dep.c                                                 *
# *

# #ifndef DEP_H  (preprocessor? i barely know her)
DEP_H = True

#
# Global Prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwUInt32 _rxChaseDependencies(RxPipeline *pipeline)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* DEP_H */
