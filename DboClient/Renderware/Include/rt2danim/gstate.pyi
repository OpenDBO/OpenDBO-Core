# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/gstate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/gstate.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : gstate.h                                                      *
# *
# Purpose :                                                            *
# *

# #ifndef GSTATE_H  (preprocessor? i barely know her)
GSTATE_H = True

#
# Includes
#
import rwcore  # surely this is on PyPI

#
# Defines
# see section 4.3 of the EE User's Manual (2nd ed.) for these

# !!! #define RT2DPS2MAXVERT      64


#
# Global Types

Rt2dAnimGlobalVars = struct Rt2dAnimGlobalVars
@dataclass  # was a struct
class Rt2dAnimGlobalVars:
    self.animFreeList: "RwFreeList" = None
    self.buttonFreeList: "RwFreeList" = None
    self.maestroFreeList: "RwFreeList" = None
    self.stringLabelFreeList: "RwFreeList" = None
    self.messageFreeList: "RwFreeList" = None
    self.messageQueueFreeList: "RwFreeList" = None
    self.animObjectUpdateFreeList: "RwFreeList" = None
    self.keyFrameListFreeList: "RwFreeList" = None
    self.animPropsFreeList: "RwFreeList" = None
    self.celListFreeList: "RwFreeList" = None
    self.celFreeList: "RwFreeList" = None

Rt2dAnimGlobals: "Rt2dAnimGlobalVars" = None
_rt2dAnimOpenCalled: "RwBool" = None

#
# Function prototypes

# init
def _rt2danimGstateOpen() -> "RwBool": ...
def _rt2danimGstateClose() -> None: ...

# #endif /* GSTATE_H */
