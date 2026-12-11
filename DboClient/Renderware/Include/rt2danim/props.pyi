# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/props.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/props.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : props.h                                                       *
# *
# Purpose :                                                               *
# *

# #ifndef PROPS_H  (preprocessor? i barely know her)
PROPS_H = True

#
# Includes
import rwcore  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

@dataclass  # was a struct
class Rt2dAnimLabelNode:
    self.scene: "Rt2dObject" = None
    self.label: "RwChar" = None


#
# Structure describing the current state of a scene.
@dataclass  # was a struct
class Rt2dAnimProps:
    self.scene: "Rt2dObject" = None
    self.directory: "RwSList" = None
    self.labels: "RwSList" = None
    self.sceneCurrentState: "RwSList" = None

#
# Function prototypes

extern Rt2dAnimProps *
_rt2dAnimPropsInit(Rt2dAnimProps *props, Rt2dObject *scene)

extern Rt2dAnimProps *
_rt2dAnimPropsDestruct(Rt2dAnimProps *props)

extern Rt2dAnimProps *
_rt2dAnimPropsStreamRead(RwStream *stream)

RwUInt32: "extern" = None
_rt2dAnimPropsStreamGetSize(Rt2dAnimProps *props)

extern Rt2dAnimProps *
_rt2dAnimPropsStreamWrite(Rt2dAnimProps *props, RwStream *stream)

extern Rt2dObject *
_rt2dAnimPropsGet2dObjectByIndex(Rt2dAnimProps *props, RwInt32 index)

RwUInt32: "extern" = None
_rt2dAnimPropsGetIndexBy2dObject(Rt2dAnimProps *props, Rt2dObject *object)

# #endif /* OBJECT_H */
