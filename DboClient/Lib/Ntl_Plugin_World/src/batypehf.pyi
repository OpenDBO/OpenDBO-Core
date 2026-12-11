# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/batypehf.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/batypehf.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : batypehf.h                                                    *
# *
# Purpose : Generic type with frames handling                             *
# *

# #ifndef RWTYPEHF_H  (preprocessor? i barely know her)
RWTYPEHF_H = True

#
# Includes

from batype import *  # noqa: F403 (it is fine)
from baframe import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

# RWPUBLIC

RwObjectHasFrame = struct RwObjectHasFrame
# typedef RwObjectHasFrame * (*RwObjectHasFrameSyncFunction)(RwObjectHasFrame *object)

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwObjectHasFrame:
    self.object: "RwObject" = None
    self.lFrame: "RwLLLink" = None
    self.sync: "RwObjectHasFrameSyncFunction" = None
# #endif /* (!defined(DOXYGEN)) */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Frames
    extern void _rwObjectHasFrameSetFrame(void *object, RwFrame *frame)
    extern void _rwObjectHasFrameReleaseFrame(void *object)

    # ObjectHASFRAME METHODS
    rwObjectHasFrameInitialize = lambda o, type, subtype, syncFunc: None
    MACRO_START \
    { \
    rwObjectInitialize(o, type, subtype); \
    (o).sync = syncFunc; \
\
MACRO_STOP

rwObjectHasFrameSync = lambda o: None
((o)).sync(o)

# #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Compatibility macros

rwObjectHasFrameSetFrame = lambda object, frame: None
_rwObjectHasFrameSetFrame(object, frame)
rwObjectHasFrameReleaseFrame = lambda object: None
_rwObjectHasFrameReleaseFrame(object)


# RWPUBLICEND

# #endif /* RWTYPEHF_H */
