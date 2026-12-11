# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLAnimEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLAnimEvent.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _ANIM_EVENT_H_  (preprocessor? i barely know her)
_ANIM_EVENT_H_ = True

class EAnimEvent(IntEnum):
    EVENT_ANIM_END = auto()
    EVENT_ANIM_HIT = auto()
    EVENT_ANIM_FOOT_STEP = auto()

@dataclass  # was a struct
class SAnimMsg:
    self.id: "EAnimEvent" = None
    self.pEventData: "void" = None

@dataclass  # was a struct
class SEventAnimEnd:
    self.uiAnimKey: "int" = None

    def __init__(self):
        uiAnimKey = 0

@dataclass  # was a struct
class SEventAnimHit:
    self.uiHitType: "int" = None


@dataclass  # was a struct
class SAnimSequenceEvent:
    self.id: "EAnimEvent" = None  #event의 종류
    self.fTime: "float" = None  #시작 시간 (실제 시간)

# #endif
