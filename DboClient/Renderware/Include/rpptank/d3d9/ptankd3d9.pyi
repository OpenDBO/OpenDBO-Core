# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpptank/d3d9/ptankd3d9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpptank/d3d9/ptankd3d9.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#

#
#
# ptankd3d9.h
#
# Copyright (C) 2001 Criterion Technologies.
#
# Purpose: Generic Billboard implementation
#
# #ifndef PTANKD3D9_H  (preprocessor? i barely know her)
PTANKD3D9_H = True

defaultCB: "RpPTankCallBacks" = None

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # Global internal world plugin functions

    void: "extern" = None
    _rwD3D9AtomicDefaultLightingCallback(void *object)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* PTANKD3D9_H */
