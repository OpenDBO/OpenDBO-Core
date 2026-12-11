# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/p2stdclsw.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/p2stdclsw.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Data structures for core functionailty of custom pipelines
# Copyright (c) Criterion Software Limited

#
# *
# module : p2stdclsw.h                                                     *
# *
# purpose: declare standard world pipeline clusters and associated types   *
# *

# #ifndef P2STDCLSW_H  (preprocessor? i barely know her)
P2STDCLSW_H = True

#
# includes

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

#
# global defines

_DEFAULTSTRIDE = ((RwUInt32)0)
_DEFAULTATTRIBUTES = ((RwUInt32)0)
_ATTRIBUTESET = (None)


# RWPUBLICEND

# #endif /* P2STDCLSW_H */
