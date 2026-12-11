# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtvcat.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtvcat.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : rtvcat.h                                                      *
# *
# Purpose : Tristripping callback for vertex cache aware strips           *
# *

# #ifndef RTVCAT_H  (preprocessor? i barely know her)
RTVCAT_H = True

#
# Includes

# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)

from rtvcat.rpe___.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    extern RpMeshHeader *
    RpBuildMeshGenerateCacheAwareTriStrip(RpBuildMesh *buildMesh, void *data)

    # #ifdef __cplusplus
# #endif

# #endif /* RTVCAT_H */
