# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskin/patchmaterial.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskin/patchmaterial.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCHMATERIAL_H  (preprocessor? i barely know her)
PATCHMATERIAL_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpdbgerr import *  # noqa: F403 (it is fine)
from rppatch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */


    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCHMATERIAL_H */
