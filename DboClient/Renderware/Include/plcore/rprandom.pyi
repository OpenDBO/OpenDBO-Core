# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rprandom.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rprandom.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     rprandom.h
#
# Abstract : Random Number Generator
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Criterion Software Ltd.
#

# #ifndef RPRANDOM_H  (preprocessor? i barely know her)
RPRANDOM_H = True

#
# \defgroup rprandom RpRandom
# \ingroup mathtools
#
# Random Number Generation Plugin for RenderWare Graphics.

# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)

from rprandom.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

# --- Plugin API Functions ---

RPRANDMAX = (~((~0)<<31))

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    RwBool RpRandomPluginAttach(void)

    # Getting values

    extern RwUInt32 RpRandom(void)
    extern void RpRandomSeed(RwUInt32 seed)

    extern RwUInt32 RpRandomMT(void)
    extern void RpRandomSeedMT(RwUInt32 seed)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RPRANDOM_H */
