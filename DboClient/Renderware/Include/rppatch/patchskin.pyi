# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/patchskin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatch/patchskin.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCHSKIN_H  (preprocessor? i barely know her)
PATCHSKIN_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpskin import *  # noqa: F403 (it is fine)
from rppatch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RpSkin *
    _rpPatchSkinGeometryGetSkin( RpGeometry *geometry )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCHSKIN_H */
