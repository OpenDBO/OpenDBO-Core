# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rphanim/stdkey.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rphanim/stdkey.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# RenderWare(TM) Graphics Library     *
# *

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
# Copyright (c) 1998. Criterion Software Ltd.
# All Rights Reserved.

#
# *
# Module  : rpanim.h                                                      *
# *
# Purpose : Hierarchical animation                                        *
# *

# #ifndef STDKEY_H  (preprocessor? i barely know her)
STDKEY_H = True


#
# Includes

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

import rphanim  # surely this is on PyPI
import rtquat  # surely this is on PyPI

RpHAnimKeyFrameTransInterpolate = lambda o, a, s, b: None
MACRO_START \
{ \
(o).x = (((a).x) + ((s)) * (((b).x) - ((a).x))); \
(o).y = (((a).y) + ((s)) * (((b).y) - ((a).y))); \
(o).z = (((a).z) + ((s)) * (((b).z) - ((a).z))); \
\
MACRO_STOP


# --- Plugin API Functions ---

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */





    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* STDKEY_H */
