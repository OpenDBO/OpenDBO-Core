# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpltmap/generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpltmap/generic.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   pipes.h                                                    -*
# -                                                                         -*
# -  Purpose :   Generic lightmap pipelines                                 -*
# -                                                                         -*
# ===========================================================================

# #ifndef GENERIC_H  (preprocessor? i barely know her)
GENERIC_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)


# ===========================================================================
# --- Global Functions ------------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwBool: "extern" = None
    _rpLtMapGenericPipelinesCreate(void)

    void: "extern" = None
    _rpLtMapGenericPipelinesDestroy(void)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* GENERIC_H */
